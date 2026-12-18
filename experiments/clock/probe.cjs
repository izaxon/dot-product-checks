"use strict";
const {driver,lists,save}=require("./run.cjs");
const {setup,encode}=require("../phase/run.cjs");
const {validate}=require("../twin/run.cjs");
const {fire}=require("./law.cjs");
const {mark,local}=require("./local.cjs");
const assert=require("node:assert/strict");
function test(mode,name,seed,H=4096){
 const x=setup(0),want=driver(name,seed),visits=[0,0],seen=[],expected=[];
 let events=0,updates=0,swaps=0,previous=-1,lead=0,falseYes=0,falseNo=0;
 for(let j=4;j<=H;j*=2)expected.push(j);
 assert(!mark(x));
 function observe(t,count){
  const S=(x.g.size-6)/2;
  updates++;
  const actual=count===2&&t[0]===1&&t[1]===1;
  const measured=mark(x);
  falseYes+=+(measured&&!actual);
  falseNo+=+(!measured&&actual);
  if(actual)seen.push(S);
  for(const i of [0,1])if(t[i]!==null)visits[i]++;
  if(count===1&&t.includes(null)){
   const active=+(t[0]===null);
   if(previous>=0&&previous!==active)swaps++;
   previous=active;
  }else previous=-1;
  lead=Math.max(lead,Math.abs(visits[0]-visits[1]));
  if(mode==="pass"||mode==="local"){
   assert.equal(visits[0]+visits[1],S);
   assert.equal(t.some(Boolean),actual);
   assert.equal(measured,actual);
  }
 }
 while(x.g.size<6+2*H){
  const n=mode==="local"?local(x,want(),observe):fire(x,mode,want(),observe);
  if(!n)break;
  events++;
 }
 validate(x);
 if(["local","pass"].includes(mode))assert.deepEqual(seen,expected);
 return {mode,name,seed,events,updates,A:visits[0],B:visits[1],lead,swaps,
         hits:seen.length,falseYes,falseNo,marks:encode(seen)};
}
if(require.main===module){
 const rows=[];
 for(const mode of ["free","pair","pass","local"]){
  const group=[...lists()].map(([name,seed])=>test(mode,name,seed));
  const sum=k=>group.reduce((v,r)=>v+r[k],0);
  console.log(mode,group.length,["hits","updates","falseYes","falseNo","swaps"].map(k=>[k,sum(k)]));
  rows.push(...group);
 }
 save("probe.csv",rows);
}
module.exports={test};
