"use strict";
const {Net,csv}=require("./engine.cjs");
const {build,launch,metric}=require("./scale.cjs");
const fs=require("node:fs"),path=require("node:path");
function window(family,n,seed){
 const g=build(family,n,seed),live=new Net(g,launch(g,seed)),data=[];
 for(let t=1;t<=2*n;t++){
  live.step();
  if(t>2*n-16){
   const {mean,retained}=metric(live,g);
   data.push({family,n,seed,t,mean,retained});
  }
 }
 return data;
}
const {isMainThread,parentPort,workerData,Worker}=require("node:worker_threads");
if(!isMainThread)parentPort.postMessage(Array.from({length:16},(_,i)=>window(...workerData,250400+i)).flat());
else if(require.main===module){
 const jobs=["ladder","brick","matching"].flatMap(f=>[256,512].map(n=>[f,n]));
 Promise.all(jobs.map(args=>new Promise((resolve,reject)=>{
  const w=new Worker(__filename,{workerData:args});w.on("message",resolve);w.on("error",reject);
 }))).then(results=>fs.writeFileSync(path.join(__dirname,"window.csv"),csv(results.flat())));
}
