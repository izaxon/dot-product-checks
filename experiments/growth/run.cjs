"use strict";
const {seed,advance,V,checkUndo,validate,measure,rng}=require("./law.cjs");
const {csv}=require("../rewire/engine.cjs");
const {strict:assert}=require("node:assert");
const fs=require("node:fs"),path=require("node:path");
const {Worker,workerData,parentPort,isMainThread}=require("node:worker_threads");
function save(name,rows){fs.writeFileSync(path.join(__dirname,name+".csv"),csv(rows))}
const cases=[
 ["one","K4",[[0,1]]],["meet","K4",[[0,1],[2,1]]],
 ["loop","K4",[[0,1],[1,2],[2,0]]],["full","K4",[]],
 ["bipartite","K33",[[0,3]]],["cube","cube",[[0,1]]],
 ["quiet","K4",[[0,1]]]
];
function start([label,type,pulses]){
 const g=seed(type,pulses);if(label==="full")g.x.fill(1);return g;
}
function trace(g,steps,options={}){
 const label=options.label||"orbit",quiet=label==="quiet",rows=[],shape=[],schedule=[];
 const firstHit=new Int32Array(g.n).fill(-1);
 let origin=Int32Array.from(firstHit,(_,i)=>i),track=[],born=[],h=[0,0,0,0];
 for(let t=0;t<=steps;t++){
  const lit=new Set();let signals=0;
  for(let p=0;p<g.x.length;p++)if(g.x[p]){
   signals++;const a=origin[V(p)],b=origin[V(g.link[p])];
   if(firstHit[b]<0)firstHit[b]=t;
   if(a!==b)lit.add(Math.min(a,b)*firstHit.length+Math.max(a,b));
  }
  if(t===4)track=Array.from({length:g.n},(_,i)=>i);
  if(options.metrics&&t>=5)for(let read=0;read<2;read++)
   shape.push({label,arm:"live",rep:read,t,...measure(g,rng(400000+100*read+t))});
  const row={label,t,n:g.n,edges:3*g.n/2,signals,blank:3*g.n-signals,
   one:h[1],two:h[2],three:h[3],lit:lit.size,reached:firstHit.filter(x=>x>=0).length,
   unsplit:firstHit.filter(x=>x<0||x===t).length,first:Array.from(firstHit).join("/"),
   alive4:track.filter(x=>x>=0).length,intact4:born.filter(a=>a.every(i=>track[i]>=0)).length};
  rows.push(row);
  if(t===steps)break;
  const r=advance(g,{quiet});h=r.histogram;
  const splits=g.n-h[0];schedule.push(splits);
  assert.equal(r.out.n,g.n+2*splits);
  validate(r.out);checkUndo(g,r);
  const next=new Int32Array(r.out.n);
  for(let i=0;i<g.n;i++){
   next.fill(origin[i],r.first[i],r.first[i+1]);
   if(t===3&&r.split[i])born.push([r.first[i],r.first[i]+1,r.first[i]+2]);
  }
  if(t>=4)track=track.map(i=>i<0||r.split[i]?-1:r.first[i]);
  origin=next;g=r.out;
  assert.equal(g.x.reduce((a,b)=>a+b,0),2*signals+(quiet?0:2*(h[1]+h[2])));
 }
 return {rows,shape,schedule};
}
function run(c){
 const [label,type]=c;
 const {rows,shape,schedule}=trace(start(c),9,{label,metrics:label!=="quiet"});
 if(label!=="quiet")for(let rep=250700;rep<=250707;rep++){
  let net=seed(type);const random=rng(rep);
  for(let t=1;t<=9;t++){
   net=advance(net,{randomCount:schedule[t-1],random}).out;
   assert.equal(net.n,rows[t].n);
   if(t>=5)shape.push({label,arm:"random",rep,t,...measure(net,rng(500000+rep*10+t))});
  }
 }
 return {rows,shape};
}
if(require.main===module){
 if(!isMainThread)parentPort.postMessage(run(workerData));
 else (async()=>{
  const results=[];
  for(let i=0;i<cases.length;i+=3)results.push(...await Promise.all(cases.slice(i,i+3).map(c=>new Promise((res,rej)=>{
   const w=new Worker(__filename,{workerData:c});
   w.on("message",r=>{console.log(c[0],r.rows.at(-1));res(r)});w.on("error",rej);
  }))));
  save("history",results.flatMap(r=>r.rows));save("measure",results.flatMap(r=>r.shape));
 })().catch(e=>{console.error(e);process.exitCode=1});
}
module.exports={trace,save,cases,start};
