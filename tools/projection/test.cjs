// SPDX-License-Identifier: MIT
const assert=require('node:assert/strict'),{layout,select}=require('./projection.js');
const stock={width:1280,height:720},wide={width:1920,height:720};
assert.equal(select([stock,wide],stock),wide);
assert.equal(select([stock],stock),stock);
assert.equal(select([stock],wide),null);
assert.equal(select([],stock),null);
assert.throws(()=>layout(0,720));
assert.throws(()=>layout(1280,720,1920,720,'unsupported'));
assert.deepEqual(layout(1920,720).touch(1919,719),{x:1919,y:719});
const fit=layout(1280,720);
assert.equal(fit.coverage,2/3);
assert.equal(fit.touch(319,10),null);
assert.equal(fit.touch(1600,10),null);
assert.deepEqual(fit.touch(320,0),{x:0,y:0});
const crop=layout(1280,720,1920,720,'crop');
assert.equal(crop.retained,2/3);
assert.deepEqual(crop.touch(0,0),{x:0,y:120});
assert.equal(layout(1280,720,1920,720,'stretch').native,false);
for(const [w,h] of [[1280,708],[1280,720],[1920,720],[960,540],[720,1280]]){
 for(const mode of ['fit','stretch','crop']){
 const t=layout(w,h,1920,720,mode);
 assert.equal(t.touch(NaN,1),null);
 assert.equal(t.touch(1920,720),null);
 const p=t.touch(960,360);
 assert(Math.abs(p.x-w/2)<1e-6&&Math.abs(p.y-h/2)<1e-6);
 if(mode!=='stretch')assert.equal(t.sx,t.sy);
 }}
console.log('Projection tests passed')
const {position}=require('./dual.js');
for(const [step,x,y] of [[0,0,0],[30,0,-180],[60,140,-220],[80,140,-340],[100,260,-340]]){
 const p=position(step);
 assert.equal(p.x,x);assert.equal(p.y,y);
}
assert.equal(position(100).remaining,0);
assert.equal(position(30).east,true);
assert.equal(position(60).east,false);
