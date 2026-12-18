"use strict";
const assert=require("node:assert/strict");
const {rng}=require("../rewire/scale.cjs");
const pick=(a,r)=>a[Math.floor(r()*a.length)];
function shuffle(a,r){
 for(let i=a.length-1;i>0;i--){
  const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]];
 }
 return a;
}
function seeds(n,seed){
 const random=rng(seed);
 for(let pass=1;pass<=100000;pass++){
  const stubs=shuffle(Array.from({length:3*n},(_,i)=>Math.floor(i/3)),random);
  const links=Array.from({length:n},()=>new Set()),edges=[];
  for(let i=0;i<stubs.length;i+=2){
   const u=stubs[i],v=stubs[i+1];
   if(u===v||links[u].has(v)||[...links[u]].some(w=>links[v].has(w)))break;
   links[u].add(v);links[v].add(u);edges.push([u,v]);
  }
  if(edges.length!==1.5*n)continue;
  const seen=new Set([0]);for(const v of seen)for(const w of links[v])seen.add(w);
  if(seen.size===n)return {edges,pass};
 }
 throw Error("sampling exhausted");
}
// The map at a unit maps each external neighbor to the physical vertex
// providing that port. Only the three internal links of a locked unit
// are suppressed in this representation.
function mix(n,edges,seed,memory,relabel=false){
 const r=rng(seed+100000),ids=Array.from({length:n},(_,i)=>relabel?n-1-i:i);
 const all=ids.slice(),pos=new Map(all.map((v,i)=>[v,i]));
 const adj=new Map(ids.map(i=>[i,new Map()])),blocks=new Map(),history=[];
 let changed=0,born=0,first=0;
 for(const [a,b] of edges){
  const u=ids[a],v=ids[b];adj.get(u).set(v,u);adj.get(v).set(u,v);
 }
 function remove(u){
  const i=pos.get(u),tail=all.pop();
  if(i<all.length){all[i]=tail;pos.set(tail,i)}
  pos.delete(u);adj.delete(u);
 }
 function lock(tri){
  if(!tri.every(u=>adj.has(u)&&!blocks.has(u)))return;
  const outside=tri.map(u=>[...adj.get(u).keys()].find(w=>!tri.includes(w)));
  if(new Set(outside).size!==3)return;
  const z=n+blocks.size,ext=new Map();
  tri.forEach((v,i)=>{
   const w=outside[i],back=adj.get(w);
   ext.set(w,v);back.set(z,back.get(v));back.delete(v);remove(v);
  });
  pos.set(z,all.length);all.push(z);adj.set(z,ext);blocks.set(z,tri);
 }
 function fresh(u,v,out){
  if(blocks.has(u)||blocks.has(v))return;
  for(const w of adj.get(u).keys())if(!blocks.has(w)&&adj.get(v).has(w))out.push([u,v,w]);
 }
 function exchange(t){
  const u=pick(all,r),v=pick([...adj.get(u).keys()],r);
  const U=adj.get(u),V=adj.get(v);
  const x=pick([...U.keys()].filter(w=>w!==v),r),y=pick([...V.keys()].filter(w=>w!==u),r);
  if(x===y||U.has(y)||V.has(x))return;
  const X=adj.get(x),Y=adj.get(y);
  U.set(y,U.get(x));V.set(x,V.get(y));X.set(v,X.get(u));Y.set(u,Y.get(v));
  U.delete(x);V.delete(y);X.delete(u);Y.delete(v);changed++;
  const newTri=[];fresh(u,y,newTri);fresh(v,x,newTri);
  if(newTri.length){
   born+=newTri.length;if(!first)first=t;
   if(memory)for(const tri of shuffle(newTri,r))lock(tri);
  }
 }
 for(let t=1;t<=128*n;t++){
  exchange(t);
  if(t%n===0)history.push(blocks.size);
 }
 // Collect exactly once per triangle, in traversal order, not name order.
 const remaining=[],seen=new Set();
 for(const u of all)for(const v of adj.get(u).keys()){
  const arr=[];fresh(u,v,arr);
  for(const tri of arr){
   const key=tri.map(x=>pos.get(x)).sort((a,b)=>a-b).join("/");
   if(!seen.has(key)){seen.add(key);remaining.push(tri)}
  }
 }
 if(!memory)for(const tri of shuffle(remaining,r))lock(tri);
 const out={blocks,adj,changed,born,first,remaining:remaining.length,history};
 verify(out,n);
 return out;
}
function verify({adj,blocks},n){
 const g=new Map(Array.from({length:n},(_,i)=>[i,new Set()]));
 function join(u,v){
  assert(u!==v&&!g.get(u).has(v));g.get(u).add(v);g.get(v).add(u);
 }
 for(const [id,tri] of blocks){
  assert.deepEqual(new Set(adj.get(id).values()),new Set(tri));
  tri.forEach((u,i)=>join(u,tri[(i+1)%3]));
 }
 const done=new Set();
 for(const [u,ports] of adj){
  assert.equal(ports.size,3);
  for(const [v,x] of ports){
   assert(v!==u&&adj.get(v).has(u));if(!blocks.has(u))assert.equal(x,u);
   if(!done.has(v))join(x,adj.get(v).get(u));
  }
  done.add(u);
 }
 const seen=new Set([0]);for(const u of seen){
  assert.equal(g.get(u).size,3);
  for(const v of g.get(u))seen.add(v);
 }
 assert.equal(seen.size,n);assert.equal(adj.size+2*blocks.size,n);
 return g;
}
module.exports={pick,shuffle,seeds,mix,verify};
