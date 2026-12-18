"use strict";
// No counter is passed to the rule. "want" denotes a proposed local
// activation. Indexing the two arcs is just how the driver addresses it.
const {route,expand,triangles,step}=require("../single/law.cjs");
const {advance,checkArcs}=require("../twin/law.cjs");

function close(g,a,b){
 if(a===b||g.get(a).has(b))return true;
 for(const x of g.get(a)){
  if(g.get(x).has(b))return true;
  for(const y of g.get(x))if(g.get(y).has(b))return true;
 }
 return false;
}
function lift([u,v],z,kids){
 return [u===z?kids.get(v):u,v===z?kids.get(u):v];
}
// Copy adjacency lists through radius three. The extra list at each
// neighbor of z allows us to split even a vertex on the boundary.
function changes(g,[u,v],z){
 const old=route(g,u,v),h=new Map(),add=i=>h.set(i,new Set(g.get(i)));
 add(v);
 for(const a of g.get(v)){
  add(a);
  for(const b of g.get(a)){add(b);for(const c of g.get(b))add(c)}
 }
 for(const i of g.get(z))add(i);
 const kids=expand(h,z,()=>Symbol());
 const [p]=lift([u,v],z,kids);
 return route(h,p,v)!==(old===z?kids.get(v):old);
}
function conflict({g,arcs:[a,b]}){
 const v=a[1],w=b[1];
 return v===w||close(g,v,w)&&(changes(g,a,w)||changes(g,b,v));
}
function blocked({g,arcs},i){
 const [u,v]=arcs[i],[p,q]=arcs[1-i];
 return p===v&&q===route(g,u,v);
}
function choose(x,mode,want){
 if(mode==="sync"||x.arcs[0][1]===x.arcs[1][1]||
   mode!=="free"&&conflict(x))return [0,1];
 if(!blocked(x,want))return [want];
 if(!blocked(x,1-want))return [1-want];
 return [];
}
function enters(g,[u,v]){
 const t=triangles(g,v);
 return t.length===1&&!t[0].includes(u)&&t[0].includes(route(g,u,v));
}
function update(x,ids,observe){
 const turns=[null,null];
 let count;
 if(ids.length===2){
  const r=advance(x);count=r.children.size;
  turns[0]=r.turn[0];turns[1]=r.turn[1];
 }else{
  const i=ids[0],z=x.arcs[i][1],r=step(x.g,x.arcs[i],x.fresh);
  x.arcs[i]=r.arc;x.arcs[1-i]=lift(x.arcs[1-i],z,r.children);
  checkArcs(x);turns[i]=+r.turn;count=1;
 }
 observe(turns,count);
}
function fire(x,mode,want,observe=()=>{}){
 const ids=choose(x,mode,want);
 if(!ids.length)return 0;
 const pass=mode==="pass"&&ids.every(i=>enters(x.g,x.arcs[i]));
 update(x,ids,observe);
 if(pass){
  if(ids.length===1&&(conflict(x)||blocked(x,ids[0])))return 1;
  update(x,ids,observe);
  return 2;
 }
 return 1;
}
module.exports={fire,conflict,changes,choose,close,enters};
