"use strict";
const {mix,seeds,verify}=require("./graph.cjs");
const {field,excite,traverse}=require("./loops.cjs");
const {pair,predictions}=require("./pulse.cjs");
const {csv}=require("../rewire/engine.cjs");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
function save(file,rows){fs.writeFileSync(path.join(__dirname,file+".csv"),csv(rows))}
function trial(n,seed,memory,relabel=false,source=seeds(n,seed)){
 const net=mix(n,source.edges,seed,memory,relabel);
 const g=verify(net,n);
 const f=field(net,n,seed),dark=field(net,n,seed,true);
 assert.equal(dark.rings.length+dark.flips+dark.unfinished,0);
 const start=excite(f,seed),arm=memory?"memory":"control",cycles=[],tests=[];
 for(const [index,ring] of f.rings.entries()){
  traverse(net,f,g,ring);
  const a=ring.filter(v=>start.has(v));
  const row={n,seed,arm,index,m:ring.length,starts:a.length,kind:"",k:"",pass:0,ends:""};
  if(a.length===2){
   const pred=predictions(ring,start);
   row.kind=pred.kind;row.k=pred.k;
   const runs=["old","new","random"].map(schedule=>{
    const t=pair(net,f,ring,start,schedule,seed+400000+100*index);
    tests.push({n,seed,arm,index,m:ring.length,kind:row.kind,k:row.k,schedule,...t});
    return t;
   });
   if(runs.every(t=>t.result==="pass"&&t.ends===runs[0].ends)){
    row.pass=1;row.ends=runs[0].ends;
   }
  }
  cycles.push(row);
 }
 const row={n,seed,arm,tries:source.pass,changes:net.changed,births:net.born,first:net.first,
  left:net.remaining,blocks:net.blocks.size,eligible:f.eligible,rank:f.rank,initialOdd:f.initialOdd,
  flips:f.flips,unfinished:f.unfinished,rings:f.rings.length,active:f.active.size,
  maxRing:Math.max(0,...f.rings.map(a=>a.length)),starts:start.size,
  pairs:cycles.filter(c=>c.starts===2).length,hits:cycles.filter(c=>c.pass).length};
 return {row,cycles,tests,net,g,f,start,source};
}
function main(){
 const rows=[],cycles=[],tests=[];
 for(const [i,n] of [48,96,192].entries()){
  for(let k=1;k<=64;k++){
   const seed=2518000+i*1000+k,source=seeds(n,seed);
   for(const memory of [false,true]){
    const x=trial(n,seed,memory,false,source);
    rows.push(x.row);cycles.push(...x.cycles);tests.push(...x.tests);
   }
  }
  console.log(n,rows.length,cycles.length,tests.length);
 }
 save("networks",rows);save("cycles",cycles);save("pairs",tests);
}
if(require.main===module)main();
module.exports={save,trial};
