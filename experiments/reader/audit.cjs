"use strict";
// Cross-check against a second, adjacency-matrix implementation on small
// frozen graphs. No route(), triangles() or square() in the reference reader.
const {seed,step,edgesOf}=require("../single/law.cjs");
const {scramble}=require("../single/run.cjs");
const {rng}=require("../rewire/scale.cjs");
const {prepare,collect,save}=require("./run.cjs");
const assert=require("node:assert/strict");
function independent(g){
 const v=[...g.keys()],n=v.length;
 const adj=v.map(i=>v.map(j=>Number(g.get(i).has(j))));
 const near=adj.map(row=>row.flatMap((x,i)=>x?[i]:[]));
 const tri=near.map(neighbors=>neighbors.reduce((s,j)=>s+neighbors.reduce((p,k)=>p+adj[j][k],0),0)/2);
 const two=adj.map((row,i)=>row.map((x,j)=>i===j||x||near[i].some(k=>adj[k][j])));
 const hasSquare=two.map(b=>{
  for(let i=0;i<n;i++)if(b[i])for(let j=i+1;j<n;j++)
   if(b[j]&&near[i].filter(k=>b[k]&&adj[j][k]).length>=2)return 1;
  return 0;
 });
 const ports=near.map((nb,i)=>{
  let pair=nb.filter(j=>tri[j]>0);
  if(tri[i]===1){
   const shared=nb.filter(j=>nb.some(k=>adj[k][j]));
   const flagged=shared.filter(j=>near[j].some(k=>k!==i&&!adj[k][i]&&tri[k]>0));
   pair=flagged.length===1?[flagged[0],nb.find(j=>!shared.includes(j))]:flagged;
  }
  return nb.map(j=>pair.length===2&&pair.includes(j)?pair.find(k=>k!==j):j);
 });
 const lookup=new Map(v.map((u,i)=>[u,i]));
 const {src,dst,T,F,Q,next}=prepare(g);
 for(let i=0;i<src.length;i++){
  const a=lookup.get(src[i]),b=lookup.get(dst[i]),w=ports[b][near[b].indexOf(a)];
  assert.equal(T[i],+(tri[b]>0));assert.equal(Q[i],hasSquare[b]);assert.equal(F[i],+(a!==w));
  assert.equal(src[next[i]],v[b]);assert.equal(dst[next[i]],v[w]);
 }
 return src.length;
}
const out=[],starts=edgesOf(seed(2).g).flatMap(([a,b])=>[[a,b],[b,a]]);
const caches=new Map(),rand=rng(250801);
for(const [a,b] of starts){
 const s=seed(2);
 const cls=[...s.g.get(a)].some(w=>s.g.get(b).has(w))?"S":"M";
 s.arc=[a,b];
 for(let t=0;t<=28;t++){
  if(t<=15||t===28){
   const raw=collect(s.g),changed=scramble(s.g,s.arc,rand).s.g,other=collect(changed);
   assert.deepEqual(raw,other);
   const id=cls+t;
   if(!caches.has(id))caches.set(id,raw);
   assert.deepEqual(raw,caches.get(id));
   const checked=independent(changed);
   out.push({start:a+"-"+b,class:cls,t,checked,patterns:raw.hist.size,square:raw.sq});
  }
  s.arc=step(s.g,s.arc,s.allocate).arc;
 }
}
for(const t of [0,1])assert.deepEqual(caches.get("S"+t),caches.get("M"+t));
save("checks.csv",out);
console.log(out.length,"snapshots,",out.reduce((s,r)=>s+r.checked,0),"directed starts verified");
