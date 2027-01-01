"""Small lifecycle tests. No Unity installation or campus assets required."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from Tools import verify as v


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix='nanhu-verify-test-')
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.folder = self.root / 'Build/Verification'
        self.project = self.folder / 'project'
        self.report = self.folder / 'latest.zip'
        root_patch = patch.object(v, 'ROOT', self.root)
        root_patch.start()
        self.addCleanup(root_patch.stop)

    def assert_clean(self):
        self.assertFalse(self.project.exists())
        self.assertFalse((self.folder / '.project-id').exists())
        if os.name == 'nt':
            self.assertFalse((self.folder / '.running').exists())

    def fake_test(self, project, handle, editor, screenshots):
        self.assertEqual(project, self.project)
        (project / 'Library').mkdir()
        (project / 'Library/cache').write_bytes(b'cache')
        (project / 'stock-build.log').write_bytes(
            b'BOXUE passage 165 blocked 0\n' + b'x' * 300000 + b'\nPHASE BUILD OK\nend')
        results = project / 'motion-results'
        results.mkdir()
        (results / 'metrics.csv').write_text('frame\n1\n')
        (results / 'one.jpg').write_bytes(b'frame')

    def test_only_latest_report_and_opt_in_images(self):
        with patch.object(v, 'exercise', self.fake_test):
            for shots in (True, False):
                v.verify(None, shots)
                self.assert_clean()
                with ZipFile(self.report) as archive:
                    self.assertEqual(archive.read('result.txt'), b'PASS\n')
                    self.assertIn('motion-results/metrics.csv', archive.namelist())
                    self.assertEqual('motion-results/one.jpg' in archive.namelist(), shots)
                    self.assertNotIn('Library/cache', archive.namelist())
                    self.assertLessEqual(len(archive.read('stock-build.log')), 256 * 1024)
                    self.assertEqual(archive.read('stock-build.log').count(b'PHASE BUILD OK'), 1)
                    self.assertIn(b'BOXUE passage 165 blocked 0', archive.read('stock-build.log'))
                    self.assertTrue(archive.read('stock-build.log').endswith(b'end'))
        self.assertEqual(list(self.folder.glob('*.zip')), [self.report])

    def test_failed_test_timeout_and_interrupt(self):
        for failure in (RuntimeError('invalid result'), subprocess.TimeoutExpired('Unity', 900),
                        KeyboardInterrupt()):
            def fail(*args):
                self.fake_test(*args)
                partial = self.project / 'Build/FreeChecks'
                partial.mkdir(parents=True)
                (partial / 'test.txt').write_text('partial')
                raise failure
            with self.subTest(failure=failure), patch.object(v, 'exercise', fail):
                with self.assertRaises(type(failure)):
                    v.verify(None)
                self.assert_clean()
                with ZipFile(self.report) as archive:
                    self.assertIn(type(failure).__name__, archive.read('result.txt').decode())
                    self.assertIn('Build/FreeChecks/test.txt', archive.namelist())

    def test_report_write_failure_still_cleans_and_preserves_previous(self):
        with patch.object(v, 'exercise', self.fake_test):
            v.verify(None)
            before = self.report.read_bytes()
            with patch.object(Path, 'replace', side_effect=PermissionError('report in use')):
                with self.assertRaises(PermissionError):
                    v.verify(None, True)
            self.assert_clean()
            self.assertEqual(before, self.report.read_bytes())

    def test_competing_run_cannot_delete_active_project(self):
        with v.workspace(self.root):
            with self.assertRaisesRegex(RuntimeError, 'already running'):
                with v.workspace(self.root):
                    self.fail('second run acquired workspace')
            self.assertTrue(self.project.exists())
        self.assert_clean()

    @unittest.skipUnless(os.name == 'nt', 'Windows handle inheritance')
    def test_surviving_child_handle_keeps_lease(self):
        with v.workspace(self.root) as (_, handle, _):
            inherited = os.dup(handle.fileno())
        try:
            with self.assertRaisesRegex(RuntimeError, 'already running'):
                with v.workspace(self.root):
                    self.fail('reused workspace before child released its handle')
        finally:
            os.close(inherited)
        self.assert_clean()

    def test_build_link_cannot_redirect_verification(self):
        other = self.root / 'other'
        other.mkdir()
        link = self.root / 'Build'
        if os.name == 'nt':
            import _winapi
            _winapi.CreateJunction(str(other), str(link))
        else:
            link.symlink_to(other, target_is_directory=True)
        with self.assertRaisesRegex(RuntimeError, 'linked path'):
            with v.workspace(self.root):
                self.fail('followed link')
        self.assertEqual(list(other.iterdir()), [])

    def test_existing_unrelated_report_is_protected(self):
        self.folder.mkdir(parents=True)
        with ZipFile(self.report, 'x') as archive:
            archive.writestr('other.txt', 'keep')
        before = self.report.read_bytes()
        with self.assertRaisesRegex(RuntimeError, 'Unrecognized report'):
            with v.workspace(self.root):
                self.fail('replaced unrelated report')
        self.assertEqual(self.report.read_bytes(), before)
        self.assert_clean()

    def test_abrupt_exit_reclaims_only_own_stale_project(self):
        previous = self.root / 'Build/verify-legacy'
        previous.mkdir(parents=True)
        keep = previous / 'output.txt'
        keep.write_text('legacy')
        code = ('from Tools import verify as v\nimport os, sys\nfrom pathlib import Path\n'
                'with v.workspace(Path(sys.argv[1])) as (p, handle, report):\n'
                '    (p/"cache").write_text("leftover")\n    os._exit(23)')
        child = subprocess.run([sys.executable, '-B', '-c', code, str(self.root)],
                               cwd=Path(v.__file__).resolve().parents[1], timeout=15)
        self.assertEqual(child.returncode, 23)
        self.assertTrue((self.project / 'cache').exists())
        with v.workspace(self.root):
            self.assertEqual(list(self.project.iterdir()), [])
        self.assert_clean()
        self.assertEqual(keep.read_text(), 'legacy')

    def test_unowned_and_replaced_folders_are_never_removed(self):
        self.project.mkdir(parents=True)
        keep = self.project / 'source'
        keep.write_text('keep')
        for stamp in (None, 'nanhu-verify-v1 1 2'):
            if stamp:
                (self.folder / '.project-id').write_text(stamp)
            with self.assertRaisesRegex(RuntimeError, 'Unrecognized project'):
                with v.workspace(self.root):
                    self.fail('took ownership')
            self.assertEqual(keep.read_text(), 'keep')

    def test_transient_lock_is_retried(self):
        original = v.shutil.rmtree
        attempts = []
        def busy_once(path):
            attempts.append(path)
            if len(attempts) == 1:
                raise PermissionError('busy')
            original(path)
        with patch.object(v.shutil, 'rmtree', busy_once), patch.object(v.time, 'sleep'):
            with v.workspace(self.root):
                pass
        self.assertEqual(attempts, [self.project, self.project])
        self.assert_clean()

    def test_locked_project_blocks_more_copies_until_recovery(self):
        with patch.object(v.shutil, 'rmtree', side_effect=PermissionError('busy')), \
                patch.object(v.time, 'sleep'):
            with self.assertRaisesRegex(RuntimeError, 'Cleanup failed'):
                with v.workspace(self.root):
                    (self.project / 'cache').touch()
            with self.assertRaisesRegex(RuntimeError, 'Cleanup failed'):
                with v.workspace(self.root):
                    self.fail('second project created')
            self.assertTrue((self.project / 'cache').exists())
        with v.workspace(self.root):
            self.assertFalse((self.project / 'cache').exists())
        self.assert_clean()


if __name__ == '__main__':
    unittest.main()
