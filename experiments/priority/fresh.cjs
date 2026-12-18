"use strict";
const {series,recover,saveHere}=require("./run.cjs");
const {contact}=require("../gradient/run.cjs");
const {pattern}=require("../gradient/contact.cjs");
const {start}=require("../loop/run.cjs");
const {certificate}=require("../sprout/audit.cjs");
const {index}=require("../sprout/rule.cjs");
const {read,deg,adjacent}=require("../edge/law.cjs");
const {select,step}=require("./rule.cjs");
const {rng}=require("../rewire/scale.cjs");
const {seeds}=require("../self/graph.cjs");
// Observer only. No off-cycle darkness assumption.
function pure(g,map,sites){
 if(map.size!==4||pattern(map,sites)!=="2112")return false;
 const arms=new Set(sites.flatMap(u=>map.get(u).path));
 if(arms.size!==6||sites.some(v=>arms.has(v)))return false;
 const active=[...g.keys()].filter(x=>deg(g,x)&&!arms.has(x));
 if(active.length<6)return false;
 const seen=new Set([sites[0]]);
 for(const x of seen){
  const next=adjacent(g,x).filter(u=>!arms.has(u));
  if(next.length!==2)return false;
  for(const u of next)seen.add(u);
 }
 return seen.size===active.length;
}
function dark(g,map,sites){
 const tips=new Set([map.get(sites[0]).path[1],map.get(sites[3]).path[1]]);
 return sites.slice(1,3).map(u=>adjacent(g,map.get(u).path[0],0).filter(v=>!deg(g,v)||tips.has(v)));
}
function possible(g,map,sites){
 const [a,b]=dark(g,map,sites);
 return !!(a.length&&b.length&&new Set([...a,...b]).size>=2);
}
function test(n,seed,j,mode,edges,policy="FVR",limit=2048){
 const random=rng(seed+20000000+j*1000000),{g}=start(n,seed,edges);
 let I=index(g),alloc=n,prior=0,closures=0;
 for(let t=0;t<=64;t++){
  const {out,map,blocked}=select(g,I,mode,policy);
  const sites=contact(g,I);
  if(sites){
   if(!pure(g,map,sites))return {reason:"other"};
   const heads=new Map();
   for(const v of I.forks){
    const a=read(g,v);if(a)heads.set(a.b,a);
   }
   const strong=+(certificate({g,heads})&&![...out,...blocked.map(x=>x.e)].some(e=>e.op===mode));
   const feasible=+possible(g,map,sites),ring=recover(g),m=ring.length;
   const result=series(g,I,ring,mode,policy,random,false,null,limit);
   return {n,seed,j,mode,t,prior,closures,strong,feasible,m,...result};
  }
  if(!out.length||t===64)return {reason:"none",closures};
  const e=out[Math.floor(random()*out.length)];
  prior+=+(e.op==="grow"||e.op==="shrink");closures+=+(e.op===mode);
  I=step(g,I,e,()=>alloc++);
 }
}
function main(){
 const full=[],summary=[];
 for(const n of [18,20,22,24,26,28]){
  const table=["link","bridge"].map(mode=>({n,mode,runs:0,any:0,pure:0,strong:0,feasible:0,hits:0,graphs:0,limit:0}));
  for(let i=1;i<=4096;i++){
   const seed=150000000+n*100000+i,{edges}=seeds(n,seed);
   for(const r of table){
    let won=false;
    for(let j=0;j<4;j++){
     const v=test(n,seed,j,r.mode,edges);r.runs++;
     if(v.reason==="none")continue;
     r.any++;
     if(v.reason==="other")continue;
     r.pure++;r.strong+=v.strong;r.feasible+=v.feasible;full.push(v);
     if(v.reason==="hit"){r.hits++;won=true}
     if(v.reason==="limit")r.limit++;
    }
    r.graphs+=+won;
   }
  }
  console.log(n,table.map(v=>[v.mode,v.any,v.pure,v.feasible,v.hits]));summary.push(...table);
 }
 saveHere("fresh",summary);
 if(full.length)saveHere("fresh_cases",full);
}
if(require.main===module)main();
module.exports={test,pure,possible,dark};
