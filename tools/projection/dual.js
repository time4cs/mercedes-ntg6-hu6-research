// SPDX-License-Identifier: MIT
// Original, synthetic scenes. Coordinates are in reference pixels.
const Dual = (() => {
  const mint = '#79f6dc', white = '#f4f8ff';
  function line(c, points, color, width) {
    c.beginPath();
    for (const [x,y] of points) c.lineTo(x,y);
    c.strokeStyle=color;
    c.lineWidth=width;
    c.stroke();
  }
  function label(c, text, x, y, size, color=white) {
    c.textAlign='center';
    c.font='600 '+size+'px system-ui';
    c.fillStyle=color;
    c.fillText(text,x,y);
  }
  // Distances are in metres. The map stays north-up as the camera follows the car.
  const stops=[[0,0],[0,-180],[140,-180],[140,-340],[260,-340]];
  const names=['Harbor Road','Park Lane','Quay Street','Marina'];
  function position(progress){
    let distance=Math.min(100,Math.max(0,progress))*6;
    for(let i=0;i<4;i++){
      const [x,y]=stops[i], [u,v]=stops[i+1];
      const length=Math.hypot(u-x,v-y);
      if(distance<length||i===3){
        const f=distance/length;
        return {x:x+(u-x)*f,y:y+(v-y)*f,east:u>x,remaining:Math.ceil(length-distance),
          street:names[i],sign:['↱','↰','↱','⚑'][i]};
      }
      distance-=length;
    }
  }
  function ring(c,r,a,b,color,width){
    c.beginPath();c.arc(0,0,r,a,b);c.lineWidth=width;c.strokeStyle=color;c.stroke();
  }
  const faces=new Map();
  function face(tach){
    if(faces.has(tach))return faces.get(tach);
    const plate=document.createElement('canvas');
    plate.width=plate.height=670;
    const c=plate.getContext('2d');
    c.translate(335,335);
    const g=c.createRadialGradient(0,0,85,0,0,320);
    for(const [t,col] of [[0,'#06101c'],[.7,'#102844'],[.9,'#144570'],[1,'#020812']])g.addColorStop(t,col);
    c.fillStyle=g;c.beginPath();c.arc(0,0,326,0,7);c.fill();
    const rim=c.createLinearGradient(0,-325,0,325);
    ['#f9ffff','#52677c','#effaff','#405067','#c3e3ff'].forEach((col,i)=>rim.addColorStop(i/4,col));
    ring(c,321,0,7,rim,9);
    ring(c,310,0,7,'#5897c8',2);
    const count=tach?8:13;
    for(let i=0;i<=count*5;i++){
      const a=Math.PI*(.75+1.5*i/(count*5));
      const at=r=>[r*Math.cos(a),r*Math.sin(a)];
      const color=tach&&i>=32?'#ff665c':white;
      line(c,[at(i%5?286:265),at(300)],color,i%5?2:6);
      if(i%5===0){
        const [x,y]=at(230);
        label(c,String(i/5*(tach?1:20)),x,y+14,38,color);
      }
    }
    label(c,tach?'×1000 / min':'km/h',0,-112,30,'#bcddfa');
    label(c,tach?'90°C':'482 km',0,222,39);
    ring(c,269,.34*Math.PI,.66*Math.PI,'#37516c',10);
    ring(c,269,(tach ? .50 : .42)*Math.PI,.66*Math.PI,'#59d6ff',10);
    faces.set(tach,plate);
    return plate;
  }
  function dial(c,x,speed,tach){
    c.drawImage(face(tach),x-335,25);
    c.save();c.translate(x,360);
    const value=tach?0.8+speed/45:speed;
    const a=Math.PI*(.75+1.5*value/(tach?8:260));
    ring(c,307,.75*Math.PI,a,'#6bf1ff',6);
    c.rotate(a);
    c.fillStyle='#ff5a47';
    c.beginPath();c.moveTo(98,-9);c.lineTo(299,0);c.lineTo(98,9);c.fill();
    c.rotate(-a);
    ring(c,96,0,7,'#527ba2',3);
    label(c,tach?value.toFixed(1):String(speed),0,26,74);
    c.restore();
  }
  function map(c,p){
    c.save();
    c.translate(960,452);c.scale(1.7,1.7);c.translate(-p.x,-p.y);
    c.fillStyle='#203f42';c.fillRect(-182,-410,140,188);
    c.fillStyle='#10496c';c.fillRect(308,-820,640,1300);
    for(let i=-16;i<=16;i++){
      line(c,[[i*70,-820],[i*70,430]],'#2b4057',5);
      line(c,[[-640,i*60],[308,i*60]],'#2b4057',5);
    }
    line(c,[[-640,100],[80,-340],[308,-340]],'#42617a',9);
    line(c,[[292,-840],[292,480]],'#62849d',7);
    label(c,'West Park',-112,-310,18,'#8dc6a4');
    label(c,'Marina',370,-277,22,'#76bfea');
    c.lineJoin='round';
    line(c,stops,'#061529',20);line(c,stops,'#38bcff',11);
    c.fillStyle=mint;c.beginPath();c.arc(260,-340,11,0,7);c.fill();
    c.translate(p.x,p.y);
    if(p.east)c.rotate(Math.PI/2);
    const arrow=new Path2D('M0 -33 L24 23 L0 15 L-24 23 Z');
    c.strokeStyle='#014475';c.lineWidth=5;c.stroke(arrow);
    c.fillStyle=white;c.fill(arrow);c.restore();
  }
  function cluster(canvas,mode,step){
    const c=canvas.getContext('2d'),p=position(step);
    c.save();
    c.fillStyle='#102236';c.fillRect(0,0,1920,720);
    if(mode!=='turn')map(c,p);
    c.fillStyle='#061322ee';c.fillRect(0,0,1920,84);c.fillRect(0,630,1920,90);
    const speed=step>=100?0:48;
    label(c,'18.5°C',754,56,35);
    label(c,'20:14',1166,56,35);
    label(c,speed+' km/h',960,61,52);
    c.fillStyle='#08192ef5';c.fillRect(715,99,490,138);
    label(c,p.remaining?p.sign+'  '+p.remaining+' m':'Arrived',960,161,56,mint);
    label(c,p.street,960,214,39);
    if(mode==='turn')label(c,p.sign,960,540,274,mint);
    label(c,'C     •     '+(speed?'D4':'P')+'     •     '+(step*0.006).toFixed(1)+' km',960,689,36,'#b4d9f9');
    if(mode!=='wide'){dial(c,352,speed,false);dial(c,1568,speed,true)}
    c.restore();
  }
  function media(canvas){
    const c=canvas.getContext('2d');
    const g=c.createLinearGradient(0,0,1920,720);
    g.addColorStop(0,'#26346a');
    g.addColorStop(1,'#081628');
    c.fillStyle=g;
    c.fillRect(0,0,1920,720);
    for(let i=0;i<36;i++){
      const h=46+Math.abs(Math.sin(i*.26)*Math.cos(i*.47))*390;
      line(c,[[135+i*16,360-h/2],[135+i*16,360+h/2]],i<21?mint:'#708beb',10);
    }
    label(c,'MEDIA    /    SIMULATION',1280,212,40,mint);
    label(c,'Night Drive',1280,362,112);
    line(c,[[865,466],[1695,466]],'#405172',12);
    line(c,[[865,466],[1205,466]],mint,12);
    label(c,'01:24      /      03:25',1280,555,42);
  }
  return {cluster,media,position};
})();

if(typeof module==="object")module.exports=Dual;
