"use strict";
// Exploratory controls: parity before any rewiring, and permutations
// of the locations of blocks at fixed count on each final quotient.
const {rng}=require("../rewire/scale.cjs");
const {shuffle}=require("./graph.cjs");
const {field}=require("./loops.cjs");
const {trial,save}=require("./run.cjs");
const assert=require("node:assert/strict");
const out=[];
for(const [i,n] of [48,96,192].entries())for(let j=1;j<=64;j++){
 const seed=2518000+i*1000+j;
 const {source,net,row}=trial(n,seed,true);
 const adj=new Map(Array.from({length:n},(_,k)=>[k,new Map()]));
 for(const [a,b] of source.edges){adj.get(a).set(b,a);adj.get(b).set(a,b)}
 const bare=field({adj,blocks:adj},n,seed+500000);
 assert.equal(bare.rank,n/2+1);assert(!bare.unfinished);
 // Traverse the original physical edges with no grouping at all.
 for(const ring of bare.rings)for(let k=0;k<ring.length;k++){
  const u=ring[k],v=ring[(k+1)%ring.length];
  assert(adj.get(u).has(v)&&bare.active.get(u).includes(v));
 }
 const m=16;
 let any=0,active=0,rank=0,expected=0;
 for(let k=0;k<m;k++){
  const tag=seed+600000+10000*k;
  const labels=shuffle([...net.adj.keys()],rng(tag)).slice(0,row.blocks);
  const f=field({adj:net.adj,blocks:new Map(labels.map(v=>[v,true]))},n,tag);
  assert(!f.unfinished);
  any+=+(f.rings.length>0);active+=f.active.size;rank+=f.rank;expected+=1-2**(-f.rank);
 }
 out.push({n,seed,bareRings:bare.rings.length,bareActive:bare.active.size,
  replicas:m,any,active,rank,expected});
}
save("controls",out);
