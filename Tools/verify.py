"""Build and run regression tests on a fresh Windows Unity copy only."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
QA = TOOLS / 'Checks'
EVIDENCE = ROOT / 'Reviews/PlazaMotion'

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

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

def run(project, cmd, log, marker):
    print(log, flush=True)
    path = project / log
    subprocess.run([*cmd, '-logFile', str(path)], cwd=project, check=True,
                   creationflags=subprocess.CREATE_NO_WINDOW, timeout=900)
    text = path.read_text('utf-8-sig', errors='replace')
    require(marker in text and 'NullReferenceException' not in text, f'Check {path}')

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

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('editor',type=Path,help='Unity 6000.3.31f1 Unity.exe')
    args = parser.parse_args()
    editor = args.editor.resolve(strict=True)
    require(os.name=='nt', 'This test builds a Windows player.')
    work = ROOT/'Build'
    work.mkdir(exist_ok=True)
    project = Path(tempfile.mkdtemp(dir=work,prefix='verify-'))
    print(project, flush=True)
    for folder in ('Assets','Packages','ProjectSettings'):
        shutil.copytree(ROOT/folder, project/folder)
    shutil.copyfile(QA/'PhaseCheck.cs.txt',project/'Assets/Editor/PhaseCheck.cs')
    shutil.copyfile(ROOT/'Modeling/Campus/CampusExport.cs.txt',project/'Assets/Editor/CampusExport.cs')
    for stage, method, tests in [
            ('stock','Run',{'walk':'FREEWALK 162'}),
            ('qa','Build',{'gates':'ticks, errors 0','routes':'REPLAY35 COMPLETE 10',
                           'weather':'WEATHER PASS','main':'MAIN PASS','motion':'Motion done'})]:
        if stage=='qa':
            instrument(project)
        run(project,[str(editor),'-batchmode','-quit','-projectPath',str(project),
                     '-executeMethod','PhaseCheck.'+method],stage+'-build.log','PHASE BUILD OK')
        for test,marker in tests.items():
            run(project,[str(project/'Build/NanhuWalk.exe'),'-batchmode','-force-d3d11',
                         '-screen-width','1280','-screen-height','720','-screen-fullscreen','0',
                         '-walktest','-phase'+test],test+'.log',marker)
            (project/'Build/FreeChecks').rename(project/(test+'-results'))
    validate(project)
    print('PASS',project)

if __name__=='__main__':
    main()
