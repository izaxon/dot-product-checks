"use strict";
const assert=require("node:assert/strict");
const {cases,replay,equal}=require("./contact.cjs");
const {index}=require("../sprout/rule.cjs");
const {apply,adjacent,deg}=require("../edge/law.cjs");
const {choices,step}=require("./rule.cjs");
const {copy,validate}=require("../edge/run.cjs");
const {certificate}=require("../sprout/audit.cjs");

let total=0;
cases.forEach((v,i)=>replay(i+1,s=>{
 const {g,e,mode}=s;
 assert(certificate(s));
 // Independent two-set criterion, without actually changing the graph.
 const released=new Set([e.a.q,e.d.q]);
 const [x,y]=[e.a,e.d].map(a=>adjacent(g,a.b,0).filter(w=>!deg(g,w)||released.has(w)));
 assert(x.length&&y.length&&new Set([...x,...y]).size>=2);
 const ref=copy(g);apply(ref,e);
 for(const rev of [false,true]){
  const h=copy(g,rev);
  const first=choices(h,index(h),mode,"swap",true).out;
  assert.equal(first.length,2);
  for(const a of first){
   assert.equal(a.op,"swap");
   const u=copy(h),I=step(u,index(u),a);
   validate(u);
   const free=choices(u,I,mode,"swap",false).out.map(x=>x.op).sort();
   assert.deepEqual(free,["move","swap"]);
   const next=choices(u,I,mode,"swap",true).out;
   assert.equal(next.length,1);assert.equal(next[0].op,"swap");
   step(u,I,next[0]);validate(u);
   assert(equal(u,rev?copy(ref,true):ref));
  }
 }
 total++;
}));
assert.equal(total,189);
console.log("Matching criterion and both orders with original and relabelled vertices:",total);
