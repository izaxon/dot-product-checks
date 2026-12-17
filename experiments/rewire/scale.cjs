"use strict";
const {Net,check,csv}=require("./engine.cjs");
const {ring,graph}=require("../branches/graph.cjs");
const path=require("node:path"),fs=require("node:fs");
function rng(seed){
 let x=seed>>>0;
 return function(){
  x=(x+0x6D2B79F5)>>>0;
  let t=Math.imul(x^(x>>>15),1|x);
  t^=t+Math.imul(t^(t>>>7),t|61);
  return ((t^(t>>>14))>>>0)/4294967296;
 };
}
function build(family,n,seed){
 if(family==="ladder")return ring(n/2,true);
 const edges=[];
 if(family==="brick"){
  const w=n<=64?8:n<=256?16:32,h=n/w;
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){
   const i=w*y+x;
   edges.push([i,w*y+(x+1)%w]);
   if((x+y)%2===0)edges.push([i,w*((y+1)%h)+x]);
  }
 }else{
  check(family==="matching");
  const random=rng(seed^0x9E3779B9);
  for(let i=0;i<n;i++)edges.push([i,(i+1)%n]);
  for(;;){
   const order=Array.from({length:n},(_,i)=>i);
   for(let j=n-1;j>0;j--){
    const i=Math.floor(random()*(j+1));[order[j],order[i]]=[order[i],order[j]];
   }
   let i=0;
   for(;i<n;i+=2){
    const d=Math.abs(order[i]-order[i+1]);
    if(d===1||d===n-1)break;
   }
   if(i===n){
    for(i=0;i<n;i+=2)edges.push([order[i],order[i+1]]);
    break;
   }
  }
 }
 return graph(n,edges);
}
function launch(g,seed){
 const random=rng(seed),p=[];
 g.forEach((adj,u)=>adj.forEach(v=>{if(random()<.25)p.push([u,v])}));
 return p;
}
function metric(net,initial){
 const {n,a,d}=net,dist=new Int32Array(n),q=new Int32Array(n);
 let diameter=0,sum=0,b4=0,b8=0,bipartite=true,kept=0,squares=0,passed=0;
 const next=new Int32Array(3*n).fill(-1);
 for(let v=0;v<n;v++){
  dist.fill(-1);dist[v]=0;q[0]=v;
  let tail=1;
  for(let k=0;k<tail;k++){
   const u=q[k],du=dist[u];
   sum+=du;diameter=Math.max(diameter,du);
   b4+=du<=4;b8+=du<=8;
   for(let i=0;i<d[u];i++){
    const w=a[3*u+i];
    if(dist[w]<0){dist[w]=du+1;q[tail++]=w}
    else if(du===dist[w])bipartite=false;
   }
  }
  check(tail===n,"disconnected");
  const labels=initial[v].map((_,i)=>net.squares(v,a[3*v+i]));
  for(let j=0;j<d[v];j++){
   kept+=initial[v].includes(a[3*v+j]);squares+=labels[j];
   const same=[];
   for(let l=0;l<d[v];l++)if(l!==j&&labels[l]===labels[j])same.push(l);
   if(same.length===1)next[net.inv[3*v+j]]=3*v+same[0];
  }
 }
 for(let e=0;e<next.length;e++)if(a[e]>=0){
  let i=e;for(let t=0;t<16&&i>=0;t++)i=next[i];
  passed+=i>=0;
 }
 const edges=d.reduce((v,w)=>v+w,0);
 return {mean:sum/(n*(n-1)),diameter,b4:b4/n,b8:b8/n,retained:kept/edges,
         squares:squares/8,pass16:passed/edges,bipartite:+bipartite};
}
function trial(family,n,seed){
 const g=build(family,n,seed),p=launch(g,seed);
 const live=new Net(g,p),fixed=new Net(g,p),before=live.fingerprint();
 const out=[];
 let switches=0,peak=0;
 const control=metric(fixed,g);
 for(let t=0;t<=n*2;t++){
  if(t){
   const m=live.step();fixed.step(true);switches+=m;peak=Math.max(m,peak);
  }
  if([0,n/2,n,2*n].includes(t)){
   check(live.count()===p.length&&fixed.count()===p.length);
   for(const arm of ["live","fixed"])out.push({family,n,seed,arm,t,pulses:p.length,
    changes:arm==="live"?switches:0,peak:arm==="live"?peak:0,
    ...(arm==="live"?metric(live,g):control)});
  }
 }
 for(let t=0;t<2*n;t++){switches-=live.back();fixed.back(true)}
 check(!switches&&live.fingerprint()===before&&fixed.fingerprint()===before,"inverse");
 return out;
}
const tasks=["ladder","brick","matching"].flatMap(f=>[64,128,256,512].map(n=>[f,n]));
if(require.main===module){
 const main=async()=>{
  const results=await Promise.all(tasks.map(([f,n])=>new Promise((resolve,reject)=>{
   const w=new (require("node:worker_threads").Worker)(__filename,{workerData:[f,n]});
   w.on("message",r=>{console.log(f,n,r.length);resolve(r)});w.on("error",reject);
  })));
  fs.writeFileSync(path.join(__dirname,"scale.csv"),csv(results.flat()));
 };
 const {isMainThread,workerData,parentPort}=require("node:worker_threads");
 if(isMainThread)main().catch(e=>{console.error(e);process.exitCode=1});
 else parentPort.postMessage(Array.from({length:16},(_,i)=>trial(...workerData,250400+i)).flat());
}
module.exports={metric,trial,build,launch,rng};
