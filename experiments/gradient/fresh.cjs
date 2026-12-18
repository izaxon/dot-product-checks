"use strict";
const {save}=require("./contact.cjs");
const {series,contact,recover}=require("./run.cjs");
const {start}=require("../loop/run.cjs");
const {certificate}=require("../sprout/audit.cjs");
const {index}=require("../sprout/rule.cjs");
const {read}=require("../edge/law.cjs");
const {choices,step}=require("./rule.cjs");
const {rng}=require("../rewire/scale.cjs");
const {seeds}=require("../self/graph.cjs");

function test(n,seed,j,mode,edges,limit=2048){
 const random=rng(seed+20000000+j*1000000),{g}=start(n,seed,edges);
 let I=index(g),alloc=n,prior=0,closures=0;
 for(let t=0;t<=64;t++){
  const {out}=choices(g,I,mode,"swap",true);
  if(contact(g,I)){
   const heads=new Map();
   for(const v of I.forks){
    const a=read(g,v);if(a)heads.set(a.b,a);
   }
   if(!certificate({g,heads})||out.some(e=>e.op===mode))return {reason:"other"};
   const result=series(g,I,recover(g),mode,"swap",true,random,null,limit);
   return {n,seed,j,mode,t,prior,closures,...result};
  }
  if(!out.length||t===64)return {reason:"none"};
  const e=out[Math.floor(random()*out.length)];
  prior+=+(e.op==="swap");closures+=+(e.op===mode);
  I=step(g,I,e,()=>alloc++);
 }
}
if(require.main===module){
 const full=[],summary=[];
 for(const n of [18,20,22,24,26,28]){
  const table=["link","bridge"].map(mode=>({n,mode,runs:0,any:0,eligible:0,hits:0,graphs:0,priorSwap:0}));
  for(let i=1;i<=4096;i++){
   const seed=100000000+n*100000+i,{edges}=seeds(n,seed);
   for(const r of table){
    let won=false;
    for(let j=0;j<4;j++){
     const v=test(n,seed,j,r.mode,edges);r.runs++;
     if(v.reason==="none")continue;
     r.any++;
     if(v.reason==="other")continue;
     r.eligible++;full.push(v);
     if(v.reason==="hit"){r.hits++;won=true;r.priorSwap+=+(v.prior>0)}
    }
    r.graphs+=+won;
   }
  }
  console.log(n,table.map(v=>[v.mode,v.hits]));summary.push(...table);
 }
 save("fresh",summary);save("fresh_cases",full);
}
module.exports={test};
