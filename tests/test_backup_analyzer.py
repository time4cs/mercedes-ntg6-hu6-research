"""Offline fixtures for the browser archive parser. Requires Node 22+."""
import io
import json
import pathlib
import shutil
import subprocess
import tarfile
import tempfile
import unittest
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAME = 'var/opt/remoteui/configuration/CarPlay/carplay25.ini'
INI = b'[Projection]\ndisplayWidth=1280\ndisplayHeight=708\n'
JS = """
const {scan}=require('./site/assets/backup-analyzer.js');
const input=new Blob([require('fs').readFileSync(process.argv[1])]);
scan(input).then(data=>console.log(JSON.stringify(data))).catch(e=>console.log(JSON.stringify({error:e.message})));
"""


def scan(data):
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder)/'sample'
        path.write_bytes(data)
        return json.loads(subprocess.check_output(['node', '-e', JS, str(path)], cwd=ROOT))


def tar(mode='w'):
    output = io.BytesIO()
    with tarfile.open(fileobj=output, mode=mode) as archive:
        for path, body in [(NAME, INI), ('opt/remoteui/bin/RemoteUI', b'dummy'),
                           ('../carplay25.ini', INI), ('other.txt', b'private'),
                           ('long/' * 24 + 'aap.ini', INI)]:
            entry = tarfile.TarInfo(path)
            entry.size = len(body)
            archive.addfile(entry, io.BytesIO(body))
        link = tarfile.TarInfo('link/aap39.ini')
        link.type = tarfile.SYMTYPE
        link.linkname = 'other.txt'
        archive.addfile(link)
    return output.getvalue()


def zipped(method, data=INI):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', compression=method) as archive:
        archive.writestr(NAME, data)
        archive.writestr('opt/remoteui/lib/libconn_carplay.so', b'dummy')
        archive.writestr('ignore.zip', b'private')
    return buf.getvalue()


@unittest.skipUnless(shutil.which('node'), 'Requires Node 22+')
class ArchiveTests(unittest.TestCase):
    def test_tar_and_tgz(self):
        for mode in ('w', 'w:gz'):
            rows = scan(tar(mode))['found']
            self.assertEqual(len(rows), 4)
            self.assertEqual(rows[0]['text'], INI.decode())
            self.assertNotIn('text', rows[1])
            self.assertEqual(rows[2]['name'], 'aap.ini')
            self.assertNotIn('text', rows[3])
            self.assertNotIn('private', str(rows))

    def test_zip(self):
        for method in (zipfile.ZIP_DEFLATED, zipfile.ZIP_STORED):
            rows = scan(zipped(method, INI.decode().encode('utf-16')))['found']
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]['text'], INI.decode())
            self.assertNotIn('text', rows[1])

    def test_bad_tar(self):
        for data in (tar()[:520], b'X'+tar()[1:], tar('w:gz')[:-4]):
            self.assertIn('error', scan(data))

    def test_bad_zip(self):
        data = zipped(zipfile.ZIP_STORED)
        self.assertIn('error', scan(data.replace(b'1280', b'1380')))
        self.assertIn('error', scan(data[:-20]))

    def test_large_ini(self):
        entry = scan(zipped(zipfile.ZIP_DEFLATED, b'x' * 1048577))['found'][0]
        self.assertNotIn('text', entry)

    def test_hash_uncompressed_components(self):
        import hashlib
        for data in (tar(), tar('w:gz'), zipped(zipfile.ZIP_DEFLATED)):
            rows = scan(data)['found']
            self.assertEqual(rows[1]['hash'], hashlib.sha256(b'dummy').hexdigest())
            self.assertEqual(rows[0]['hash'], hashlib.sha256(INI).hexdigest())
            self.assertNotIn('dummy', str(rows))
            if len(rows) == 4:
                self.assertNotIn('hash', rows[3])

    def test_comparison(self):
        subprocess.run(['node', '-e', """
const {compare}=require('./site/assets/backup-analyzer.js');
const assert=require('node:assert/strict');
const x={name:'remoteui',hash:'a',size:10}, y={...x,hash:'b'};
const result=(a,b)=>compare(a,b).find(r=>r.name==='RemoteUI').result;
assert.equal(result([x],[x]),'Identical');
assert.equal(result([x],[y]),'Changed');
assert.equal(result([x],[]),'Unknown');
assert.equal(result([x,x],[y]),'Unknown');
assert.equal(result([x],[{...x,hash:undefined}]),'Unknown');
"""], cwd=ROOT, check=True)

    def test_invalid_binary_crc(self):
        data = zipped(zipfile.ZIP_STORED)
        self.assertIn('error', scan(data.replace(b'dummy', b'dumMy')))

    def test_metadata_fields_and_privacy(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w') as archive:
            archive.writestr('etc/os-release', 'VERSION_ID="3.1"\nBUILD_ID=demo\nVIN=private')
            archive.writestr('hu6/firmware.json', '{"apiLevel":81,"serial":"private","manufacturer":"Example"}')
            archive.writestr('../build.prop', 'FUP=4')
            archive.writestr('metadata.txt', 'apilevel/ntg6/081')
        rows = scan(buf.getvalue())['found']
        self.assertEqual(len(rows), 3)
        self.assertNotIn('private', str(rows))
        self.assertNotIn('FreshUp', str(rows))
        self.assertEqual(rows[1]['metadata'][0]['value'], '081')
        self.assertEqual(rows[2]['metadata'][0]['value'], '081')

    def test_package_metadata(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
            archive.writestr('parts.spdx.json', json.dumps({'spdxVersion':'SPDX-2.3','packages':[
                {'name':'fixture','versionInfo':'1.0','licenseDeclared':'MIT'}]}))
            archive.writestr('bom.json', json.dumps({'bomFormat':'CycloneDX','components':[
                {'name':'fixture','version':'1.0','licenses':[{'license':{'id':'MIT'}}]}]}))
        a,b = scan(buf.getvalue())['found']
        self.assertEqual(a['metadata'],b['metadata'])
        self.assertEqual(a['metadata'][0]['value'],'1.0 · MIT')

    def test_metadata_unsupported(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w') as archive:
            archive.writestr('version.txt', 'x'*1048577)
            archive.writestr('build.json', '{')
            archive.writestr('build.prop', 'FUP=3.7\nFreshUp=4\nREGION=ECE')
        a,b,c = scan(buf.getvalue())['found']
        self.assertNotIn('metadata',a)
        self.assertIn('invalid',b['status'])
        self.assertEqual([x['value'] for x in c['metadata']],['FUP3.7','FUP4','ECE'])

    def test_standalone_metadata(self):
        subprocess.run(['node','-e',"""
const assert=require('node:assert/strict');
const {scan}=require('./site/assets/backup-analyzer.js');
scan(new File(['API_LEVEL=081\\nBUILD_DATE=2026-01-15'],'build.prop')).then(({found})=>{
 assert.equal(found[0].metadata[1].value,'2026-01-15');
 assert.equal(found[0].metadata[0].value,'081');
});
"""],cwd=ROOT,check=True)

    def test_elf_inventory(self):
        subprocess.run(['node','-e',"""
const assert=require('node:assert/strict');
const {elf,scan}=require('./site/assets/backup-analyzer.js');
(async()=>{
 for(const wide of [false,true])for(const le of [true,false]){
  const buf=new Uint8Array(148),v=new DataView(buf.buffer);
  const h=(i,n)=>v.setUint16(i,n,le),w=(i,n)=>v.setUint32(i,n,le);
  buf.set([127,69,76,70,wide?2:1,le?1:2,1]);
  h(18,wide?183:40);w(20,1);h(wide?52:40,wide?64:52);
  assert.equal(elf(buf).state,'No ID read');
  if(wide){
    v.setBigUint64(32,64n,le);h(54,56);h(56,1);w(64,4);
    v.setBigUint64(72,128n,le);v.setBigUint64(96,20n,le);
  }else{
    w(32,52);h(46,40);h(48,1);w(56,7);w(68,128);w(72,20);
  }
  w(128,4);w(132,4);w(136,3);buf.set([71,78,85,0,1,2,171,205],140);
  const read=async()=> (await scan(new File([buf],'sample'))).found[0];
  const a=await read();
  assert.equal(a.elf.buildId,'0102abcd');assert.equal(a.elf.bits,wide?64:32);
  assert.equal(a.elf.order,le?'Little':'Big');
  buf[9]=20;
  const b=await read();
  assert.equal(a.elf.buildId,b.elf.buildId);assert.notEqual(a.hash,b.hash);
  assert.match(elf(buf.slice(0,147)).state,/Invalid/);
  w(132,4294967295);assert.match(elf(buf).state,/Invalid/);
 }
 assert.equal(elf(new Uint8Array(16)),null);
})();
"""],cwd=ROOT,check=True)

    def test_elf_archive_and_skips(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
            z.writestr('folder/sample.elf',b'\x7fELF')
            z.writestr('../ignored.elf',b'\x7fELF')
            z.writestr('libconn_carplay.so',b'plain text')
        a,b = scan(buf.getvalue())['found']
        self.assertIn('Invalid',a['elf']['state'])
        self.assertIsNone(b['elf'])
