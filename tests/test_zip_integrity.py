"""Synthetic archives only. Exercise the same browser code used on Pages."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
import warnings
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = """
const {compareZip}=require('./site/assets/backup-analyzer.js');
const files=process.argv.slice(1).map(path=>new Blob([require('fs').readFileSync(path)]));
compareZip(...files).then(r=>console.log(JSON.stringify(r)))
  .catch(e=>console.log(JSON.stringify({error:e.message})));
"""


class ZipIntegrity(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.files = [Path(folder.name) / x for x in ('a.zip', 'b.zip')]

    def write(self, side, entries, method=zipfile.ZIP_STORED):
        with zipfile.ZipFile(self.files[side], 'w', compression=method) as archive:
            for name, value in entries:
                archive.writestr(name, value)

    def compare(self):
        return json.loads(subprocess.check_output(['node', '-e', SCRIPT, *self.files], cwd=ROOT))

    def test_exact_paths_and_empty_files(self):
        self.write(0, [('a/x','1'),('b/x','2'),('old',''),('dir/','')])
        self.write(1, [('a/x','1'),('b/x','3'),('new','')], zipfile.ZIP_DEFLATED)
        result = self.compare()
        self.assertEqual(result['counts'], dict(same=1, changed=1, added=1, removed=1))
        self.assertEqual(result['sha256'], [hashlib.sha256(f.read_bytes()).hexdigest() for f in self.files])

    def test_repack(self):
        self.write(0, [('x','test')])
        self.write(1, [('x','test')], zipfile.ZIP_DEFLATED)
        result = self.compare()
        self.assertEqual(result['changes'], [])
        self.assertNotEqual(*result['sha256'])

    def test_duplicate_rejected(self):
        self.write(0, [])
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', UserWarning)
            self.write(1, [('x','a'),('x','b')])
        self.assertIn('Duplicate', self.compare()['error'])

    def test_crc_failure_withholds_result(self):
        self.write(0, [('x','hello')])
        self.write(1, [('x','hello')])
        archive = self.files[1]
        archive.write_bytes(archive.read_bytes().replace(b'hello', b'other'))
        self.assertIn('checksum', self.compare()['error'])
