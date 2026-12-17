"use strict";
const {Net,check,csv}=require("../rewire/engine.cjs");
const {rng,metric}=require("../rewire/scale.cjs");
const {Worker,isMainThread,workerData,parentPort}=require("node:worker_threads");
const fs=require("node:fs"),path=require("node:path");
function shuffle(a,r){
 for(let j=a.length-1;j>0;j--){
  const i=Math.floor(r()*(j+1));[a[i],a[j]]=[a[j],a[i]];
 }
 return a;
}
function draw(n,r){
 const stubs=Array.from({length:3*n},(_,i)=>Math.floor(i/3));
 for(let attempts=1;;attempts++){
  const g=Array.from({length:n},()=>[]);
  shuffle(stubs,r);
  let i=0;
  for(;i<stubs.length;i+=2){
   const u=stubs[i],v=stubs[i+1];
   if(u===v||g[u].includes(v))break;
   g[u].push(v);g[v].push(u);
  }
  if(i<stubs.length)continue;
  const seen=new Set([0]);
  for(const u of seen)for(const v of g[u])seen.add(v);
  if(seen.size===n)return {g,attempts};
 }
}
function select(g,r){
 const choices=[];
 const clean=(a,b)=>!g[a].some(i=>g[b].includes(i));
 function visit(w){
  if(w.length===6){
   if(w[0]<w[5]&&clean(w[0],w[1])&&clean(w[4],w[5]))choices.push(w);
   return;
  }
  for(const v of g[w.at(-1)])
   if(!w.includes(v)&&!w.slice(0,-1).some(i=>g[i].includes(v)))visit([...w,v]);
 }
 for(let i=0;i<g.length;i++)visit([i]);
 for(let tries=1;tries<=100;tries++){
  const used=new Set(),blocked=new Set(),paths=[];
  for(const w of shuffle(choices,r)){
   if(w.some(i=>used.has(i)))continue;
   const centers=[w[0],w[1],w[4],w[5]];
   if(centers.some(i=>blocked.has(i)))continue;
   for(const i of w)used.add(i);
   for(const i of centers)for(const j of g[i])blocked.add(j);
   paths.push(r()<.5?w:w.slice().reverse());
   if(paths.length===g.length/32)return {paths,tries};
  }
 }
 throw Error("No path packing in 100 tries");
}
function setup(n,seed){
 const stream=j=>rng((Math.imul(n,0x632be5ab)^seed^Math.imul(j,0x9e3779b9))>>>0);
 const {g,attempts}=draw(n,stream(1)),{paths,tries}=select(g,stream(2));
 const starts={A:shuffle(g.flatMap((a,u)=>a.map(v=>[u,v])),stream(3)).slice(0,n/8),B:[],C:[],D:[]};
 const rand=stream(4),coin=()=>+(rand()<.5);
 const outer=(u,v)=>[g[u].filter(i=>i!==v)[coin()],u];
 function inner(u,v,w,bit){return [bit?w:g[u].find(i=>i!==v&&i!==w),u]}
 for(const [a,b,c,d,e,f] of paths){
  const left=outer(a,b),right=outer(f,e),x=coin(),y=coin();
  for(const [arm,z] of [["B",y],["C",x],["D",1-x]])
   starts[arm].push(left,inner(b,a,c,x),inner(e,f,d,z),right);
 }
 return {g,paths,starts,attempts,tries};
}
function readout(net,paths){
 let equal=0,kept=0,lost=0;
 for(const [,b,c,d,e] of paths){
  const x=net.has(b,c),y=net.has(d,e);
  equal+=x===y;kept+=x&&y;lost+=!x&&!y;
 }
 return {equal,kept,lost};
}
function trial(n,seed){
 const {g,paths,starts,attempts,tries}=setup(n,seed);
 const rows=[],base=metric(new Net(g),g);
 for(const [arm,p] of Object.entries(starts)){
  const net=new Net(g,p),init=net.fingerprint();
  let writes=0;
  for(let t=0;t<=2*n;t++){
   const now=t?net.step():0;
   writes+=now;
   if(t===1&&arm!=="A")check(now===2*paths.length);
   if(t>4&&t!==8&&t!==n&&t<=2*n-16)continue;
   check(net.count()===n/8);
   const m=t?metric(net,g):base,read=readout(net,paths);
   if(t===1&&arm==="C")check(read.equal===paths.length);
   if(t===1&&arm==="D")check(read.equal===0);
   rows.push({n,seed,arm,t,attempts,tries,writes,now,...read,
    retained:m.retained,mean:m.mean,b4:m.b4,b8:m.b8,squares:m.squares});
  }
  for(let i=0;i<2*n;i++)writes-=net.back();
  check(writes===0&&net.fingerprint()===init,"inverse");
 }
 return rows;
}
if(require.main===module){
 if(!isMainThread){
  const {n,group}=workerData,rows=[];
  for(let i=group;i<24;i+=6)rows.push(...trial(n,250500+i));
  parentPort.postMessage(rows);
 }else (async()=>{
  for(const n of [128,256,512,1024]){
   const jobs=Array.from({length:6},(_,group)=>new Promise((resolve,reject)=>{
    const w=new Worker(__filename,{workerData:{n,group}});
    w.on("message",resolve);w.on("error",reject);
   }));
   const rows=(await Promise.all(jobs)).flat().sort((x,y)=>x.seed-y.seed);
   fs.writeFileSync(path.join(__dirname,"raw"+n+".csv"),csv(rows));
   console.log(n,rows.length,"rows, all inverse checks passed");
  }
 })().catch(e=>{console.error(e);process.exitCode=1});
}
module.exports={setup,trial,readout};
