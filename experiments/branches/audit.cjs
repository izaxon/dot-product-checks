"use strict";
// Independent formulation on integer distances along three semi-infinite rays.
// There is no graph builder and no sorting into port classes in this simulator.
function assert(ok){if(!ok)throw Error("Y crosscheck failed")}
const name=([a,p,d])=>p?"ABC"[a]+p+(d===1?"+":"-"):"O"+"ABC"[a];
const text=x=>x.map(name).sort().join(" ");
function advance(x,flags=true){
 const arrivals=x.map(([a,p,d])=>[a,p+d,d]);
 return arrivals.map(([a,p,d])=>{
  if(p===0){
   if(flags&&!arrivals.some(e=>e[1]===2)){
    const near=[0,1,2].filter(k=>arrivals.some(([b,q])=>q===1&&b===k));
    const other=[0,1,2].filter(k=>k!==a&&near.includes(k)===near.includes(a));
    if(other.length===1)return [other[0],0,1];
   }
   return [a,0,1];
  }
  let closeBelow=false,closeAbove=false,far=false;
  for(const [b,q] of arrivals){
   const dist=a===b?Math.abs(p-q):p+q;
   if(dist===2)far=true;
   if(dist===1){
    if(q<p)closeBelow=true;
    else closeAbove=true;
   }
  }
  return [a,p,flags&&!far&&closeBelow!==closeAbove?-d:d];
 });
}
function run(x,t,flags=true){
 for(let i=0;i<t;i++)x=advance(x,flags);
 return x;
}
function decode(s){
 const [head,...lines]=s.trim().split(/\r?\n/),keys=head.split(",");
 return lines.map(line=>Object.fromEntries(line.split(",").map((v,i)=>[keys[i],v])));
}
function test(files){
 const writes=new Map(decode(files["writes.csv"]).map(r=>[r.start,r]));
 const probes=new Map(decode(files["probes.csv"]).map(r=>[[r.start,r.t,r.arm].join("/"),r]));
 const ports=decode(files["ports.csv"]);
 for(const r of ports){
  const x=run([[+r.a,12,-1],[+r.b,12+Number(r.delta),-1]],36,r.flags==="1");
  assert(r.end===text(x));
 }
 const sites=Array.from({length:24},(_,i)=>[i%3,3+Math.floor(i/3),-1]);
 let trials=0,stored=0,reads=0;
 const close=([a,p],[b,q])=>a===b&&Math.abs(p-q)<3;
 for(let a=0;a<24;a++)for(let b=0;b<a;b++)for(let c=0;c<b;c++){
  const start=[sites[a],sites[b],sites[c]];
  if(start.some((u,i)=>start.slice(i+1).some(v=>close(u,v))))continue;
  trials++;
  const x=run(start,40),y=advance(x),z=advance(y);
  const local=s=>s.filter(u=>u[1]<=8);
  const monitor=s=>s.filter(u=>u[1]>=12&&u[2]===1);
  const good=[x,y,z].every(f=>local(f).length===2&&f.some(e=>e[1]>24&&e[2]===1))
     &&text(local(x))===text(local(z))&&text(local(x))!==text(local(y));
  assert(good===writes.has(text(start)));
  assert(run(start,40,false).every(e=>e[1]>24));
  if(!good)continue;
  stored++;
  for(const [t,h] of [[40,x],[41,y]])for(let k=0;k<3;k++){
   const r=probes.get([text(start),t,k].join("/"));
   const old=run(h,40),end=run(h.concat([[k,18,-1]]),40);
   const extra=monitor(end).filter(u=>!monitor(old).map(name).includes(name(u)));
   const inside=q=>text(q.filter(e=>e[1]<12));
   assert(inside(end)===r.after&&text(extra)===r.signal);
   assert((inside(end)===inside(old))===(r.intact==="1"));
   assert((text(extra)!=="ABC"[k]+"22+")===(r.read==="1"));
   assert(extra.some(e=>e[0]!==k)===(r.turn==="1"));
   reads++;
  }
 }
 assert(trials===1244&&stored===writes.size&&reads===probes.size);
 return {ports:ports.length,trials,stored,reads};
}
// Post-test. Check blind readout on C queries in a window after the writing signal.
// Rays are infinite. A bit is recovered only from the arm at distance 20.
function words(n,hold){
 let bitsRead=0;
 for(let k=0;k<2**n;k++){
  const word=k.toString(2).padStart(n,"0");
  let x=[[2,3,-1],[2,6,-1],[2,10,-1]];
  for(let j=0;j<n;j++){
   const d=58+(40+hold)*j;
   x.push([+word[j],d,-1],[2,d+hold,-1]);
  }
  x=run(x,40);
  let result="";
  for(let j=0;j<n;j++){
   x=run(x,hold);x=run(x,40);
   const answer=x.filter(([a,p,d])=>a!==2&&p===20&&d===1);
   assert(answer.length===1);
   result+=answer[0][0];bitsRead++;
  }
  assert(result===word);
 }
 return bitsRead;
}
if(require.main===module){
 const files={};
 for(const n of ["ports.csv","writes.csv","probes.csv"])
  files[n]=require("node:fs").readFileSync(require("node:path").join(__dirname,n),"utf8");
 console.log(test(files),words(8,40),words(4,80),words(4,240));
}
module.exports={test,words};
