"use strict";
const {setup}=require("../phase/run.cjs");
const {state}=require("../twin/law.cjs");
const {directed,validate}=require("../twin/run.cjs");
const {edgesOf,route,expand}=require("../single/law.cjs");
const {fire,conflict}=require("./law.cjs");
const {local,mark}=require("./local.cjs");
const {rng}=require("../rewire/scale.cjs");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
function slow(g,[u,v],z){
 const h=state(edgesOf(g),[]),w=route(g,u,v),kids=expand(h.g,z,h.fresh);
 const lifted=i=>i===z?kids.get(v):i;
 return route(h.g,lifted(u),v)!==lifted(w);
}
let n=0;
const table=fs.readFileSync(path.join(__dirname,"../single/catalog.csv"),"utf8").trim().split(/\r?\n/).slice(1);
const rand=rng(2514001);
for(const line of table){
 const edges=line.split(",")[3].split("/").map(s=>s.split("-").map(Number)),all=directed(edges);
 for(let i=0;i<all.length;i++)for(let j=0;j<i;j++){
  const s=state(edges,[all[i],all[j]]);
  for(let k=0;k<8;k++){
   const [a,b]=s.arcs;
   assert.equal(conflict(s),a[1]===b[1]||slow(s.g,a,b[1])||slow(s.g,b,a[1]));
   n++;
   if(!fire(s,"pair",+(rand()<.5)))break;
  }
  validate(s);
 }
}
console.log(n,"checks against full graph");
function replay(word,how){
 const x=setup(0),trace=[],f=how==="local"?local:(s,i,h)=>fire(s,"pair",i,h);
 for(const ch of word){
  assert(f(x,+(ch==="B"),t=>{
   trace.push([t[0],t[1],(x.g.size-6)/2,+mark(x)]);
  }));
 }
 return {x,trace};
}
const prefix="AAAA";
const p=replay(prefix+"AB","local"),q=replay(prefix+"BA","local");
// The two middle updates have different targets. Match the first
// triple of fresh corners in one run to the second triple in the other.
assert.deepEqual(p.trace.slice(-2).map(t=>t.slice(0,2)),[[0,null],[null,0]]);
assert.deepEqual(q.trace.slice(-2).map(t=>t.slice(0,2)),[[null,0],[0,null]]);
const start=Math.max(...setup(4).g.keys())+1;
function swap(v){return v<start?v:v<start+3?v+3:v-3}
assert.deepEqual(q.x.arcs,p.x.arcs.map(a=>a.map(swap)));
for(const [v,nb] of p.x.g)assert.deepEqual(q.x.g.get(swap(v)),new Set([...nb].map(swap)));
const z=prefix+"ABAAAA";
const bad=replay(z,"pair").trace,good=replay(z,"local").trace;
assert.deepEqual(good.slice(4),[[0,null,9,0],[null,0,10,0],[0,null,11,0],[null,0,12,0],[0,0,14,0],[1,1,16,1]]);
assert.deepEqual(bad.at(-1),[1,0,15,0]);
const x=setup(0),y=setup(0);
fire(x,"free",0);fire(y,"free",1);
const [i,j]=x.arcs[1],[u,v]=y.arcs[0];
assert.equal(route(x.g,i,j),i);assert.equal(route(y.g,u,v),u);
console.log("commuting updates, order sensitivity and local priority OK");
