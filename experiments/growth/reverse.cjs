"use strict";
// Quotients are free to renumber every vertex and every port. Only the
// final comparison uses an isomorphism search on the small seed.
const {advance,undo,validate,V}=require("./law.cjs");
const {start,cases}=require("./run.cjs");
const assert=require("node:assert/strict");
function adjacency(g){
 const a=Array.from({length:g.n},()=>Array(g.n).fill(-1));
 for(let p=0;p<g.link.length;p++)a[V(p)][V(g.link[p])]=g.x[p];
 return a;
}
function same(g,h){
 if(g.n!==h.n)return false;
 const a=adjacency(g),b=adjacency(h),f=[];
 function match(i){
  if(i===g.n)return true;
  for(let j=0;j<g.n;j++)if(!f.includes(j)&&f.every((x,k)=>a[i][k]===b[j][x]&&a[k][i]===b[x][j])){
   f.push(j);if(match(i+1))return true;f.pop();
  }
  return false;
 }
 return match(0);
}
function audit(c){
 let g=start(c);
 for(let t=0;t<9;t++)g=advance(g).out;
 for(let t=0;t<9;t++){
  g=undo(g).old;
  validate(g);
 }
 assert(same(start(c),g));console.log(c[0],"restored");
}
for(const c of cases.slice(0,6))audit(c);
