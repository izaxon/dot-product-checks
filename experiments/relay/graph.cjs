"use strict";
// Update rule on an unlabelled cubic graph. No cycle finder, pulse
// coordinate, saved branch assignment, direction, or scheduler input.
const {adjacent,deg}=require("../edge/law.cjs");

function deep(g,u,v){
 return adjacent(g,v).some(w=>w!==u&&adjacent(g,w).some(z=>z!==v&&z!==u));
}
function read(g,u){
 const pair=adjacent(g,u).filter(v=>deep(g,u,v));
 if(pair.length!==2)return null;
 const p=[...g.get(u).keys()].find(v=>!pair.includes(v));
 const level=g.get(u).get(p)?deg(g,p):0;
 if(level>2)return null;
 return {pair,p,level};
}
function options(g,rule){
 const map=new Map();
 function get(u){
  if(!map.has(u))map.set(u,read(g,u));
  return map.get(u);
 }
 function side(prev,u){
  let s="";
  for(let i=0;i<rule.r;i++){
   const x=get(u);
   if(!x||!x.pair.includes(prev))return null;
   s+=x.level;
   [prev,u]=[u,x.pair.find(v=>v!==prev)];
  }
  return s;
 }
 const out=[];
 for(const u of g.keys()){
  const x=get(u);
  if(!x)continue;
  const {pair:[a,b],p,level}=x,l=side(u,a),r=side(u,b);
  if(l===null||r===null)continue;
  const w=[...l].reverse().join("")+level+r,rev=[...w].reverse().join("");
  const bit=rule.table[w<rev?w:rev];
  if(bit===0&&(level===1||level===0&&!deg(g,p)))out.push([u,p]);
  if(bit===1&&level===1)for(const q of adjacent(g,p,0)){
   if(!deg(g,q))out.push([p,q]);
  }
  if(bit===1&&level===2){
   const q=adjacent(g,p).find(v=>v!==u);
   if(deg(g,q)===1)out.push([p,q]);
  }
 }
 return out;
}
function flip(g,[u,v]){
 const b=1-g.get(u).get(v);
 g.get(u).set(v,b);g.get(v).set(u,b);
}
module.exports={options,flip};
