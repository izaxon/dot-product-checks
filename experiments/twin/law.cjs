"use strict";
// The list of lit arcs represents a set. Array order is used by the
// observer only, never by P or the rule that determines the split sites.
const {route,triangles,graph}=require("../single/law.cjs");
const assert=require("node:assert/strict");
const key=(u,v)=>u+":"+v;
function state(edges,arcs){
 const g=graph(edges);let id=0;
 for(const v of g.keys())id=Math.max(id,v+1);
 return {g,arcs:arcs.map(([u,v])=>[u,v]),fresh:()=>id++};
}
function checkArcs({g,arcs}){
 const seen=new Set();
 for(const [u,v] of arcs){
  assert(g.get(u).has(v)&&!seen.has(key(u,v)));
  seen.add(key(u,v));
 }
}
function connect(g,a,b){
 assert(a!==b&&!g.get(a).has(b));g.get(a).add(b);g.get(b).add(a);
}
// Replace disjoint groups simultaneously. Emit all boundary links,
// including links with changing endpoints on both sides, exactly once.
function replace(g,change,end){
 const edges=[];
 for(const a of change.keys())for(const b of g.get(a)){
  if(change.has(b)&&a>b)continue;
  const u=end(a,b),v=end(b,a);
  if(u!==v)edges.push([u,v]); // internal edges disappear on contraction
 }
 for(const v of change.keys()){
  for(const u of g.get(v))if(!change.has(u))g.get(u).delete(v);
  g.delete(v);
 }
 for(const [u,v] of edges)connect(g,u,v);
}
function advance(s){
 const {g,arcs,fresh}=s;
 checkArcs(s);
 const choices=arcs.map(([u,v])=>route(g,u,v));
 const children=new Map();
 for(const [,v] of arcs)if(!children.has(v)){
  const group=new Map();
  for(const w of g.get(v))group.set(w,fresh());
  children.set(v,group);
 }
 for(const group of children.values()){
  const [a,b,c]=group.values();
  for(const x of [a,b,c])g.set(x,new Set());
  connect(g,a,b);connect(g,b,c);connect(g,c,a);
 }
 const end=(v,w)=>children.has(v)?children.get(v).get(w):v;
 replace(g,children,end);
 s.arcs=arcs.map(([,v],i)=>[end(v,choices[i]),end(choices[i],v)]);
 checkArcs(s);
 return {children,choices,turn:arcs.map(([u],i)=>+(u===choices[i]))};
}
function reverse(s){
 const {g,arcs,fresh}=s;
 checkArcs(s);
 const parent=new Map();
 for(const [u,v] of arcs){
  if(parent.has(u))continue;
  const t=triangles(g,u);
  assert(t.length===1&&!t[0].includes(v));
  const p=fresh();g.set(p,new Set());
  for(const i of [u,...t[0]]){assert(!parent.has(i));parent.set(i,p)}
 }
 const end=v=>parent.get(v)??v;
 const old=arcs.map(([u,v])=>[end(u),end(v)]);
 replace(g,parent,end);
 // P is an involution evaluated only after ALL contractions are done.
 s.arcs=old.map(([v,w])=>[route(g,w,v),v]);
 checkArcs(s);
 return parent;
}
module.exports={state,advance,reverse,checkArcs,key};
