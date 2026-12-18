"use strict";
const {prepared,execute,noise,copy,save,enabled}=require("./run.cjs");
const {identify,verify}=require("./scan.cjs");
const {seeds}=require("../self/graph.cjs");
const {join,adjacent}=require("./law.cjs");
const {rng}=require("../rewire/scale.cjs");
const {csv}=require("../rewire/engine.cjs");
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
function read(name){return fs.readFileSync(path.join(__dirname,name+".csv"),"utf8").replaceAll("\r","")}
function rows(name){
 const [cols,...lines]=read(name).trim().split("\n");
 return lines.map(line=>Object.fromEntries(line.split(",").map((v,i)=>[cols.split(",")[i],v])));
}
function group(g,v){
 const found=new Set([v]);for(const x of found)for(const y of adjacent(g,x))found.add(y);
 return [...found];
}
function reverseCheck(){
 const name=i=>1000000-3*i,pre=[],raw=[];
 for(const m of [6,8,12,16,24,32])for(let k=1;k<m-4;k++)for(let j=0;j<2;j++){
  const seed=2600000+m*1000+k*10+j,g=prepared(m,k,seed);
  for(const mode of ["A","B","alternate","random"]){
   const h=copy(g,true);
   const v=execute(h,mode,seed+100000,[name(1),name(k+2)],true);
   assert(v.hit&&v.orig>0);pre.push({m,k,seed,mode,...v});
  }
 }
 assert(csv(pre)===read("prepared"));
 for(const [i,n] of [48,96,192].entries())for(let j=1;j<=64;j++){
  const seed=2518000+i*1000+j,{edges}=seeds(n,seed);
  for(const p of [0,.25,.5,.75,1]){
   const tag=seed+1000000+40000*p,g=noise(n,edges,p,tag);
   const v=execute(copy(g,true),"random",tag+50000,null,true);
   raw.push({n,seed,p,...v});
   if(!v.idle){
    const first=enabled(g,g.keys())[0].a;
    const pattern=identify(g,group(g,first.h));
    assert.equal(pattern.kind,"solo");assert.equal(pattern.m,4);
    console.log("solitary",seed,verify(g,pattern,10));
   }
  }
 }
 assert(csv(raw)===read("noise"));
 console.log("All 1504 relabelled runs identical");
}
function full(){
 const checks=[],data=rows("search").filter(r=>r.kind==="opposite");
 for(const r of data){
  const graph=+r.graph,trial=+r.trial;
  const {edges}=seeds(48,4000000+graph),rand=rng(5000000+graph);
  const g=new Map(Array.from({length:48},(_,i)=>[i,new Map()]));
  for(let i=1;i<trial;i++)for(let j=0;j<72;j++)rand();
  for(const [a,b] of edges)join(g,a,b,+(rand()<.5));
  const pattern=identify(g,group(g,+r.head));
  assert.equal(pattern.kind,"opposite");
  const short=new Set(pattern.heads.map(h=>h.b));
  for(let repeat=0;repeat<4;repeat++){
   let moves=0;const marks=[],global=[];
   const result=execute(copy(g),"random",6000000+graph*10000+trial*4+repeat,null,false,
     (_,e,t,S)=>{if(short.has(e.a.b)){
      if(e.d){assert(short.has(e.d.b));marks.push(moves);global.push(S)}
      else moves++;
     }});
   checks.push({graph,trial,repeat,steps:result.steps,hit:result.hit,
    matches:+(marks.slice(0,7).join("/")===r.marks),turns:marks.length,peak:result.peak,local:marks.slice(0,7).join('/'),global:global.slice(0,7).join('/')});
  }
 }
 save("whole",checks);
 console.log("Whole graphs",checks.length,checks.filter(r=>r.matches).length,checks.filter(r=>r.hit).length);
}
if(require.main===module){reverseCheck();full()}
