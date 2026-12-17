"use strict";
const {seed,step,triangles,route,edgesOf}=require("../single/law.cjs");
const {csv}=require("../rewire/engine.cjs");
const fs=require("node:fs"),path=require("node:path");
function save(file,rows){fs.writeFileSync(path.join(__dirname,file),csv(rows))}
const assert=require("node:assert/strict");
const sizes=[1,2,4,8,16,32,64],times=new Set(Array.from({length:16},(_,i)=>i));
const laps=new Map();
for(let r=1;r<=12;r++){
 const t=4*(2**r-1);laps.set(t,r);
 for(const i of [t-1,t,t+1,t+2**(r+1)])times.add(i);
}
// A 4-cycle in the induced radius-two ball. Its four vertices must be
// distinct. Chords are allowed. Do not query neighbors outside this ball.
function square(g,v){
 const ball=new Set([v,...g.get(v)]);
 for(const w of g.get(v))for(const x of g.get(w))ball.add(x);
 for(const a of ball){
  const adj=[...g.get(a)].filter(b=>ball.has(b));
  for(let i=0;i<adj.length;i++)for(let j=i+1;j<adj.length;j++){
   for(const c of g.get(adj[i]))if(c!==a&&ball.has(c)&&g.get(adj[j]).has(c))return true;
  }
 }
 return false;
}
// The frozen reader takes only an unmarked graph. Indexing the 3N arcs is
// an exhaustive measurement. Each individual trajectory uses the same P.
function prepare(g){
 const vertices=Array.from(g.keys()),n=g.size;
 const index=new Map(vertices.map((v,i)=>[v,i])),src=[],dst=[];
 const T=new Uint8Array(3*n),F=new Uint8Array(3*n),Q=new Uint8Array(3*n);
 const next=new Int32Array(3*n),seen=new Uint8Array(3*n);
 for(const v of vertices){
  const tri=+(triangles(g,v).length>0),sq=+square(g,v);
  for(const u of g.get(v)){
   const i=src.length;src.push(u);dst.push(v);
   const w=route(g,u,v),k=[...g.get(w)].indexOf(v);
   assert(k>=0);T[i]=tri;F[i]=+(u!==w);Q[i]=sq;
   next[i]=index.get(w)*3+k;assert.equal(seen[next[i]]++,0);
  }
 }
 assert.equal(src.length,3*n);assert(seen.every(x=>x===1));
 return {T,F,Q,next,src,dst};
}
function add(hist,key,m=1){hist.set(key,(hist.get(key)||0)+m)}
function collect(g){
 const before=edgesOf(g),{T,F,Q,next}=prepare(g);
 const hist=new Map(),length=next.length;
 let sq=0;
 for(let a=0;a<length;a++){
  let b=a,word="";
  for(let j=0;j<64;j++){
   word+=String(2*T[b]+F[b]);b=next[b];
  }
  add(hist,word);sq+=Q[a];
 }
 assert.deepEqual(edgesOf(g),before);
 return {hist,sq,length};
}
function marginal(h,k,kind){
 const out=new Map();
 for(const [w,m] of h){
  const prefix=w.slice(0,k);
  add(out,kind==="TF"?prefix:[...prefix].map(c=>kind==="T"?Number(c)>>1:Number(c)&1).join(""),m);
 }
 return out;
}
function compare(t,S,M){
 const total=S.length;
 assert.equal(total,M.length);assert.equal(total,3*(6+2*t));
 const meta={t,r:laps.get(t)||"",n:total/3,arcs:total},scores=[],words=[];
 function emit(reader,k,hitS,hitM,upper=""){
  scores.push({...meta,reader,k,hitS,hitM,accuracy:(hitS+hitM)/(2*total),upper});
 }
 emit("Q",1,total-S.sq,M.sq);
 for(const [c,run] of [["S",S],["M",M]])for(const [seq,count] of run.hist)
  words.push({t,class:c,sequence:"w"+seq,count});
 for(const k of sizes)for(const reader of ["T","F","TF"]){
  if(reader==="TF"&&![1,2,64].includes(k))continue;
  const a=marginal(S.hist,k,reader),b=marginal(M.hist,k,reader);
  let best=0;
  for(const w of new Set([...a.keys(),...b.keys()]))best+=Math.max(a.get(w)||0,b.get(w)||0);
  const ceiling=best/(2*total);
  if(reader==="TF")scores.push({...meta,reader,k,hitS:"",hitM:"",accuracy:"",upper:ceiling});
  else{
   const zero="0".repeat(k);emit(reader,k,total-(a.get(zero)||0),b.get(zero)||0,ceiling);
   for(const h of [a,b]){
    const count=i=>[...h].reduce((s,[w,m])=>s+(w[i]==="1"?m:0),0);
    for(let i=1;i<k;i++)assert.equal(count(0),count(i));
   }
  }
 }
 return {scores,words};
}
function main(){
 const results=[],histograms=[];
 const s=seed(2),m=seed(2);m.arc=[5,1];
 for(let t=0;t<=Math.max(...times);t++){
  if(times.has(t)){
   const {scores,words}=compare(t,collect(s.g),collect(m.g));
   results.push(...scores);histograms.push(...words);
   if(laps.has(t))console.log(t,scores.filter(a=>a.k<=2).map(a=>a.reader+a.k+"="+(a.accuracy||a.upper).toFixed(6)).join(" "));
  }
  if(t===Math.max(...times))break;
  for(const run of [s,m])run.arc=step(run.g,run.arc,run.allocate).arc;
 }
 save("scores.csv",results);save("words.csv",histograms);
 console.log(times.size,"times",results.length,"scores",histograms.length,"patterns");
}
if(require.main===module)main();
module.exports={prepare,square,collect,compare,save,main};
