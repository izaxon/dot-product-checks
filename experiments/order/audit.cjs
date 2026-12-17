"use strict";
// Independent validation of inputs, single-step readout and selected distances.
const {setup}=require("./run.cjs");
const {Net,check,csv}=require("../rewire/engine.cjs");
const {metric}=require("../rewire/scale.cjs");
const {dist}=require("../rewire/paths.cjs");
const fs=require("node:fs"),path=require("node:path");

function validate(g,paths,starts){
 const n=g.length,centers=new Map();
 check(paths.length*32===n&&new Set(paths.flat()).size===6*paths.length);
 check(g.every((adj,u)=>adj.length===3&&new Set(adj).size===3&&adj.every(v=>v!==u&&g[v].includes(u))));
 check(dist(g,0).every(d=>d>=0));
 for(const w of paths){
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)
   check(g[w[i]].includes(w[j])===(j===i+1));
  for(const [u,v] of [[w[0],w[1]],[w[4],w[5]]]){
   check(!g[u].some(x=>g[v].includes(x)));
   centers.set(u,v);centers.set(v,u);
  }
 }
 for(const [u,v] of centers)check(g[u].filter(j=>centers.has(j)).join()===String(v));
 for(const [arm,p] of Object.entries(starts)){
  check(p.length===n/8&&new Set(p.map(e=>e.join())).size===p.length);
  check(p.every(([u,v])=>g[u].includes(v)));
  if(arm==="A")continue;
  const x=new Map(p.map(([u,v])=>[v,u]));
  check(x.size===centers.size);
  for(const [v,w] of centers)check(x.has(v)&&x.get(v)!==w);
  for(const [a,b,c,d,e,f] of paths){
   if(arm!=="B")check(((x.get(b)===c)===(x.get(e)===d))===(arm==="C"));
   for(const v of [a,b,f])check(starts.C.some(([j,i])=>i===v&&j===x.get(v)));
  }
 }
 return centers;
}
function decode(g,h,centers){
 const answer=new Map();
 for(const [u,v] of centers){
  const remaining=g[u].filter(i=>i!==v&&h[u].includes(i));
  if(remaining.length===1)answer.set(u,remaining[0]);
 }
 return answer;
}
function verifyDistance(net,initial){
 const g=net.graph(),m=metric(net,initial);
 let sum=0,b4=0,b8=0;
 for(let i=0;i<net.n;i++){
  for(const d of dist(g,i)){
   check(d>=0);sum+=d;b4+=d<=4;b8+=d<=8;
  }
 }
 check(sum/(net.n*(net.n-1))===m.mean&&b4/net.n===m.b4&&b8/net.n===m.b8);
}
module.exports={decode,validate};
if(require.main===module){
const rows=[];
for(const n of [128,256,512,1024]){
 const counts={};
 for(let seed=250500;seed<250524;seed++){
  const {g,paths,starts}=setup(n,seed),centers=validate(g,paths,starts);
  for(const arm of ["B","C","D"]){
   const pulses=starts[arm],net=new Net(g,pulses);
   for(let t=1;t<=2*n;t++){
    net.step();
    if(t>4&&t!==8&&t!==2*n)continue;
    if(seed===250500&&t===2*n)verifyDistance(net,g);
    const decoded=decode(g,net.graph(),centers);
    const correct=pulses.filter(([u,v])=>decoded.get(v)===u).length;
    if(t===1)check(correct===pulses.length);
    const row=counts[arm+t]??={n,arm,t,correct:0,wrong:0,unknown:0};
    row.correct+=correct;row.wrong+=decoded.size-correct;row.unknown+=pulses.length-decoded.size;
   }
  }
 }
 rows.push(...Object.values(counts));
}
fs.writeFileSync(path.join(__dirname,"decode.csv"),csv(rows));
console.log(csv(rows.filter(r=>r.arm==="B")));
}
