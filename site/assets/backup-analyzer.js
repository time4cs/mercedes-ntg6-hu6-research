// SPDX-License-Identifier: MIT
// Read-only archive inventory. No filesystem extraction, symlink following or binary export.
const BackupAnalyzer = (() => {
  'use strict';
  const MiB = 1048576, limit = 8 * 1024 * MiB;
  const targets = new Map([
    ['carplay25.ini', 'CarPlay settings'], ['aap.ini', 'Android Auto settings'],
    ['aap39.ini', 'Android Auto settings'], ['remoteui', 'Renderer'],
    ['libconn_carplay.so', 'CarPlay library']
  ]);
  const check = (ok, message = 'Incomplete or invalid archive.') => {
    if (!ok) throw new Error(message);
  };
  const decode = b => new TextDecoder().decode(b);
  // Only explicit fields from small text manifests. No binary or private log scan.
  const metadataName = /^(?:os-release|(?:build|firmware|version|release|manifest|metadata|buildinfo|build-info|sw-version|software-version)\.(?:txt|json|prop|ini|properties)|(?:sbom|bom|spdx|cyclonedx)\.json|.+\.(?:spdx|cdx)\.json)$/i;
  const fields = new Map([
    ['apilevel','API level'],['ntg6api','API level'],['freshup','FreshUp'],['fup','FreshUp'],
    ['buildid','Build ID'],['buildnumber','Build ID'],['softwarebuild','Build ID'],
    ['builddate','Build date'],['manufacturer','Manufacturer'],['vendor','Manufacturer'],
    ['softwareversion','Software version'],['firmwareversion','Firmware version'],
    ['hardwarepartnumber','Hardware part number'],['softwarepartnumber','Software part number'],
    ['region','Region'],['versionid','OS version ID'],['prettyname','OS description']
  ]);
  function metadata(source,name) {
    const rows=[],seen=new Set();
    function add(label,value,kind='field'){
      if(typeof value!=='string'&&typeof value!=='number')return;
      value=String(value).trim();
      if(!value||value.length>100||/[\x00-\x1f@\\<>\u202a-\u202e]/.test(value)||
         /\b[A-HJ-NPR-Z0-9]{17}\b/i.test(value))return;
      const key=JSON.stringify([label,value,kind]);
      if(seen.has(key))return;
      check(rows.length<500,'More than 500 metadata rows in one file.');
      rows.push({label,value,kind});seen.add(key);
    }
    function field(key,value){
      const label=fields.get(key.toLowerCase().replace(/[ ._-]/g,''));
      if(!label||!['string','number'].includes(typeof value))return;
      value=String(value).trim();
      if(label==='API level'){
        const m=value.match(/^(?:apilevel\/ntg6\/)?(\d{1,3})$/i);
        if(!m)return;
        value=m[1].padStart(3,'0');
      }
      if(label==='FreshUp'){
        const m=value.match(/^(?:fresh[ -]?up|fup)?\s*(\d{1,2}(?:\.\d{1,2})?)$/i);
        if(!m)return;
        value='FUP'+m[1];
      }
      add(label,value);
    }
    if(/\.json$/i.test(name)){
      const data=JSON.parse(source);
      check(data && typeof data==='object'&&!Array.isArray(data),'Expected a JSON object.');
      for(const [k,v] of Object.entries(data))field(k,v);
      const spdx=String(data.spdxVersion||'').startsWith('SPDX-2.');
      const packages=spdx?data.packages:data.bomFormat==='CycloneDX'?data.components:null;
      if(Array.isArray(packages))for(const item of packages){
        if(!item||typeof item.name!=='string'||item.name.length>80)continue;
        const ver=spdx?item.versionInfo:item.version;
        const licenses=spdx?[item.licenseDeclared||item.licenseConcluded]:
          Array.isArray(item.licenses)?item.licenses.map(l=>l?.license?.id||l?.expression):[];
        const ids=licenses.filter(l=>typeof l==='string'&&l.length<=64);
        if(/[@\\<>\x00-\x1f\u202a-\u202e]/.test(item.name)||!item.name.trim())continue;
        add(item.name,[typeof ver==='string'?ver:'Version unknown',ids.join(', ')||'License unknown'].join(' · '),'package');
      }
    }else{
      for(const line of source.split(/\r?\n/)){
        const pair=line.match(/^\s*([a-zA-Z][\w .-]{0,40})\s*[:=]\s*(.*?)\s*$/);
        if(pair)field(pair[1],pair[2].replace(/^(['"])(.*)\1$/,'$2'));
        else if(/^apilevel\/ntg6\/\d{1,3}$/i.test(line.trim()))field('apilevel',line);
      }
    }
    return rows;
  }
  // Inventory only. Read ELF header and bounded GNU note records, never executable code.
  const isElf=b=>b[0]===127 && b[1]===69 && b[2]===76 && b[3]===70;
  function elf(bytes){
    if(!isElf(bytes))return null;
    const invalid={state:'Invalid or unsupported ELF'};
    try {
      const wide=bytes[4]===2, le=bytes[5]===1;
      const view=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength);
      const u16=i=>view.getUint16(i,le),u32=i=>view.getUint32(i,le);
      const word=i=>wide?Number(view.getBigUint64(i,le)):u32(i);
      if(![1,2].includes(bytes[4])||![1,2].includes(bytes[5])||bytes[6]!==1||
          u32(20)!==1||u16(wide?52:40)!==(wide?64:52))return invalid;
      const machine=u16(18);
      const architecture=({3:'x86',8:'MIPS',20:'PowerPC',21:'PowerPC64',40:'ARM',
        62:'x86-64',183:'AArch64',243:'RISC-V'})[machine]||'Machine '+machine;
      const ids=new Set();
      let budget=4194304,records=0;
      const align=n=>Math.ceil(n/4)*4;
      function notes(pos,length){
        if(pos+length>bytes.length||(budget-=length)<0)throw Error();
        const end=pos+length;
        while(pos+12<=end){
          if(++records>16384)throw Error();
          const namesz=u32(pos),size=u32(pos+4),kind=u32(pos+8);
          pos+=12;
          const desc=pos+align(namesz),next=desc+align(size);
          if(next>end)throw Error();
          if(kind===3&&namesz===4&&u32(pos)===(le?0x00554e47:0x474e5500)){
            if(!size||size>128)throw Error();
            ids.add(Array.from(bytes.subarray(desc,desc+size),b=>b.toString(16).padStart(2,'0')).join(''));
          }
          pos=next;
        }
      }
      function table(start,stride,count,program){
        if(!count)return;
        if(!start||count>16384||stride<(program?(wide?56:32):(wide?64:40))||
            start+stride*count>bytes.length)throw Error();
        for(let i=0;i<count;i++){
          const base=start+i*stride;
          if(program&&u32(base)===4)notes(word(base+(wide?8:4)),word(base+(wide?32:16)));
          if(!program&&u32(base+4)===7)notes(word(base+(wide?24:16)),word(base+(wide?32:20)));
        }
      }
      table(word(wide?32:28),u16(wide?54:42),u16(wide?56:44),true);
      table(word(wide?40:32),u16(wide?58:46),u16(wide?60:48),false);
      return {architecture,bits:wide?64:32,order:le?'Little':'Big',
        buildId:ids.size===1?[...ids][0]:null,state:ids.size>1?'Multiple IDs':ids.size?'Recorded':'No ID read'};
    } catch {return invalid}
  }
  function identify(raw) {
    const path = raw.replaceAll('\\', '/').replace(/^(\.\/)+/, '');
    if (/^\/|^[A-Za-z]:|[\x00-\x1f\x7f]|[\u202a-\u202e]/.test(path) ||
        path.split('/').includes('..') || path.length > 1024) return;
    const name = path.split('/').pop().toLowerCase();
    if (metadataName.test(name)) return {path,name,role:"Metadata",manifest:true};
    if (targets.has(name)) return {path, name, role:targets.get(name)};
    if(name.endsWith('.elf'))return {path,name,role:'ELF candidate'};
  }
  function text(bytes) {
    const encoding = bytes[0]===255 && bytes[1]===254 ? 'utf-16le' :
                     bytes[0]===254 && bytes[1]===255 ? 'utf-16be' : 'utf-8';
    const value = new TextDecoder(encoding, {fatal:true}).decode(bytes);
    check(!value.includes('\0'));
    return value;
  }
  function streamReader(stream, signal, max) {
    const reader = stream.getReader();
    let chunk = new Uint8Array(), offset = 0, consumed = 0;
    async function read(count, keep = true) {
      check(count >= 0 && consumed + count <= max, 'Decompressed size limit exceeded.');
      const result = keep ? new Uint8Array(count) : null;
      let done = 0;
      while (done < count) {
        signal.throwIfAborted();
        if (offset === chunk.length) {
          const part = await reader.read();
          check(!part.done);
          chunk = part.value;
          offset = 0;
        }
        const take = Math.min(chunk.length-offset, count-done);
        if (keep) result.set(chunk.subarray(offset, offset+take), done);
        done += take;
        offset += take;
      }
      consumed += count;
      return result;
    }
    async function finish(zeros) {
      for (;;) {
        signal.throwIfAborted();
        const tail = chunk.subarray(offset);
        consumed += tail.length;
        check(consumed <= max && (!tail.length || (zeros && !tail.some(Boolean))),
              'Unexpected data after archive end.');
        const part = await reader.read();
        if (part.done) return;
        chunk = part.value;
        offset = 0;
      }
    }
    return {read, finish, close:()=>reader.cancel().catch(()=>{})};
  }
  const inflate = (file, type) => file.stream().pipeThrough(new DecompressionStream(type));
  async function scan(file, signal = new AbortController().signal, progress = ()=>{}, integrity = false) {
    const found = [];
    let manifestBytes=0, metadataRows=0;
    let hashed = 0, entries = 0, retained = 0, skipped = 0;
    function tick() {
      signal.throwIfAborted();
      check(++entries <= 250000, 'More than 250,000 entries.');
      if (entries % 500 === 0) progress(entries);
    }
    async function collect(raw, size, regular, getBytes, direct=false) {
      const match = direct ? {path:raw,name:raw.toLowerCase(),role:'ELF file'} : identify(raw);
      if (!match) return;
      check(found.length < 200, 'Too many matching entries.');
      const row = {...match, size, status:regular ? 'Listed' : 'Link or special entry'};
      if (match.manifest && regular) {
        if(!size||size>MiB||manifestBytes+size>4*MiB)row.status='Empty or over metadata limit';
        else {
          const bytes=await getBytes();
          manifestBytes+=size;
          try {
            row.metadata=metadata(text(bytes),row.name);
            metadataRows+=row.metadata.length;
            row.status=row.metadata.length+' recognized rows';
          } catch {row.status='Unsupported or invalid metadata';}
          check(metadataRows<=1000,'Too many metadata rows in archive.');
        }
      } else if (regular) {
        const ini = !direct && row.name.endsWith('.ini');
        if (!size || size > (ini ? 1 : 64)*MiB || hashed+size > 128*MiB)
          row.status='Empty or over size limit';
        else {
          const bytes = await getBytes();
          hashed += size;
          if(!ini)row.elf=elf(bytes);
          signal.throwIfAborted();
          if (globalThis.crypto?.subtle) {
            const digest = await crypto.subtle.digest('SHA-256',bytes);
            row.hash = Array.from(new Uint8Array(digest), b=>b.toString(16).padStart(2,'0')).join('');
            row.status='SHA-256 checked';
          } else row.status='SHA-256 unavailable';
          if (ini && retained+size <= 4*MiB) {
            retained += size;
            try { row.text=text(bytes); row.status='Ready'; }
            catch { row.status='Unsupported text encoding'; }
          }
        }
      }
      found.push(row);
    }
    check(file.size > 0 && file.size <= limit, 'Choose a nonempty archive up to 8 GiB.');
    const slice = async (start, length) => {
      check(start >= 0 && length >= 0 && start+length <= file.size);
      return new Uint8Array(await file.slice(start, start+length).arrayBuffer());
    };
    const hashes = new Map();
    if(integrity){
      check(file.size<=64*MiB, 'ZIP exceeds 64 MiB.');
      check(globalThis.crypto?.subtle,'SHA-256 unavailable');
      const signature=new DataView((await slice(0,4)).buffer).getUint32(0,true);
      check(signature===0x04034b50 || signature===0x06054b50,'Select a standard ZIP file.');
    }
    if(!integrity && file.size>=4 && isElf(await slice(0,4))){
      check(file.size<=64*MiB,'Select an ELF file up to 64 MiB.');
      await collect(file.name||'local.elf',file.size,true,()=>slice(0,file.size),true);
      return {found,entries:1,skipped};
    }
    if(!integrity && file.name && metadataName.test(file.name)){
      await collect(file.name,file.size,true,()=>slice(0,file.size));
      return {found,entries:1,skipped};
    }
    const magic = await slice(0, 4);
    if (magic[0]===80 && magic[1]===75) {
      // Only read the directory and selected component bodies. Reject split and ZIP64 archives.
      const tail = await slice(Math.max(0,file.size-65557),Math.min(file.size,65557));
      const end = new DataView(tail.buffer);
      let i=tail.length-22;
      while (i>=0 && (end.getUint32(i,true)!==0x06054b50 || i+22+end.getUint16(i+20,true)!==tail.length)) i--;
      check(i>=0);
      const n=end.getUint16(i+10,true), length=end.getUint32(i+12,true), start=end.getUint32(i+16,true);
      check(!end.getUint32(i+4,true) && n===end.getUint16(i+8,true) && n<65535 &&
            length<=32*MiB && start+length===file.size-tail.length+i, 'Unsupported ZIP layout, ZIP64 or split archive.');
      const data=await slice(start,length), view=new DataView(data.buffer);
      if(integrity)check(n<=2000,'ZIP exceeds 2,000 entries.');
      let pos=0;
      for(let j=0;j<n;j++){
        tick();
        const u16=k=>view.getUint16(pos+k,true),u32=k=>view.getUint32(pos+k,true);
        check(pos+46<=length && u32(0)===0x02014b50);
        const flags=u16(8), method=u16(10), crc=u32(16), packed=u32(20), size=u32(24);
        const nameLen=u16(28), off=u32(42), kind=(u32(38)>>>28), next=pos+46+nameLen+u16(30)+u16(32);
        check(next<=length && !u16(34) && Math.max(size,packed,off)<0xffffffff,'Invalid or ZIP64 entry.');
        const path=decode(data.subarray(pos+46,pos+46+nameLen));
        const readEntry=async()=>{
          check(!(flags&1) && (method===0||method===8) && packed<=65*MiB,'Encrypted or unsupported ZIP component entry.');
          const h=new DataView((await slice(off,30)).buffer);
          check(h.getUint32(0,true)===0x04034b50 && h.getUint16(8,true)===method && !(h.getUint16(6,true)&1));
          const len=h.getUint16(26,true), from=off+30+len+h.getUint16(28,true);
          check(from+packed<=start && decode(await slice(off+30,len))===path);
          const part=file.slice(from,from+packed);
          const r=streamReader(method===0?part.stream():inflate(part,'deflate-raw'),signal,size);
          try {
            const bytes=await r.read(size);
            await r.finish(false);
            let sum=-1;
            for(const byte of bytes){
              sum^=byte;
              for(let k=0;k<8;k++)sum=(sum>>>1)^((sum&1)?0xedb88320:0);
            }
            check((~sum>>>0)===crc,'ZIP component checksum mismatch.');
            return bytes;
          } finally { await r.close(); }
        };
        if(integrity){
          const directory=path.endsWith('/');
          check(path && path.length<=1024 && !/[\x00-\x1f\u007f\u202a-\u202e\ufffd]/.test(path)
            && !hashes.has(path) && !(flags&1) && (directory?size===0:(kind===0||kind===8)),
            'Duplicate, special or invalid ZIP entry.');
          check(size<=32*MiB && (hashed+=size)<=128*MiB,'Decompressed size limit exceeded.');
          const bytes=await readEntry();
          if(!directory)hashes.set(path,await fingerprint(bytes));
        }else if(!path.endsWith('/')) await collect(path,size,kind===0||kind===8,readEntry);
        pos=next;
      }
      check(pos===length);
      if(integrity){
        signal.throwIfAborted();
        return {hashes,sha256:await fingerprint(await file.arrayBuffer())};
      }
    } else {
      const gzip=magic[0]===31 && magic[1]===139;
      const r=streamReader(gzip?inflate(file,'gzip'):file.stream(),signal,limit);
      let longName='';
      try {
        for(;;){
          const h=await r.read(512);
          if(!h.some(Boolean)){
            check(!(await r.read(512)).some(Boolean));
            await r.finish(true);
            break;
          }
          tick();
          const field=(i,n)=>decode(h.subarray(i,i+n)).split('\0')[0];
          const oct=(i,n)=>{const s=field(i,n).trim();check(/^[0-7]+$/.test(s),'Unsupported TAR number or header.');return parseInt(s,8)};
          check(h.reduce((a,v,i)=>a+(i>=148&&i<156?32:v),0)===oct(148,8),'Invalid TAR header checksum.');
          const size=oct(124,12), type=field(156,1);
          const prefix=field(257,6)==='ustar'?field(345,155):'';
          const path=longName || (prefix?prefix+'/':'')+field(0,100);
          longName='';
          let consumed=false;
          if(type==='L'||type==='x'||type==='g'){
            check(size<=MiB,'Oversized TAR metadata.');
            const data=decode(await r.read(size));consumed=true;
            if(type==='L')longName=data.split('\0')[0];
            else {
              check(!/\d+ (?:size|GNU\.sparse\.[^=]+)=/.test(data),'Unsupported TAR extension.');
              if(type==='x')longName=data.match(/(?:^|\n)\d+ path=([^\n]*)/)?.[1]||'';
            }
          } else if(type!=='5'){
            if(type==='S')throw Error('Sparse TAR entries are unsupported.');
            if(type && !['0','1','2'].includes(type)) skipped++;
            await collect(path,size,!type||type==='0',async()=>{consumed=true;return r.read(size)});
          }
          await r.read((consumed?0:size)+(512-size%512)%512,false);
        }
      } finally { await r.close(); }
    }
    return {found,entries,skipped};
  }
  function compare(a,b) {
    return [...targets.keys()].map(name=>{
      const sides=[a,b].map(rows=>rows.filter(r=>r.name===name));
      const [x,y]=sides.map(rows=>rows[0]);
      const labels=sides.map(rows=>!rows.length?'Missing':rows.length>1?'Multiple':
        !rows[0].hash?'Unavailable':rows[0].size.toLocaleString('en-US')+' B');
      let result='Unknown';
      if(sides.every(rows=>rows.length===1 && rows[0].hash))
        result=x.hash===y.hash?'Identical':'Changed';
      return {name:name==='remoteui'?'RemoteUI':name,labels,result};
    });
  }
  async function fingerprint(bytes){
    const value=await crypto.subtle.digest('SHA-256',bytes);
    return Array.from(new Uint8Array(value),b=>b.toString(16).padStart(2,'0')).join('');
  }
  async function compareZip(a,b,signal=new AbortController().signal){
    const left=await scan(a,signal,undefined,true);
    signal.throwIfAborted();
    const right=await scan(b,signal,undefined,true);
    signal.throwIfAborted();
    const counts={same:0,changed:0,added:0,removed:0}, changes=[];
    for(const path of new Set([...left.hashes.keys(),...right.hashes.keys()])){
      const x=left.hashes.get(path),y=right.hashes.get(path);
      const state=!x?'added':!y?'removed':x===y?'same':'changed';
      counts[state]++;
      if(state!=='same')changes.push({path,state});
    }
    return {sha256:[left.sha256,right.sha256],counts,changes};
  }
  return {scan,compare,metadata,elf,compareZip};
})();
if (typeof module !== 'undefined') module.exports = BackupAnalyzer;
