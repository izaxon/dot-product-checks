"use strict";
// Exploratory test. No global coordinates or precomputed map are used by
// the sensor. Count cycles with chords allowed, stopping at two.
const {seed,step,route}=require("../single/law.cjs");
const {prepare,save}=require("./run.cjs");
const assert=require("node:assert/strict");
function ball(g,v,r){
 const b=new Set([v]);let frontier=[v];
 for(let k=0;k<r;k++){
  const out=[];
  for(const a of frontier)for(const w of g.get(a))if(!b.has(w)){b.add(w);out.push(w)}
  frontier=out;
 }
 return b;
}
function count2(g,v,r){
 const b=ball(g,v,r);
 let n=0;
 // Visit each square at its smallest id, choosing its opposite vertex
 // by intersecting the neighborhoods of two incident neighbors.
 for(const a of b){
  const adj=[...g.get(a)].filter(w=>a<w&&b.has(w));
  for(let i=0;i<adj.length;i++)for(let j=i+1;j<adj.length;j++)
   for(const c of g.get(adj[i]))if(c>a&&b.has(c)&&g.get(adj[j]).has(c)){
    if(++n===2)return n;
   }
 }
 return n;
}
function test(g,cls,t){
 const {Q,next,dst}=prepare(g);
 const counts=new Map();
 for(const v of g.keys())counts.set(v,count2(g,v,3));
 let wrong3=0,wrong2=0,wrongMove=0;
 for(let a=0;a<dst.length;a++){
  const m=cls==="M";
  wrong3+=Number((counts.get(dst[a])>=2)!==m);
  wrong2+=Number(Boolean(Q[a])!==m);
  // A single missed square triggers S. Compute if this can ever happen
  // on the trajectory below by decomposing the permutation into cycles.
 }
 const visited=new Uint8Array(dst.length);
 for(let a=0;a<dst.length;a++)if(!visited[a]){
  let x=a,len=0,all=true;
  do{visited[x]=1;len++;all=all&&!!Q[x];x=next[x]}while(x!==a);
  if(all!==(cls==="M"))wrongMove+=len;
 }
 if(t>=2)assert.equal(wrong3,0);
 return {t,class:cls,n:g.size,arcs:dst.length,wrong2,wrongMove,wrong3};
}
function witness(){
 // The rooted radius-2 views at t=5 even agree with the incoming edge marked.
 const views=[];
 for(const a of [0,5]){
  const s=seed(2);s.arc=[a,1];
  for(let t=0;t<5;t++)s.arc=step(s.g,s.arc,s.allocate).arc;
  const ids=a===0?[21,17,19,20,7,8,16,18]:[21,18,19,20,13,14,16,17];
  assert.deepEqual(ball(s.g,ids[0],2),new Set(ids));
  assert(s.g.get(ids[1]).has(ids[0]));
  const matrix=ids.map(i=>ids.map(j=>+s.g.get(i).has(j)).join(""));
  views.push({from:a,ids,matrix});
 }
 assert.deepEqual(views[0].matrix,views[1].matrix);
 console.log("same rooted view",views[0].matrix);
 // Stronger witness: the pulse bounces between the same two locally
 // indistinguishable states. Use a single consistent map for both views.
 const paths=[];
 for(const a of [0,5]){
  const s=seed(2);s.arc=[a,1];
  for(let t=0;t<5;t++)s.arc=step(s.g,s.arc,s.allocate).arc;
  const ids=a===0?[19,20,21,7,8,17,0,12]:[19,20,21,13,14,18,7,8];
  paths.push([0,1].map(k=>{
   const v=ids[k],u=ids[1-k],b=ball(s.g,v,2);
   assert.equal(route(s.g,u,v),u);
   assert([...b].every(i=>ids.includes(i)));
   return ids.map(i=>ids.map(j=>b.has(i)&&b.has(j)?+s.g.get(i).has(j):"-").join(""));
  }));
 }
 assert.deepEqual(paths[0],paths[1]);
 console.log("same two observation matrices on a permanent bounce");
}
function main(){
 witness();
 const times=new Set(Array.from({length:129},(_,i)=>i));
 for(let r=1;r<=12;r++){
  const t=4*(2**r-1);for(const n of [t-1,t,t+1,t+2**(r+1)])times.add(n);
 }
 const rows=[];
 for(const cls of ["S","M"]){
  const s=seed(2);if(cls==="M")s.arc=[5,1];
  const last=Math.max(...times);
  for(let t=0;t<=last;t++){
   if(times.has(t))rows.push(test(s.g,cls,t));
   if(t<last)s.arc=step(s.g,s.arc,s.allocate).arc;
  }
 }
 save("radius.csv",rows);
 console.log(rows.length,"snapshots,",rows.filter(x=>x.t>=2).reduce((s,x)=>s+x.arcs,0),"starts from t=2");
}
if(require.main===module)main();
module.exports={ball,count2};
