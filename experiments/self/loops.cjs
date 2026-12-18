"use strict";
const assert=require("node:assert/strict");
const {rng}=require("../rewire/scale.cjs");
const {pick}=require("./graph.cjs");
// Only physical links between two intact blocks are eligible.
function field({adj,blocks},n,seed,dark=false){
 const r=rng(seed+200000),units=[...blocks.keys()],links=new Map(units.map(v=>[v,[]]));
 const edges=[],done=new Set();
 for(const a of units){
  for(const b of adj.get(a).keys())if(blocks.has(b)&&!done.has(b)){
   const e={a,b,on:!dark&&r()<.5};
   edges.push(e);links.get(a).push(e);links.get(b).push(e);
  }
  done.add(a);
 }
 const other=(e,v)=>e.a===v?e.b:e.a;
 let components=0;
 const visited=new Set();
 for(const v of units)if(!visited.has(v)){
  components++;
  const q=new Set([v]);
  for(const u of q){
   visited.add(u);for(const e of links.get(u))q.add(other(e,u));
  }
 }
 const rank=edges.length-units.length+components;
 const odd=new Set();
 function toggle(v){if(odd.has(v))odd.delete(v);else odd.add(v)}
 for(const e of edges)if(e.on){toggle(e.a);toggle(e.b)}
 const initialOdd=odd.size;
 let flips=0;
 while(odd.size&&flips<50*n*n){
  const u=pick([...odd],r),e=pick(links.get(u),r);
  e.on=!e.on;toggle(e.a);toggle(e.b);flips++;
 }
 const rings=[],active=new Map();
 if(!odd.size){
  for(const v of units){
   const on=links.get(v).filter(e=>e.on).map(e=>other(e,v));
   assert(on.length===0||on.length===2);
   if(on.length)active.set(v,on);
  }
  const found=new Set();
  for(const start of active.keys())if(!found.has(start)){
   let v=start,prev=null;const ring=[];
   do{
    assert(!found.has(v));found.add(v);ring.push(v);
    const w=active.get(v).find(x=>x!==prev);prev=v;v=w;
   }while(v!==start);
   assert(ring.length>=3);rings.push(ring);
  }
  assert.equal(found.size,active.size);
  assert.equal(edges.filter(e=>e.on).length,active.size);
 }
 return {rings,active,rank,initialOdd,flips,unfinished:odd.size,eligible:edges.length};
}
// Passive transport test. Cross each physical wire and use the unique
// other active port inside the next triangle. No direction table is needed.
function traverse(net,f,g,ring){
 const {adj}=net;
 for(const direction of [1,-1]){
  let u=ring[0],v=ring[direction===1?1:ring.length-1],visits=0;
  const first=v,seen=new Set();
  do{
   const x=adj.get(u).get(v),y=adj.get(v).get(u);
   assert(g.get(x).has(y));
   const w=f.active.get(v).find(z=>z!==u);
   assert(g.get(y).has(adj.get(v).get(w)));
   assert(!seen.has(v));seen.add(v);
   u=v;v=w;visits++;
  }while(v!==first);
  assert.equal(visits,ring.length);assert.equal(u,ring[0]);
 }
}
// Draw before reading out any cycles. The preferred port is selected
// locally, without reference to a global orientation.
function excite(f,seed){
 const r=rng(seed+300000),out=new Map();
 for(const [u,on] of f.active)if(r()<1/8)out.set(u,pick(on,r));
 return out;
}
module.exports={field,traverse,excite};
