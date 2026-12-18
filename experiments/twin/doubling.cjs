"use strict";
// Exploratory extension of the parallel prism start. Before each predicted
// turn omit precisely one update on one side and recompute the other route.
const {edgesOf,route,triangles,step}=require("../single/law.cjs");
const {state,advance}=require("./law.cjs");
const {prism,validate,rewind,save}=require("./run.cjs");
const {rng}=require("../rewire/scale.cjs");
const assert=require("node:assert/strict");
const power=t=>(t>=2&&(t&(t-1))===0);
function alone(g,arc){
 const h=state(edgesOf(g),[arc]),[u,v]=step(h.g,arc,h.fresh).arc;
 return +(route(h.g,u,v)===u);
}
function main(){
 const T=16384,{edges,a}=prism(0,0),arcs=[a,[4,5]],s=state(edges,arcs);
 const origin=new Map([...s.g.keys()].map(x=>[x,x])),rows=[];
 const allowed=[new Set([0,1,3]),new Set([4,5,6])];
 function separated(){
  for(const [i,p] of s.arcs.entries())for(const v of p)assert(allowed[i].has(origin.get(v)));
 }
 let single;
 for(let t=1;t<=T;t++){
  separated();
  if(power(t+1)){
   single=s.arcs.map(p=>alone(s.g,p));
   assert.deepEqual(single,[0,0]);
  }
  const adjacent=s.g.get(s.arcs[0][1]).has(s.arcs[1][1]);
  const r=advance(s);
  for(const [x,group] of r.children){
   for(const v of group.values())origin.set(v,origin.get(x));
   origin.delete(x);
  }
  assert.equal(s.g.size,6+4*t);
  for(const turn of r.turn)assert.equal(turn,+power(t));
  if(power(t)){
   assert(adjacent);
   validate(s);
   rows.push({step:t,n:s.g.size,turnA:r.turn[0],turnB:r.turn[1],withoutLastB:single[0],withoutLastA:single[1],
    receiversAdjacent:+adjacent,disjointAreas:1});
  }
 }
 separated();rewind(s,origin,edges,arcs,T,rng(250912));
 save("doubling.csv",rows);console.log("parallel",T,rows.map(r=>r.step));
}
function delayed(){
 const {edges,a}=prism(4,5),b=[7,0],rows=[];
 for(const pulses of [[a,b],[a],[b]]){
  const s=state(edges,pulses);
  for(let t=1;t<=128;t++){
   const snap=s.arcs.map(([u,v])=>({u,v,degreeT:[...s.g.get(v)].filter(i=>triangles(s.g,i).length).length}));
   const r=advance(s);
   if(pulses.length===2||pulses[0]===a)assert(r.turn.every(x=>x===1));
   if(t<=3||pulses.length===1&&pulses[0]===b)for(let i=0;i<pulses.length;i++)
    rows.push({run:pulses.length===2?"AB":pulses[0]===a?"A":"B",pulse:pulses[i]===a?"A":"B",step:t,...snap[i],choice:r.choices[i],turn:r.turn[i]});
  }
 }
 save("delayed.csv",rows);
}
if(require.main===module){main();delayed()}
