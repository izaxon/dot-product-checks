"use strict";
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const {simulate}=require("../loop/run.cjs");
const {rows}=require("../loop/audit.cjs");
const {index}=require("../sprout/rule.cjs");
const {copy,validate}=require("../edge/run.cjs");
const {apply}=require("../edge/law.cjs");
const {csv}=require("../rewire/engine.cjs");
const {choices,step,local}=require("./rule.cjs");
const cases=rows("hits"),rules=["bit","tip","swap"];
function save(name,data){fs.writeFileSync(path.join(__dirname,name+".csv"),csv(data))}
function replay(row,visit){
 const v=cases[row-1];
 const run=simulate(+v.n,+v.seed,+v.j,v.mode,undefined,state=>{
  if(state.e?.op!=="turn")return;
  const {a,d}=state.e;
  visit({...state,sites:[a.t,a.h,d.h,d.t],row,mode:v.mode,num:state.turn+1});
 });
 assert.equal(run.marks,v.marks);
}
function equal(g,h){
 if(g.size!==h.size)return false;
 for(const [u,nb] of g)for(const [v,x] of nb)if(h.get(u)?.get(v)!==x)return false;
 return true;
}
function pattern(map,sites){return sites.map(v=>map.get(v)?.l||0).join("")}
function tree(s,kind,mutual){
 const target=copy(s.g);apply(target,s.e);
 const results={hit:0,identical:0,early:0,idle:0,other:0,paths:0,good:0};
 const depth=kind==="bit"?4:2;
 function end(key,p,same=false){
  results[key]+=p;results.paths++;
  if(key==="hit"){results.good++;if(same)results.identical+=p}
 }
 function walk(g,i,p){
  const I=index(g),{map,out}=choices(g,I,s.mode,kind,mutual);
  if(!i)assert.equal(pattern(map,s.sites),"2112");
  if(pattern(map,s.sites)==="1221"){
   // Only the four arms can change under these operations.
   assert.equal(i,depth);assert.equal(map.size,4);validate(g);
   return end("hit",p,equal(g,target));
  }
  if(!out.length)return end("idle",p);
  if(i>=depth)return end("other",p);
  for(const e of out){
   const w=p/out.length;
   if(!local(e)){end(e.op==="move"?"early":"other",w);continue}
   const h=copy(g);step(h,index(h),e);walk(h,i+1,w);
  }
 }
 walk(s.g,0,1);
 const {hit,early,idle,other}=results;assert(Math.abs(hit+early+idle+other-1)<1e-10);
 return {row:s.row,contact:s.num,mode:s.mode,kind,mutual:+mutual,...results,
  possible:+(results.good>0),sure:+(results.good===results.paths)};
}
if(require.main===module){
 const data=[];
 cases.forEach((v,i)=>replay(i+1,s=>{
  data.push(tree(s,"stop",false));
  for(const kind of rules)for(const mutual of [false,true])data.push(tree(s,kind,mutual));
 }));
 assert.equal(data.length,189*7);
 save("contacts",data);
 for(const key of new Set(data.map(r=>r.kind+r.mutual))){
  const sub=data.filter(r=>r.kind+r.mutual===key);
  console.log(key,...["possible","sure","hit","identical","early","idle","other"].map(k=>k+"="+sub.reduce((a,r)=>a+r[k],0).toFixed(3)));
 }
}
module.exports={cases,rules,save,replay,equal,pattern,tree};
