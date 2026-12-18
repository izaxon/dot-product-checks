"use strict";
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
const {seeds,verify}=require("./graph.cjs");
const {trial}=require("./run.cjs");
const {csv}=require("../rewire/engine.cjs");
function same(file,rows){
 const original=fs.readFileSync(path.join(__dirname,file+".csv"),"utf8").replaceAll("\r","");
 assert.equal(csv(rows),original);
}
const rows=[],cycles=[],tests=[];
for(const [i,n] of [48,96,192].entries())for(let j=1;j<=64;j++){
 const seed=2518000+1000*i+j,source=seeds(n,seed);
 const g=new Map();
 for(const [u,v] of source.edges){
  for(const [a,b] of [[u,v],[v,u]]){
   if(!g.has(a))g.set(a,new Set());
   assert(a!==b&&!g.get(a).has(b));g.get(a).add(b);
  }
 }
 assert.equal(g.size,n);
 const queue=new Set([0]);for(const u of queue){
  assert.equal(g.get(u).size,3);
  for(const v of g.get(u)){
   queue.add(v);for(const w of g.get(v))assert(!g.get(u).has(w));
  }
 }
 assert.equal(queue.size,n);
 for(const memory of [false,true]){
  const t=trial(n,seed,memory,true,source);
  const phys=verify(t.net,n);
  let count=0;
  for(const [u,ns] of phys)for(const v of ns)for(const w of phys.get(v))if(ns.has(w))count++;
  assert.equal(count/6,memory?t.row.blocks+t.row.left:t.row.left);
  for(const cycle of t.cycles)if(cycle.kind==="opposite"){
   const {k,m}=cycle;
   for(const run of t.tests.filter(q=>q.index===cycle.index)){
    let end=2*k,left=m+k-2;
    assert.equal(run.result,"pass");
    const seq=run.ends.split("/").map(Number);
    assert.equal(seq.length,6);
    for(const observed of seq){assert.equal(end,observed);end+=2*left;left*=2}
   }
  }
  rows.push(t.row);cycles.push(...t.cycles);tests.push(...t.tests);
 }
}
same("networks",rows);same("cycles",cycles);same("pairs",tests);
console.log("Initial and final graphs checked. Relabelled runs reproduce every row. Opposing pairs obey recurrence.");
