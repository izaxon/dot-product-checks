"use strict";
// Independent forward rule. Use a fresh edge list and neighborhood
// intersections. Compare both ordered traces and the unordered state.
const assert=require("node:assert/strict");
const {edgesOf,seed,graph}=require("../single/law.cjs");
const {state,advance}=require("./law.cjs");
const {validate,rewind,directed,prism}=require("./run.cjs");
const {rng}=require("../rewire/scale.cjs");
const {shuffle}=require("../single/run.cjs");
const random=rng(250913);
function reference(g,arcs){
 const adjacent=v=>[...g.get(v)];
 const shared=v=>adjacent(v).filter(i=>adjacent(i).some(j=>g.get(v).has(j)));
 function choose([u,v]){
  const pair=shared(v);
  let group;
  if(pair.length!==2)group=adjacent(v).filter(i=>shared(i).length);
  else{
   const flags=pair.filter(i=>adjacent(i).some(j=>j!==v&&!g.get(v).has(j)&&shared(j).length));
   group=flags.length===1?[flags[0],adjacent(v).find(i=>!pair.includes(i))]:flags;
  }
  return group.length===2&&group.includes(u)?group.find(i=>i!==u):u;
 }
 let id=Math.max(...g.keys())+1;
 const children=new Map(),edges=[];
 for(const [,v] of arcs.slice().reverse())if(!children.has(v)){
  const group=new Map(adjacent(v).reverse().map(w=>[w,id++]));
  for(const a of group.values())for(const b of group.values())if(a<b)edges.push([a,b]);
  children.set(v,group);
 }
 const lift=(u,v)=>[children.get(u)?.get(v)??u,children.get(v)?.get(u)??v];
 for(const [u,v] of edgesOf(g))edges.push(lift(u,v));
 return {children,g:graph(edges),arcs:arcs.map(a=>lift(a[1],choose(a)))};
}
function verify(edges,arcs,ticks){
 const s=state(edges,arcs),origin=new Map([...s.g.keys()].map(v=>[v,v]));
 const shuffleNames=shuffle([...s.g.keys()],random);
 const f=new Map([...s.g.keys()].map((v,i)=>[v,shuffleNames[i]]));
 function mapArc([u,v]){return [f.get(u),f.get(v)]}
 const alt=state(shuffle(edges.map(mapArc),random),arcs.map(mapArc).reverse());
 for(let t=0;t<ticks;t++){
  const ref=reference(s.g,s.arcs),r=advance(s),other=advance(alt);
  const x=new Map([...s.g.keys()].map(v=>[v,v]));
  for(const [v,group] of r.children)for(const [w,i] of group){
   x.set(i,ref.children.get(v).get(w));
   f.set(i,other.children.get(f.get(v)).get(f.get(w)));
   origin.set(i,origin.get(v));
  }
  for(const v of r.children.keys()){f.delete(v);origin.delete(v)}
  validate(s);assert.equal(s.arcs.length,arcs.length);
  assert.deepEqual(s.arcs.map(a=>a.map(v=>x.get(v))),ref.arcs);
  assert.deepEqual(s.arcs.map(mapArc).reverse(),alt.arcs);
  for(const [v,nb] of s.g){
   assert.deepEqual(new Set([...nb].map(i=>x.get(i))),ref.g.get(x.get(v)));
   assert.deepEqual(new Set([...nb].map(i=>f.get(i))),alt.g.get(f.get(v)));
  }
 }
 rewind(s,origin,edges,arcs,ticks,random);
}
const k=edgesOf(seed(null).g),arcs=directed(k);
for(let m=0;m<4096;m++)verify(k,arcs.filter((a,i)=>m>>i&1),1);
const p=prism(0,0),all=directed(p.edges);
for(let i=0;i<all.length;i++)for(let j=0;j<i;j++)verify(p.edges,[all[i],all[j]],8);
console.log("4096 K4 masks, 153 prism pairs x 8 steps, independent update, relabelling and inverse OK");
