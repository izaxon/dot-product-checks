"use strict";
// Geometry for the illustration only. The reader never gets coordinates.
const {seed,step,route}=require("../single/law.cjs");
const {ball,count2}=require("./radius.cjs");
const assert=require("node:assert/strict");
const examples=[];
for(const a of [0,5]){
 const s=seed(2);s.arc=[a,1];
 for(let t=0;t<5;t++)s.arc=step(s.g,s.arc,s.allocate).arc;
 const side=a===0;
 const order=side?[19,20,21,7,8,17,0,12,16,18]:[19,20,21,13,14,18,7,8,16,17];
 const places=[[186,87],[186,193],[115,140],[273,87],[273,193],[65,140],[360,87],[360,193],[23,85],[23,195]];
 const coords=new Map(order.map((v,i)=>[v,places[i]]));
 for(const [v,x,y] of side?[[4,195,20],[10,417,140],[11,385,253]]:[[0,419,25],[3,419,255]])coords.set(v,[x,y]);
 const states=[];
 for(const v of [19,20]){
  const u=v===19?20:19;assert.equal(route(s.g,u,v),u);
  const views=[];
  for(const r of [2,3]){
   const b=ball(s.g,v,r),nodes=[...b].map(i=>coords.get(i)),edges=[],squares=new Set();
   assert(nodes.every(Boolean));
   for(const i of b)for(const j of s.g.get(i))if(b.has(j)&&i<j){
    const cycle=[...s.g.get(i)].some(k=>k!==j&&b.has(k)&&[...s.g.get(j)].some(l=>l!==i&&k!==l&&b.has(l)&&s.g.get(k).has(l)));
    if(cycle)squares.add([i,j].join("/"));
    edges.push([coords.get(i),coords.get(j),+cycle]);
   }
   const count=count2(s.g,v,r);
   assert.equal(squares.size,count===1?4:7);
   views.push({nodes,edges,count,from:coords.get(u),to:coords.get(v)});
  }
  states.push(views);
 }
 examples.push(states);
}
process.stdout.write(JSON.stringify(examples));
