"use strict";
const assert=require("node:assert/strict");
const {cases,replay,pattern}=require("../gradient/contact.cjs");
const {index}=require("../sprout/rule.cjs");
const {select,step}=require("./rule.cjs");
const {saveHere}=require("./run.cjs");
const {possible}=require("./fresh.cjs");
const policies=["Q","F","V","R","FV","FR","VR","FVR1","FVR"];
function enumerate(s,policy){
 const {g,sites,mode}=s,memo=new Map(),outputs=new Set();
 const ready=possible(g,select(g,index(g),mode,policy).map,sites);
 const unit=(name)=>({prob:+(name==="hit"),paths:1,good:+(name==="hit"),early:+(name==="early"),idle:+(name==="idle"),other:+(name==="other")});
 function walk(changes){
  const k=[...changes].sort().join("/");
  if(memo.has(k))return memo.get(k);
  const I=index(g),{map,out}=select(g,I,mode,policy);
  if(pattern(map,sites)==="1221"){
   assert.equal(changes.length,4);outputs.add(k);
   return unit("hit");
  }
  if(!out.length)return unit("idle");
  assert(changes.length<4);
  const a={prob:0,paths:0,good:0,early:0,idle:0,other:0};
  for(const e of out){
   let b;
   if(e.op==="shrink"||e.op==="grow"){
    const old=g.get(e.p).get(e.q),edge=e.p+"."+e.q;
    assert(!changes.includes(edge));step(g,I,e);
    b=walk([...changes,edge]);
    g.get(e.p).set(e.q,old);g.get(e.q).set(e.p,old);
   }else b=unit(e.op==="move"?"early":"other");
   for(const name in a)a[name]+=b[name]/(["paths","good"].includes(name)?1:out.length);
  }
  assert(Math.abs(a.prob+a.early+a.idle+a.other-1)<1e-10);
  memo.set(k,a);return a;
 }
 const r=walk([]);
 return {row:s.row,contact:s.num,mode,policy,ready:+ready,...r,possible:+!!r.good,sure:+(r.good===r.paths),outputs:outputs.size};
}
if(require.main===module){
 const data=[];
 cases.forEach((v,i)=>replay(i+1,s=>{
  for(const policy of policies)data.push(enumerate(s,policy));
 }));
 assert.equal(data.length,189*policies.length);
 saveHere("contacts",data);
 for(const p of policies){
  const sub=data.filter(x=>x.policy===p);
  console.log(p,sub.filter(x=>x.sure).length,sub.reduce((a,x)=>a+x.prob,0)/sub.length,
    sub.filter(x=>x.outputs>1).length);
 }
}
module.exports={enumerate,policies};
