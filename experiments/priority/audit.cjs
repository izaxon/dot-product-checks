"use strict";
const assert=require("node:assert/strict");
const {cases,replay}=require("../gradient/contact.cjs");
const {copy,validate}=require("../edge/run.cjs");
const {index}=require("../sprout/rule.cjs");
const {rng}=require("../rewire/scale.cjs");
const {series,saveHere}=require("./run.cjs");
const {select}=require("./rule.cjs");
const {possible}=require("./fresh.cjs");
// Independently derive the available tips when the two outer tips
// have both been released. No candidate selection uses this routine.
function ball(g,roots,r){
 const distance=new Map(roots.map(x=>[x,0]));
 for(const [u,d] of distance)if(d<r)for(const v of g.get(u).keys())
  if(!distance.has(v))distance.set(v,d+1);
 return new Map([...distance.keys()].map(u=>[u,new Map([...g.get(u)].filter(([v])=>distance.has(v)))]));
}
function signature(e){
 const {op,u,v,w,p,q,a}=e;
 if(op==="move")return [op,a.t,a.h].join("/");
 if(op==="grow"||op==="shrink")return [op,p,q].join("/");
 return [op,...[u,v].sort(),w].join("/");
}
function roots(e){
 if(e.a)return [e.a.t,e.a.h];
 if(e.p!==undefined)return [e.p];
 return e.op==="add"?[e.v]:[e.u,e.v];
}
const data=[];
cases.forEach((v,i)=>replay(i+1,s=>{
 if(s.num!==1)return;
 let prev=null,bits=0,local=0,smaller=0,minFraction=1;
 const check=state=>{
  const {g,sites,map,out,blocked,e,S,steps}=state;
  if(prev){
   assert.equal(g.size,prev.g.size);
   let count=0;
   for(const [u,nb] of prev.g)for(const [w,b] of nb){
    const value=g.get(u).get(w);assert(value!==undefined);
    if(b!==value){assert([prev.e.p,prev.e.q].includes(u)&&[prev.e.p,prev.e.q].includes(w));count++}
   }
   assert.equal(count,2);validate(g);bits++;
  }
  prev=e&&e.op!=="move"?{g:copy(g),e}:null;
  if(sites&&((steps-S)%4===0))assert(possible(g,map,sites));
  // Check every enabled and suppressed proposal at the encounters,
  // plus a sample of transit states. Do not retain distant vertices.
  if(!sites&&S%41!==0)return;
  for(const item of [...out.map(e=>({e,reason:"ok"})),...blocked]){
   const h=ball(g,roots(item.e),8),k=signature(item.e);
   const sub=select(h,index(h),s.mode,"FVR");
   const why=sub.out.some(x=>signature(x)===k)?"ok":sub.blocked.find(x=>signature(x.e)===k)?.reason;
   assert.equal(why,item.reason);
   local++;smaller+=+(h.size<g.size);minFraction=Math.min(minFraction,h.size/g.size);
  }
 };
 function test(rev){
  const g=copy(s.g,rev);
  return series(g,index(g),s.ring.map(v=>rev?1000000-3*v:v),s.mode,"FVR",
    rng(90000000+100*(i+1)),rev,rev?null:check);
 }
 const a=test(false),b=test(true);
 assert.deepEqual(a,b);assert.equal(a.reason,"hit");assert.equal(bits,28);
 data.push({row:i+1,bits,local,smaller,minFraction});
}));
saveHere("audit",data);
console.log("checked",data.length,data.reduce((x,r)=>x+r.local,0),"local tests");
