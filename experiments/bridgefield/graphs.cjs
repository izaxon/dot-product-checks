"use strict";
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const {seeds,shuffle}=require("../self/graph.cjs");
const {rng}=require("../rewire/scale.cjs");
const {weight}=require("../conserve/rule.cjs");
const samples=[];
for(let seed=250801;seed<=250808;seed++){
 const edges=seeds(64,seed).edges.slice();
 const g=Array.from({length:64},()=>new Set());
 function add([i,j]){g[i].add(j);g[j].add(i)}
 edges.forEach(add);
 for(const variant of ["cubic","mixed"]){
  if(variant==="mixed"){
   const random=rng(seed+10000),pairs=[];
   for(let i=0;i<64;i++)for(let j=0;j<i;j++)pairs.push([i,j]);
   for(const [i,j] of shuffle(pairs,random)){
    if(g[i].size!==3||g[j].size!==3||g[i].has(j)||[...g[i]].some(v=>g[j].has(v)))continue;
    edges.push([i,j]);add([i,j]);
    if(edges.length===104)break;
   }
   assert.equal(edges.length,104);
  }
  let starts=0,opens=0,minDelta=Infinity,flips=0;
  for(let i=0;i<64;i++)for(const j of g[i]){
   assert(![...g[i]].some(v=>g[j].has(v)));
   starts++;
   // Before first spread, only endpoints i,j have nonzero bits.
   // Test even unreachable values there, giving an upper bound.
   for(const a of [0,1,2,3])for(const b of [0,1,2,3]){
    for(let v=0;v<64;v++)if(v!==i&&v!==j)for(const y of [1,2]){
     let delta=0;
     for(const u of g[v]){
      const x=u===i?a:u===j?b:0;
      delta+=weight("P",y,x)-weight("P",0,x);
     }
     flips++;minDelta=Math.min(minDelta,delta);opens+=+(delta===0);
    }
   }
  }
  samples.push({seed,variant,starts,opens,minDelta,flips,edges:edges.slice()});
 }
}
console.log("graphs",samples.length,"starts",samples.reduce((a,x)=>a+x.starts,0),
 "opening flips",samples.reduce((a,x)=>a+x.opens,0),"min delta",Math.min(...samples.map(x=>x.minDelta)));
fs.writeFileSync(path.join(__dirname,"graphs.json"),JSON.stringify(samples)+"\n");
