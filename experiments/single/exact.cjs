"use strict";
// Post-test on the same initial graph. Accumulate all unordered distances.
const {seed,step}=require("./law.cjs");
const {validate,save}=require("./run.cjs");
const assert=require("node:assert/strict");
const {isMainThread,Worker,parentPort,workerData}=require("node:worker_threads");
function distances(from){
 const {g,allocate}=seed(2);
 let pulse=[from,1];
 for(let i=0;i<16380;i++)pulse=step(g,pulse,allocate).arc;
 validate(g,pulse);
 const v=Array.from(g.keys()),n=v.length,index=new Map(v.map((u,i)=>[u,i]));
 const a=Int32Array.from(v.flatMap(i=>[...g.get(i)].map(j=>index.get(j))));
 const q=new Int32Array(n),d=new Int32Array(n),bins=new Float64Array(n);
 for(let i=0;i<n;i++){
  q[0]=i;d.fill(-1);d[i]=0;let tail=1;
  for(let k=0;k<tail;k++){
   const j=q[k],next=1+d[j];
   for(let p=3*j;p<3*j+3;p++){
    const u=a[p];if(d[u]!==-1)continue;
    q[tail++]=u;d[u]=next;
    if(u>i)bins[next]++;
   }
  }
  assert.equal(tail,n);
 }
 let diameter=n-1;
 while(!bins[diameter])diameter--;
 const pairs=bins.reduce((s,x)=>s+x,0),sum=bins.reduce((s,x,i)=>s+x*i,0);
 assert.equal(pairs,n*(n-1)/2);assert(Number.isSafeInteger(sum));
 return {stats:{from,to:1,n,pairs,sum,mean:sum/pairs,diameter},bins:bins.slice(0,diameter+1)};
}
if(isMainThread){
 Promise.all([0,5].map(from=>new Promise((resolve,reject)=>{
  const w=new Worker(__filename,{workerData:from});w.on("message",resolve);w.on("error",reject);
 }))).then(results=>{
  console.log(results.map(x=>x.stats));
  save("exact.csv",results.map(x=>x.stats));
  const n=Math.max(...results.map(x=>x.bins.length));
  save("distances.csv",Array.from({length:n-1},(_,i)=>({d:i+1,triangle:results[0].bins[i+1]||0,bridge:results[1].bins[i+1]||0})));
 }).catch(e=>{console.error(e);process.exitCode=1});
}else parentPort.postMessage(distances(workerData));
