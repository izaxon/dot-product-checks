"use strict";
// Exploratory enumeration on one selected graph. Only simple paths up
// to one closure, then exactly six additions. Include ALL legal events
// in each denominator, even events that leave this class of histories.
const {seeds}=require("../self/graph.cjs");
const {join,deg}=require("../edge/law.cjs");
const {index}=require("../sprout/rule.cjs");
const {certificate}=require("../sprout/audit.cjs");
const {choices,advance}=require("./rule.cjs");
const {save}=require("./run.cjs");
const assert=require("node:assert/strict");
const n=20,seed=52003864,{edges}=seeds(n,seed);
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function reduced(a,b){
 const d=gcd(a,b);return [a/d,b/d];
}
function sum([a,b],[x,y]){return reduced(a*y+b*x,b*y)}
function key(g){
 // Physical graph and bits, independent of Map insertion order.
 return [...g].map(([v,links])=>[...links].filter(([w])=>w>v)
  .map(([w,b])=>2*w+b).sort().join(".")).join("/");
}
function solve(mode){
 const memo=new Map();
 function visit(g,open,left){
  const k=key(g);
  if(memo.has(k))return memo.get(k);
  const I=index(g),{events,heads,extra}=choices(g,I,mode);
  let count=0n,prob=[0n,1n];
  if(!open&&!left){
   if(!extra.length&&certificate({g,heads})){
    count=1n;prob=[1n,1n];
   }
  }else if(events.length){
   for(const e of events){
    const close=e.op===mode;
    if(close){
     if(!open||open+(mode==="bridge"?2:0)<6)continue;
    }else if(e.op!=="add"||open&&deg(g,e.v)!==1)continue;
    // At least six nodes must remain for the arms.
    if(open&&!close&&open>=n-6)continue;
    const h=new Map([...g].map(([u,nb])=>[u,new Map(nb)]));
    let alloc=h.size;
    advance(h,index(h),e,()=>alloc++);
    const next=visit(h,open&&!close?open+1:0,open?left:left-1);
    count+=next.count;
    prob=sum(prob,next.prob);
   }
   prob=reduced(prob[0],prob[1]*BigInt(events.length));
  }
  const value={count,prob};memo.set(k,value);return value;
 }
 const rows=[];
 for(let i=0;i<edges.length;i++){
  const g=new Map(Array.from({length:n},(_,v)=>[v,new Map()]));
  edges.forEach(([u,v],j)=>join(g,u,v,+(j===i)));
  const {count,prob:[num,den]}=visit(g,2,6);
  rows.push({mode,k:i,u:edges[i][0],v:edges[i][1],count,num,den});
  if(i===3&&mode==="bridge")assert(num>0n);
 }
 console.log(mode,memo.size,"states",rows.filter(v=>v.count>0n));
 return rows;
}
save("exact",["link","bridge"].flatMap(solve));
