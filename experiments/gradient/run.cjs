"use strict";
const assert=require("node:assert/strict");
const {cases,rules,save,replay,equal,pattern}=require("./contact.cjs");
const {choices,local,step}=require("./rule.cjs");
const {index}=require("../sprout/rule.cjs");
const {copy,validate}=require("../edge/run.cjs");
const {read}=require("../edge/law.cjs");
const {start}=require("../loop/run.cjs");
const {peel}=require("../loop/audit.cjs");
const {rng}=require("../rewire/scale.cjs");
const {twice}=require("../sprout/run.cjs");

// Everything below is observation. The rule only receives g, I, mode,
// kind, mutual and the fresh node allocator. No meeting event is offered.
function contact(g,I){
 for(const h of I.forks){
  const a=read(g,h);
  if(!a)continue;
  const d=read(g,a.f);
  if(d&&d.f===h&&new Set([a.t,a.h,a.p,a.q,a.b,d.t,d.h,d.p,d.q,d.b]).size===10)
   return [a.t,a.h,d.h,d.t];
 }
}
function recover(g){
 const {core}=peel(g);
 const ring=[core.values().next().value];
 let prev;
 while(true){
  const cur=ring.at(-1),v=[...g.get(cur)].find(([u,b])=>b&&core.has(u)&&u!==prev)?.[0];
  if(v===ring[0])break;
  assert(v!==undefined&&!ring.includes(v));ring.push(v);prev=cur;
 }
 assert.equal(ring.length,core.size);
 return ring;
}
function extend(ring,a,z){
 const m=ring.length,i=ring.indexOf(a.t);
 if(i<0)return false;
 const d=ring[(i+1)%m]===a.h?1:-1;
 if(ring[(i+d+m)%m]!==a.h||ring[(i-d+m)%m]!==a.r||ring[(i+2*d+m)%m]!==a.f)return false;
 ring.splice(d===1?i:i+1,0,z);return true;
}
function series(g,I,ring,mode,kind,mutual,random,inspect=null,limit=2048){
 const original=ring.length,initial=g.size,initialHot=validate(g).lights;
 let count=0,S=0,steps=0,alloc=initial,sites=null,pair=null,reason="",balance=0;
 const marks=[],ticks=[],moves=[0,0],fresh=()=>alloc++;
 while(true){
  const {out,map}=choices(g,I,mode,kind,mutual);
  if(!sites){
   sites=contact(g,I);
   if(sites){
    if(pattern(map,sites)!=="2112"||map.size!==4){reason="shape";break}
    count=0;
    if(!pair)pair=[[map.get(sites[0]).path[0],map.get(sites[1]).path[0]],
                  [map.get(sites[2]).path[0],map.get(sites[3]).path[0]]];
   }
  }
  if(pair&&pair.some(group=>![...map.values()].some(x=>x.path[0]===group[0]&&
      x.neighbors.some(v=>map.get(v).path[0]===group[1])))){reason="identity";break}
  if(sites&&pattern(map,sites)==="1221"){
   assert.equal(count,kind==="bit"?4:2);
   marks.push(S);ticks.push(steps-count);sites=null;
  }
  if(marks.length===7)reason=twice(marks)&&moves.every(x=>x>0)?"hit":"rhythm";
  else if(!out.length)reason="idle";
  else if(steps>=limit)reason="limit";
  else if(sites&&count>=(kind==="bit"?4:2))reason="shape";
  const e=reason?null:out[Math.floor(random(out)*out.length)];
  if(inspect)inspect({g,I,ring,sites,out,map,e,steps,S,marks,reason});
  if(reason)break;
  if(sites){
   if(!local(e)){reason=e.op==="move"?"early":e.op;break}
   count++;
  }else{
   if(e.op!=="move"){reason=e.op;break}
   const who=pair.findIndex(group=>group.includes(e.a.b)&&group.includes(e.a.p));
   if(who<0||!extend(ring,e.a,alloc)){reason="off";break}
   S++;moves[who]++;
  }
  balance+=+(e.op==="grow")-+(e.op==="shrink");
  I=step(g,I,e,fresh);steps++;
 }
 const final=validate(g);
 assert.equal(g.size,initial+2*S);
 assert.equal(final.lights,initialHot+S+balance);
 assert.equal(ring.length,original+S);
 if(reason==="hit"){
  assert.equal(balance,0);assert.deepEqual(peel(g).core,new Set(ring));
  assert.equal(S,63*(original-4));
 }
 return {steps,S,A:moves[0],B:moves[1],turns:marks.length,marks:marks.join("/"),ticks:ticks.join("/"),
   tickOK:+twice(ticks),reason};
}
function fromSeed(row,kind,mutual,ref,inspect=null){
 const v=cases[row-1],seed=+v.seed,mode=v.mode;
 const random=rng(seed+20000000+(+v.j)*1000000),{g}=start(+v.n,seed);
 let I=index(g),alloc=g.size;
 for(let t=0;t<=64;t++){
  if(contact(g,I)){
   const same=+equal(g,ref);
   if(!same){
    const {core}=peel(g);
    if(core.size<6||core.size+6!==[...g.keys()].filter(x=>[...g.get(x).values()].some(Boolean)).length)
     return {t,same,reason:"different"};
   }
   return {t,same,...series(g,I,recover(g),mode,kind,mutual,random,inspect)};
  }
  const {out}=choices(g,I,mode,kind,mutual);
  if(!out.length||t===64)return {t,same:0,reason:"noContact"};
  I=step(g,I,out[Math.floor(random()*out.length)],()=>alloc++);
 }
}
function main(){
 const runs=[],starts=[];
 cases.forEach((v,i)=>replay(i+1,s=>{
  if(s.num!==1)return;
  for(const kind of rules)for(const mutual of [0,1]){
   const tag={row:i+1,kind,mutual};
   for(let j=0;j<16;j++){
    const g=copy(s.g);
    const result=series(g,index(g),s.ring.slice(),s.mode,kind,mutual,rng(90000000+100*(i+1)+j));
    runs.push({...tag,j,...result});
   }
   const a=fromSeed(i+1,kind,mutual,s.g);
   starts.push({...tag,t:a.t,same:a.same,turns:a.turns||0,marks:a.marks||"",reason:a.reason});
  }
  if((i+1)%3===0)console.log(i+1,"cases");
 }));
 save("runs",runs);save("starts",starts);
 for(const kind of rules)for(const m of [0,1]){
  const sub=a=>a.filter(r=>r.kind===kind&&r.mutual===m);
  console.log(kind,m,sub(runs).filter(r=>r.reason==="hit").length,
   sub(starts).filter(r=>r.same).length,sub(starts).filter(r=>r.reason==="hit").length);
 }
}
if(require.main===module)main();
module.exports={series,fromSeed,contact,recover};
