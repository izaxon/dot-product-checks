"use strict";
const {adjacent,deg}=require("../edge/law.cjs");
const {choices,step}=require("../gradient/rule.cjs");
// Compute predicates from the current snapshot. The maps are disposable
// lookup tables, not state carried by any vertex or edge between actions.
function predicates(g,map){
 const bound=new Set(),pending=new Set(),growers=new Map();
 for(const x of map.values()){
  if(!x.l)continue;
  if(x.neighbors.some(v=>map.get(v).l))bound.add(x.path.at(-1));
  if(x.l!==x.c&&x.neighbors.some(v=>map.get(v).c!==x.c)){
   pending.add(x.v);
   if(x.l<x.c)growers.set(x.path[0],x);
  }
 }
 return {bound,pending,growers};
}
function freeNear(g,at,bound,r){
 let front=at;
 for(let d=0;d<=r;d++){
  const next=[];
  for(const u of front){
   if(deg(g,u)===1&&!bound.has(u))return true;
   if(d<r)next.push(...adjacent(g,u));
  }
  front=next;
 }
 return false;
}
function busy(a,map,pending,r){
 let front=[a.t,a.h];
 for(let d=0;d<=r;d++){
  const next=[];
  for(const u of front){
   if(pending.has(u))return true;
   if(d<r)next.push(...map.get(u).neighbors);
  }
  front=next;
 }
 return false;
}
function reserved(g,e,map,growers){
 const x=growers.get(e.p);
 for(const v of x.neighbors){
  const y=map.get(v),b=y.path[0];
  if(!growers.has(b)||!g.get(b).has(e.q))continue;
  if(!adjacent(g,b,0).some(w=>w!==e.q&&!deg(g,w)))return true;
 }
 return false;
}
function select(g,I,mode,policy){
 const {out:base,map}=choices(g,I,mode,"bit",true);
 const {bound,pending,growers}=predicates(g,map);
 const out=[],blocked=[];
 for(const e of base){
  let reason="";
  if(e.op==="move"){
   if(policy.includes("V")&&busy(e.a,map,pending,policy.includes("1")?1:2))reason="V";
  }else if(e.op==="grow"){
   if(policy.includes("R")&&reserved(g,e,map,growers))reason="R";
  }else if(e.op!=="shrink"&&policy.includes("F")){
   const endpoints=e.op==="add"?[e.v]:[e.u,e.v];
   if(!freeNear(g,endpoints,bound,2))reason="F";
  }
  if(reason)blocked.push({e,reason});else out.push(e);
 }
 return {out,blocked,map};
}
module.exports={select,step,predicates};
