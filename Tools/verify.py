"""Run the Windows regression suite in one disposable, isolated Unity project."""
import argparse
from contextlib import contextmanager
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import time
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
QA = TOOLS / 'Checks'
EVIDENCE = ROOT / 'Reviews/PlazaMotion'
REPORT_ID = b'WHUT-Nanhu-3D Tools/verify.py v1'

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def plain(path):
    """Do not follow symlinks or Windows junctions in managed paths."""
    info = path.lstat()
    require(not stat.S_ISLNK(info.st_mode) and
            not getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
            f'Refusing a linked path: {path}')
    return info

@contextmanager
def lease(folder):
    # Windows removes this file when the last handle closes, even after a crash.
    # Pass it as stdin so an orphaned editor/player also keeps the lease.
    lock = folder / '.running'
    if os.name == 'nt':
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_RDWR | os.O_TEMPORARY)
        except FileExistsError as exc:
            raise RuntimeError(f'Verification already running: {folder}') from exc
        with os.fdopen(fd, 'r+b') as handle:
            yield handle
    else:  # Allow lifecycle tests without Unity on non-Windows machines.
        import fcntl
        with lock.open('a+b') as handle:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise RuntimeError(f'Verification already running: {folder}') from exc
            yield handle

def identity(project):
    info = plain(project)
    require(stat.S_ISDIR(info.st_mode) and info.st_ino and project.resolve(strict=True) == project,
            f'Invalid project: {project}')
    return f'nanhu-verify-v1 {info.st_dev} {info.st_ino}'

def clear_project(folder):
    """Only delete the exact project created by this verifier, never a glob."""
    project = folder / 'project'
    stamp = folder / '.project-id'
    if os.path.lexists(project):
        # Windows can temporarily keep imported DLLs open after Unity exits.
        waits = iter((.25, .75, 1.5))
        while True:
            plain(folder.parent)
            plain(folder)
            require(os.path.lexists(stamp) and stat.S_ISREG(plain(stamp).st_mode)
                    and stamp.read_text('ascii') == identity(project),
                    f'Unrecognized project, left untouched: {project}')
            try:
                shutil.rmtree(project)
                break
            except OSError as exc:
                delay = next(waits, None)
                if delay is None:
                    raise RuntimeError(f'Cleanup failed at {project}. Close Unity and retry.') from exc
                time.sleep(delay)
    if os.path.lexists(stamp):
        require(stat.S_ISREG(plain(stamp).st_mode)
                and stamp.read_text('ascii').startswith('nanhu-verify-v1 '),
                f'Unrecognized marker: {stamp}')
        stamp.unlink()

def check_report(report):
    if os.path.lexists(report):
        plain(report)
        with ZipFile(report) as previous:
            require(previous.comment == REPORT_ID, f'Unrecognized report: {report}')

@contextmanager
def workspace(root):
    folder = root.resolve(strict=True) / 'Build' / 'Verification'
    for path in (folder.parent, folder):
        path.mkdir(exist_ok=True)
        plain(path)
    with lease(folder) as handle:
        clear_project(folder)  # A previous process may have been killed mid-test.
        report = folder / 'latest.zip'
        check_report(report)
        project = folder / 'project'
        project.mkdir()
        try:
            with (folder / '.project-id').open('x', encoding='ascii') as stamp:
                stamp.write(identity(project))
        except BaseException:
            project.rmdir()  # Still empty. Never recurse without an ownership record.
            raise
        try:
            yield project, handle, report
        finally:
            clear_project(folder)

def log_excerpt(log):
    """Retain early scene checks and errors even in verbose editor logs."""
    limit = 256 * 1024
    size = plain(log).st_size
    if size <= limit:
        return log.read_bytes()
    tail = limit - 8192
    with log.open('rb') as stream:
        highlights = bytearray()
        while stream.tell() < size - tail:
            line = stream.readline()
            if not line:
                break
            if line.startswith((b'PHASE ', b'BOXUE passage ')) or b'error CS' in line or b'Exception:' in line:
                highlights.extend(line[:512])
                if len(highlights) >= 7500:
                    break
        highlights.extend(b'\n[... log truncated; final lines follow ...]\n')
        stream.seek(size - tail)
        return bytes(highlights) + stream.read(tail)

def write_report(project, report, status, screenshots):
    # Stage inside the disposable project. A failed write preserves the old ZIP.
    pending = project / 'report.tmp'
    with ZipFile(pending, 'x', compression=ZIP_DEFLATED) as archive:
        archive.comment = REPORT_ID
        archive.writestr('result.txt', status + '\n')
        for log in sorted(project.glob('*.log')):
            archive.writestr(log.name, log_excerpt(log))
        results = sorted(project.glob('*-results/*'))
        # If a test failed before the rename, its partial diagnostics are here.
        results.extend(sorted(project.glob('Build/FreeChecks/*')))
        for path in [project / 'scenes.csv', *results]:
            if not path.is_file():
                continue
            plain(path.parent)
            plain(path)
            if path.suffix in ('.csv', '.txt'):
                archive.write(path, path.relative_to(project))
            elif screenshots and path.suffix in ('.jpg', '.png'):
                archive.write(path, path.relative_to(project), compress_type=ZIP_STORED)
    check_report(report)
    pending.replace(report)

def instrument(project):
    # The production controller stays untouched. Supply scripted input in the test build.
    controller = project / 'Assets/Scripts/NanhuWalk.cs'
    source = controller.read_text('utf-8-sig')
    require(source.count('dt=1/60f;Test(') == 1, 'Unexpected controller entry point')
    source = source.replace('dt=1/60f;Test(', 'dt=1/60f;PhaseInput(')
    drivers = ['DoorChecks.txt','RouteChecks.txt','PhaseInput.txt']
    code = '\n'.join((QA / name).read_text('utf8') for name in drivers)
    controller.write_text(source.rstrip()[:-1] + '\n' + code + '\n}\n', encoding='utf8')
    shutil.copyfile(QA / 'MotionChecks.cs.txt', project / 'Assets/MotionChecks.cs')
    shutil.copyfile(QA / 'MainChecks.txt', project / 'Assets/MainChecks.cs')

def run(project, cmd, log, marker, handle):
    print(log, flush=True)
    path = project / log
    subprocess.run([*cmd, '-logFile', str(path)], cwd=project, check=True, stdin=handle,
                   creationflags=subprocess.CREATE_NO_WINDOW, timeout=900)
    text = path.read_text('utf-8-sig', errors='replace')
    require(marker in text and 'NullReferenceException' not in text, f'Check {log} in latest.zip')

def validate(project):
    with (project/'motion-results/metrics.csv').open(encoding='utf-8-sig') as stream:
        frames = {int(row['frame']): {key:float(value) for key,value in row.items()}
                  for row in csv.DictReader(stream)}
    require(len(frames)==555, 'Incomplete animation test')
    apex = max(range(95,132), key=lambda i: frames[i]['root'])
    require(.90 < frames[apex]['root']-frames[92]['root'] < 1.01, 'Jump height changed')
    require(all(frames[i]['wristR']>.30 and frames[i]['wristL']<-.30 and frames[i]['skirt']>4
                for i in range(101,126)), 'Arm or skirt folded into jump pose')
    require(max(f['hair'] for f in frames.values())>1, 'Inactive braid')
    require(all(-.001 <= frames[i]['clearance'] < 1.2 for i in range(12,151)), 'Lobby floor clearance')
    require(frames[286]['handHeight']>.92 and frames[402]['top']<frames[20]['top']-.03
            and frames[516]['handHeight']>.95, 'Standing gestures')
    with (project/'motion-results/greeting.csv').open(encoding='utf-8-sig') as stream:
        greeting = {int(row['frame']): {key:float(value) for key,value in row.items()}
                    for row in csv.DictReader(stream)}
    require(len(greeting)==118, 'Incomplete greeting capture')
    require(all(greeting[i]['palmFacing']>.85 and greeting[i]['tipX']>.34
                and greeting[i]['tipY']>frames[i]['handHeight']+.10
                and greeting[i]['elbowY']<frames[i]['handHeight']-.085
                for i in range(289,356)), 'Hand must face forward and clear the braid')
    for peak, trough in [(289,306),(321,338)]:
        require(greeting[peak]['tilt']-greeting[trough]['tilt']>16, 'Missing wrist sweep')
    require(abs(greeting[380]['tilt']-greeting[263]['tilt'])<2, 'Hand did not return to rest')
    with (project/'motion-results/silhouette.csv').open(encoding='utf-8-sig') as stream:
        contours = list(csv.DictReader(stream))
    require([int(row['weather']) for row in contours]==[0,1,2], 'Missing lighting captures')
    for row in contours:
        n = int(row['samples'])
        require(n>=2200 and int(row['totalDelta'])<n and int(row['overThree'])<.05*n,
                f"Excess light on background around the player in weather {row['weather']}")
    expected = json.loads((EVIDENCE/'baseline.json').read_text('utf8'))
    for name, digest in expected.items():
        if name.endswith('.deps'):
            guids = sorted(line.split(' ')[0] for line in (project/name).read_text('utf-8-sig').splitlines())
            content = '\n'.join(guids).encode()
        else:
            content = (project/name).read_bytes()
        require(hashlib.sha256(content).hexdigest() == digest, f'Baseline mismatch in {name}')
    for path, count, flag in [('gates-results/crossings.csv',18,'passed'),
                              ('gates-results/closed.csv',6,'blocked'),
                              ('routes-results/markers.csv',802,'pass')]:
        with (project/path).open(encoding='utf-8-sig',newline='') as stream:
            rows = list(csv.DictReader(stream))
        require(len(rows)==count and all(row[flag]=='True' for row in rows), path)
    require('BOXUE passage 165 blocked 0' in (project/'stock-build.log').read_text('utf8',errors='replace'),
            'Boxue passage check failed')

def exercise(project, handle, editor, screenshots):
    # Separate files are intentional: Unity and instrument() can edit their inputs.
    def check_inputs(directory, names):
        for name in names:
            plain(Path(directory) / name)
        return ()

    for folder in ('Assets','Packages','ProjectSettings'):
        plain(ROOT/folder)
        shutil.copytree(ROOT/folder, project/folder, copy_function=shutil.copyfile,
                        ignore=check_inputs)
    shutil.copyfile(QA/'PhaseCheck.cs.txt',project/'Assets/Editor/PhaseCheck.cs')
    shutil.copyfile(ROOT/'Modeling/Campus/CampusExport.cs.txt',project/'Assets/Editor/CampusExport.cs')
    for stage, method, tests in [
            ('stock','Run',{'walk':'FREEWALK 162'}),
            ('qa','Build',{'gates':'ticks, errors 0','routes':'REPLAY35 COMPLETE 10',
                           'weather':'WEATHER PASS','main':'MAIN PASS','motion':'Motion done'})]:
        if stage=='qa':
            instrument(project)
        run(project,[str(editor),'-batchmode','-quit','-projectPath',str(project),
                     '-executeMethod','PhaseCheck.'+method],stage+'-build.log','PHASE BUILD OK',handle)
        for test,marker in tests.items():
            flags = ['-nanhuNoShots'] if stage == 'qa' and not screenshots else []
            run(project,[str(project/'Build/NanhuWalk.exe'),'-batchmode','-force-d3d11',
                         '-screen-width','1280','-screen-height','720','-screen-fullscreen','0',
                         '-walktest','-phase'+test,*flags],test+'.log',marker,handle)
            (project/'Build/FreeChecks').rename(project/(test+'-results'))
    validate(project)

def verify(editor, screenshots=False):
    with workspace(ROOT) as (project, handle, report):
        print('Temporary project:', project, flush=True)
        try:
            exercise(project, handle, editor, screenshots)
        except BaseException as exc:
            try:
                write_report(project, report, f'FAIL {type(exc).__name__}: {exc}', screenshots)
                print('Failure report:', report, file=sys.stderr)
            except Exception as error:
                print(f'Cannot save failure report: {error}', file=sys.stderr)
            raise
        write_report(project, report, 'PASS', screenshots)
    print('PASS', report)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('editor', type=Path, help='Unity 6000.3.31f1 Unity.exe')
    parser.add_argument('--screenshots', action='store_true',
                        help='Include review images in Build/Verification/latest.zip')
    args = parser.parse_args()
    require(os.name == 'nt', 'This test builds a Windows player.')
    editor = args.editor.resolve(strict=True)
    require(editor.is_file(), 'Expected a Unity executable')
    verify(editor, args.screenshots)

if __name__=='__main__':
    main()
