"use strict";
const {adjacent,deg,match,read,apply}=require("../edge/law.cjs");

// The two indexes are caches of predicates of the current graph.
function center(g,v){
 if(deg(g,v))return false;
 for(const u of g.get(v).keys())if(deg(g,u))return false;
 return true;
}
function index(g){
 const zeros=new Set(),forks=new Set();
 for(const v of g.keys()){
  if(center(g,v))zeros.add(v);
  if(deg(g,v)===3)forks.add(v);
 }
 return {zeros,forks};
}
function options(g,I,mode){
 const events=[],heads=new Map(),seen=new Set();
 if(mode!=="old"){
  for(const z of I.zeros)for(const u of g.get(z).keys()){
   if(seen.has(u))continue;
   seen.add(u);
   for(const v of g.get(u).keys()){
    const n=deg(g,v);
    if(n===1||n===2)events.push({op:"add",u,v});
   }
  }
 }
 seen.clear();
 for(const v of I.forks){
  const a=read(g,v);
  if(a){
   heads.set(a.b,a);
   if(!seen.has(v)){
    const e=match(g,v);
    if(e){events.push({op:e.d?"turn":"move",...e});if(e.d)seen.add(e.d.h)}
   }
  }
  if(mode==="full"){
   const nbr=adjacent(g,v);
   if(!nbr.some(w=>I.forks.has(w)))for(const u of nbr){
    if(deg(g,u)===1&&adjacent(g,u,0).every(w=>deg(g,w)>0))events.push({op:"cut",u,v});
   }
  }
 }
 return {events,heads};
}
function step(g,I,e,fresh){
 const {zeros,forks}=I;
 if(e.a){
  if(e.d){apply(g,e,fresh);return}
  const {p,t,f}=e.a,[s]=adjacent(g,p,0);
  apply(g,e,fresh);
  forks.delete(t);forks.add(f);
  // Only s may acquire an all-dark neighborhood. The two new
  // nodes touch the active path, and the shifted cold wire still
  // ends at a vertex of positive degree.
  if(center(g,s))zeros.add(s);
 }else{
  const {u,v}=e,b=+(e.op==="add");
  g.get(u).set(v,b);g.get(v).set(u,b);
  if(deg(g,v)===3)forks.add(v);else forks.delete(v);
  for(const w of [u,...g.get(u).keys()]){
   if(center(g,w))zeros.add(w);else zeros.delete(w);
  }
 }
}
module.exports={center,index,options,step};
