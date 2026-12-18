"use strict";
const {join,adjacent,deg,read,match}=require("../edge/law.cjs");
const {index}=require("../sprout/rule.cjs");
const {advance,closures}=require("../loop/rule.cjs");

// Decode local branches only. No cycle traversal, pulse labels or time.
function arms(g,I){
 const map=new Map();
 for(const v of I.forks){
  const neighbors=[],paths=[];
  for(const p of adjacent(g,v)){
   const d=deg(g,p);
   if(d===3)neighbors.push(p);
   if(d===1)paths.push([p]);
   if(d===2){
    const q=adjacent(g,p).find(w=>w!==v);
    if(deg(g,q)===1)paths.push([p,q]);
   }
  }
  const path=paths.length===1?paths[0]:[];
  map.set(v,{v,neighbors,c:neighbors.length,path,l:path.length});
 }
 return map;
}
function redistribute(g,map,kind){
 const events=[];
 if(kind==="stop")return events;
 for(const x of map.values()){
  if(!x.l)continue;
  const [p,q]=x.path;
  if(kind==="bit"){
   if(!x.neighbors.some(v=>map.get(v).c!==x.c))continue;
   if(x.l>x.c)events.push({op:"shrink",p,q});
   if(x.l<x.c)for(const y of adjacent(g,p,0))if(!deg(g,y))events.push({op:"grow",p,q:y});
   continue;
  }
  for(const v of x.neighbors){
   const z=map.get(v);
   if(!z.l||x.l<=z.l||x.c>=z.c)continue;
   const b=z.path[0];
   if(kind==="swap")events.push({op:"swap",u:x.v,v,p,b});
   else if(kind==="tip"){
    if(g.get(b).has(q))continue;
    for(const y of adjacent(g,b,0))
     if(y!==p&&!g.get(p).has(y))events.push({op:"tip",p,q,b,y});
   }else throw Error("unknown rule");
  }
 }
 return events;
}
// Keep 25O's bit choices and 25P's closure types. Only invoke the old
// forward matcher on a degree-two target. The two-pulse path is unreachable.
function choices(g,I,mode,kind,mutual){
 const map=arms(g,I),out=[],seen=new Set();
 for(const z of I.zeros)for(const u of g.get(z).keys()){
  if(seen.has(u))continue;
  seen.add(u);
  for(const v of g.get(u).keys())if(deg(g,v)>0)out.push({op:"add",u,v});
 }
 for(const v of I.forks){
  const a=read(g,v);
  if(a&&deg(g,a.f)===2){
   const m=map.get(a.t);
   if((!mutual||m.neighbors.filter(x=>map.get(x).l===1).length===1)&&match(g,v))
    out.push({op:"move",a});
  }
  if(!map.get(v).c)for(const u of adjacent(g,v)){
   if(deg(g,u)===1&&adjacent(g,u,0).every(w=>deg(g,w)>0))out.push({op:"cut",u,v});
  }
 }
 out.push(...closures(g,mode));
 for(const e of redistribute(g,map,kind)){
  const i=e.op==="grow"?out.findIndex(x=>x.op==="add"&&x.u===e.q&&x.v===e.p):-1;
  if(i>=0)out[i]=e;else out.push(e);
 }
 return {out,map};
}
function remove(g,u,v,x){
 if(g.get(u).get(v)!==x||g.get(v).get(u)!==x)throw Error("bad old edge");
 g.get(u).delete(v);g.get(v).delete(u);
}
function local(e){return ["shrink","grow","tip","swap"].includes(e.op)}
function step(g,I,e,fresh){
 const {op,p,q,u,v,b,y}=e;
 if(op==="grow"||op==="shrink"){
  const on=+(op==="grow");
  if(g.get(p).get(q)!==1-on)throw Error("bad bit");
  g.get(p).set(q,on);g.get(q).set(p,on);
 }else if(op==="swap"){
  remove(g,u,p,1);remove(g,v,b,1);join(g,u,b,1);join(g,v,p,1);
 }else if(op==="tip"){
  remove(g,p,q,1);remove(g,b,y,0);join(g,b,q,1);join(g,p,y,0);
 }else{
  if(e.d||op==="turn")throw Error("no joint reversal");
  advance(g,I,e,fresh);return I;
 }
 return index(g);
}
module.exports={choices,step,local,arms};
