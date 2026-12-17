"use strict";
const {Net,check,csv}=require("../rewire/engine.cjs");
const {setup}=require("./run.cjs");
const {validate,decode}=require("./audit.cjs");
const fs=require("node:fs"),path=require("node:path");
const {Worker,workerData,parentPort,isMainThread}=require("node:worker_threads");
function test(n,seed){
 const {g,paths,starts}=setup(n,seed),centers=validate(g,paths,starts);
 const p=starts.B,net=new Net(g,p),init=net.fingerprint(),rows=[];
 for(let t=1;t<=2*n;t++){
  net.step();
  if(t<=2*n-16)continue;
  const guess=decode(g,net.graph(),centers);
  const correct=p.filter(([v,u])=>guess.get(u)===v).length;
  rows.push({n,seed,t,correct,wrong:guess.size-correct,unknown:p.length-guess.size});
 }
 for(let i=0;i<2*n;i++)net.back();
 check(init===net.fingerprint());
 return rows;
}
if(!isMainThread){
 const rows=[];
 for(const n of [512,1024])for(let i=workerData;i<48;i+=6)rows.push(...test(n,250600+i));
 parentPort.postMessage(rows);
}else{
 const jobs=Array.from({length:6},(_,workerData)=>new Promise((resolve,reject)=>{
  const w=new Worker(__filename,{workerData});w.on("message",resolve);w.on("error",reject);
 }));
 Promise.all(jobs).then(r=>{
  const rows=r.flat().sort((x,y)=>x.n-y.n||x.seed-y.seed||x.t-y.t);
  fs.writeFileSync(path.join(__dirname,"memory.csv"),csv(rows));
  console.log(rows.length,"rows, all inverse checks passed");
 }).catch(e=>{console.error(e);process.exitCode=1});
}
