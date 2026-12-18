"use strict";
const assert=require("node:assert/strict");
const {cases,replay,pattern}=require("../gradient/contact.cjs");
const {contact,recover}=require("../gradient/run.cjs");
const {copy,validate}=require("../edge/run.cjs");
const {peel}=require("../loop/audit.cjs");
const {index}=require("../sprout/rule.cjs");
const {twice}=require("../sprout/run.cjs");
const {rng}=require("../rewire/scale.cjs");
const {select,step}=require("./rule.cjs");
const policies=["Q","FV","FR","VR","FVR1","FVR"];
function extend(ring,a,fresh){
 const m=ring.length,i=ring.indexOf(a.t);
 if(i<0)return false;
 const d=ring[(i+1)%m]===a.h?1:-1;
 if(ring[(i+d+m)%m]!==a.h||ring[(i-d+m)%m]!==a.r||ring[(i+2*d+m)%m]!==a.f)return false;
 ring.splice(d===1?i:i+1,0,fresh);
 return true;
}
function series(g,I,ring,mode,policy,random,rev=false,inspect=null,limit=2048){
 const m=ring.length,n=g.size,lights=validate(g).lights;
 let count=0,S=0,steps=0,alloc=n,sites=null,pair=null,reason="",balance=0;
 const marks=[],ticks=[],moves=[0,0],bits=[],FVR={F:0,V:0,R:0};
 const name=i=>rev?1000000-3*i:i,fresh=()=>name(alloc++);
 while(true){
  const {out,map,blocked}=select(g,I,mode,policy);
  if(!sites){
   sites=contact(g,I);
   if(sites){
    if(pattern(map,sites)!=="2112"||map.size!==4){reason="shape";break}
    count=0;
    if(!pair)pair=[[0,1],[2,3]].map(group=>group.map(i=>map.get(sites[i]).path[0]));
   }
  }
  if(pair&&pair.some(group=>![...map.values()].some(x=>x.path[0]===group[0]&&
      x.neighbors.some(v=>map.get(v).path[0]===group[1])))){reason="identity";break}
  if(sites&&pattern(map,sites)==="1221"){
   assert.equal(count,4);assert.equal(balance,0);
   marks.push(S);ticks.push(steps-count);sites=null;
  }
  if(marks.length===7)reason=twice(marks)&&moves.every(x=>x>0)?"hit":"rhythm";
  else if(!out.length)reason="idle";
  else if(steps>=limit)reason="limit";
  else if(sites&&count>=4)reason="shape";
  // Uniform sampling. No target, score or observer enters select().
  const e=reason?null:out[Math.floor(random()*out.length)];
  if(inspect)inspect({g,I,ring,sites,out,map,blocked,e,steps,S,marks,reason});
  if(reason)break;
  for(const x of blocked)FVR[x.reason]++;
  if(sites){
   if(!["grow","shrink"].includes(e.op)){reason=e.op==="move"?"early":e.op;break}
   count++;bits.push(e.op==="grow"?"+":"-");
  }else{
   if(e.op!=="move"){reason=e.op;break}
   const who=pair.findIndex(group=>group.includes(e.a.b)&&group.includes(e.a.p));
   if(who<0||!extend(ring,e.a,name(alloc))){reason="off";break}
   S++;moves[who]++;
  }
  balance+=+(e.op==="grow")-+(e.op==="shrink");
  I=step(g,I,e,fresh);steps++;
 }
 const final=validate(g);
 assert.equal(g.size,n+2*S);assert.equal(final.lights,lights+S+balance);
 assert.equal(ring.length,m+S);
 if(reason==="hit"){
  assert.equal(steps,28+S);assert.deepEqual(peel(g).core,new Set(ring));
  assert.equal(S,63*(m-4));
 }
 return {steps,S,A:moves[0],B:moves[1],turns:marks.length,marks:marks.join("/"),ticks:ticks.join("/"),
   tickOK:+twice(ticks),bits:bits.join(""),...FVR,reason};
}
function main(){
 const runs=[];
 cases.forEach((v,i)=>replay(i+1,s=>{
  if(s.num!==1)return;
  for(const policy of policies)for(let j=0;j<16;j++){
   const g=copy(s.g);
   const result=series(g,index(g),s.ring.slice(),s.mode,policy,rng(90000000+100*(i+1)+j));
   runs.push({row:i+1,policy,j,...result});
  }
  if((i+1)%3===0)console.log(i+1,"cases");
 }));
 saveHere("runs",runs);
 for(const policy of policies){
  const sub=runs.filter(r=>r.policy===policy);
  console.log(policy,sub.filter(r=>r.reason==="hit").length);
 }
}
function saveHere(name,data){
 const {csv}=require("../rewire/engine.cjs");
 require("node:fs").writeFileSync(require("node:path").join(__dirname,name+".csv"),csv(data));
}
if(require.main===module)main();
module.exports={series,recover,saveHere,policies};
