"use strict";
const {join,adjacent,deg}=require("../edge/law.cjs");
const {step,options}=require("../sprout/rule.cjs");

// Candidate enumeration only. Each predicate uses a bounded neighborhood.
// The same pair can have two distinct witnesses and two different rewrites.
function closures(g,mode){
 const out=[];
 if(mode==="old")return out;
 if(mode==="link"){
  const seen=new Set();
  for(const u of g.keys())if(deg(g,u)===1){
   seen.add(u);
   for(const v of adjacent(g,u,0))if(!seen.has(v)&&deg(g,v)===1)out.push({op:"link",u,v});
  }
 }else if(mode==="bridge"){
  for(const w of g.keys())if(!deg(g,w)){
   const ends=[];
   for(const v of g.get(w).keys())if(deg(g,v)===1){
    for(const u of ends)if(!g.get(u).has(v))out.push({op:"bridge",u,v,w});
    ends.push(v);
   }
  }
 }else throw Error("unknown mode");
 return out;
}
function choices(g,I,mode){
 const {events,heads}=options(g,I,"full"),extra=closures(g,mode);
 events.push(...extra);
 return {events,heads,extra};
}
function insert(g,u,w,z){
 const x=adjacent(g,u,0).find(v=>v!==w);
 if(x===undefined||g.get(x).get(u)!==0)throw Error("missing dark link");
 g.get(x).delete(u);g.get(u).delete(x);
 g.set(z,new Map());
 join(g,u,z,1);join(g,x,z,0);
}
function advance(g,I,e,fresh){
 const {op,u,v,w}=e;
 if(op==="link"){
  g.get(u).set(v,1);g.get(v).set(u,1);
 }else if(op==="bridge"){
  const a=fresh(),b=fresh();
  insert(g,u,w,a);insert(g,v,w,b);join(g,a,b,1);
 }else step(g,I,e,fresh);
 // Neither closure changes zero or fork membership: both ends go 1 -> 2,
 // and a split cold wire still has a positive node on its near end.
}
module.exports={choices,advance,closures};
