"use strict";
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
const {rng}=require("../rewire/scale.cjs");
const {csv}=require("../rewire/engine.cjs");
const {seeds}=require("../self/graph.cjs");
const {join,adjacent}=require("../edge/law.cjs");
const {index}=require("../sprout/rule.cjs");
const {certificate}=require("../sprout/audit.cjs");
const {twice}=require("../sprout/run.cjs");
const {choices,advance}=require("./rule.cjs");

function start(n,seed,edges=seeds(n,seed).edges,rev=false){
 const id=v=>rev?1000000-3*v:v;
 const g=new Map(Array.from({length:n},(_,i)=>[id(i),new Map()]));
 const k=Math.floor(rng(seed+10000000)()*edges.length);
 edges.forEach(([u,v],i)=>join(g,id(u),id(v),+(i===k)));
 return {g,id,k};
}
// Passive observer: unique path in the active tree before its first closure.
function route(g,u,v){
 const paths=new Map([[u,[u]]]);
 for(const [x,p] of paths){
  if(x===v)return p;
  for(const w of adjacent(g,x))if(!paths.has(w))paths.set(w,[...p,w]);
 }
 throw Error("disconnected positive graph");
}
function extend(ring,e,z){
 const {r,t,h,f}=e.a;
 const i=ring.indexOf(t),m=ring.length;
 if(i<0)return false;
 const d=ring[(i+1)%m]===h?1:-1;
 if(ring[(i+d+m)%m]!==h||ring[(i-d+m)%m]!==r||ring[(i+2*d+m)%m]!==f)return false;
 ring.splice(d===1?i:i+1,0,z);
 return true;
}
function simulate(n,seed,j,mode,edges,inspect=null,rev=false){
 const {g,id,k}=start(n,seed,edges,rev),I=index(g),random=rng(seed+20000000+j*1000000);
 let alloc=n;
 const fresh=()=>id(alloc++);
 let steps=0,S=0,turn=0,add=0,cut=0,closed=0,early=0,m=0,cert=0,first=0,ring=[],pair;
 const marks=[],ticks=[],moves=[0,0];
 let reason="";
 while(true){
  const {events,heads,extra}=choices(g,I,mode);
  if(!steps)assert(!heads.size&&!I.forks.size&&!extra.length);
  if(heads.size&&!first)first=steps;
  if(closed&&!reason&&!cert&&!extra.length&&certificate({g,heads})){
   cert=steps;pair=[...heads.values()];
  }
  if(cert){
   assert(!extra.length&&events.length&&events.every(e=>e.a));
   for(const p of pair){
    const y=heads.get(p.b);assert(y&&y.p===p.p&&y.q===p.q);
   }
  }
  if(!reason){
   if(turn===7&&cert)reason=twice(marks)&&moves.every(x=>x>0)?"hit":"failed";
   else if(!events.length)reason="idle";
   else if(steps>=(cert?2048:64))reason="limit";
  }
  const e=reason?null:events[Math.floor(random()*events.length)];
  if(inspect)inspect({g,I,events,heads,extra,e,steps,S,turn,add,cut,closed,cert,ring,reason});
  if(reason)break;
  steps++;
  if(e.op==="link"||e.op==="bridge"){
   if(closed){reason="second";advance(g,I,e,fresh);continue}
   closed=steps;early=+(!S&&!turn);
   ring=route(g,e.u,e.v);
   if(e.op==="bridge")ring.push(id(alloc+1),id(alloc));
   m=ring.length;
   if(!early)reason="prior";
   else if(m<6)reason="short";
  }else if(e.op==="move"){
   if(closed&&!extend(ring,e,id(alloc)))reason="off";
   if(cert&&turn){
    const who=pair.findIndex(p=>p.b===e.a.b);assert(who>=0);moves[who]++;
   }
   S++;
  }else if(e.op==="turn"){
   turn++;
   if(closed&&!cert)reason="premature";
   if(cert){marks.push(S);ticks.push(steps)}
  }else if(e.op==="add")add++;
  else if(e.op==="cut")cut++;
  advance(g,I,e,fresh);
 }
 return {n,seed,j,mode,k,steps,add,cut,closed,early,m,first,cert,S,turn,A:moves[0],B:moves[1],
   marks:marks.join("/"),ticks:ticks.join("/"),tickOK:+twice(ticks),reason};
}
const modes=["old","link","bridge"];
function save(name,rows){fs.writeFileSync(path.join(__dirname,name+".csv"),csv(rows))}
function run(n){
 const data=[],good=[];
 for(let i=1;i<=4096;i++){
  const seed=50000000+100000*n+i,{edges}=seeds(n,seed);
  for(const mode of modes)for(let j=0;j<4;j++){
   const v=simulate(n,seed,j,mode,edges);data.push(v);
   if(v.reason==="hit")good.push(v);
  }
 }
 save("trials"+n,data);
 for(const mode of modes){
  const rows=data.filter(x=>x.mode===mode);
  console.log(n,mode,"closed",rows.filter(x=>x.closed).length,"cert",rows.filter(x=>x.cert).length,"hit",good.filter(x=>x.mode===mode).length);
 }
}
if(require.main===module)for(const n of process.argv.length>2?process.argv.slice(2).map(Number):[18,20,22,24,26,28])run(n);
module.exports={simulate,start,save};
