"use strict";
// Exploratory readout. The decoder only receives an unmarked graph.
const {edgesOf,seed,step}=require("./law.cjs");
const {save,scramble}=require("./run.cjs");
const {rng}=require("../rewire/scale.cjs");
const assert=require("node:assert/strict");
function count(g){
 let n=0;
 for(const [a,adj] of g)for(const b of adj)if(a<b)
  for(const c of adj)if(b<c&&g.get(b).has(c))n++;
 return n;
}
function decode(g){
 const triangles=count(g);
 return {triangles,guess:triangles>2?"side":"bridge"};
}
const results=[];
for(const [a,b] of edgesOf(seed(2).g))for(const start of [[a,b],[b,a]]){
 const {g,allocate}=seed(2);
 let arc=start;
 const kind=[...g.get(a)].some(w=>g.get(b).has(w))?"side":"bridge";
 const random=rng(250900+8*start[0]+start[1]);
 for(let t=0;t<=256;t++){
  const h=scramble(g,arc,random).s.g;
  const {triangles,guess}=decode(h);
  assert.equal(triangles,2+(kind==="side"?Math.floor(t/2):0));
  if(t>=2)assert.equal(guess,kind);
  if([0,1,2,3,4,12,28,60,124,252,256].includes(t))
   results.push({start:start.join("-"),kind,t,triangles,guess:t<2?"ambiguous":guess});
  arc=step(g,arc,allocate).arc;
 }
}
for(const from of [0,5]){
 const {g,allocate}=seed(2);
 let arc=[from,1];
 for(let t=0;t<16380;t++)arc=step(g,arc,allocate).arc;
 const {triangles,guess}=decode(g);
 assert.equal(triangles,from===0?8192:2);
 results.push({start:from+"-1",kind:from===0?"side":"bridge",t:16380,triangles,guess});
}
save("decode.csv",results);
console.log("18 x 255 graph-only classifications from t=2 and two long runs OK");
