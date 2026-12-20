"use strict";
// This file uses 25R only to prepare frozen initial states. No 25R
// movement is allowed in the resource test.
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path");
const {cases,replay,pattern}=require("../gradient/contact.cjs");
const {index}=require("../sprout/rule.cjs");
const {copy}=require("../edge/run.cjs");
const {adjacent,deg}=require("../edge/law.cjs");
const {select,step}=require("../priority/rule.cjs");
const {recover}=require("../gradient/run.cjs");
const {csv}=require("../rewire/engine.cjs");

function outgoing(s){
 const states=new Map();
 function walk(g,depth){
  const I=index(g),{map,out}=select(g,I,s.mode,"FVR");
  if(depth===4){
   assert.equal(pattern(map,s.sites),"1221");
   states.set(JSON.stringify(s.sites.map(x=>map.get(x).path)),{g,map});
   return;
  }
  assert(out.length);
  for(const e of out){
   assert(["shrink","grow"].includes(e.op));
   const h=copy(g);step(h,index(h),e);walk(h,depth+1);
  }
 }
 walk(s.g,0);
 return [...states.values()];
}
// Try *all* disjoint length-two and length-one paths on the
// physical graph, reserving the ring and the other pulse.
function exists(g,reserved,h,f){
 for(const p of g.get(h).keys())if(!reserved.has(p))
  for(const q of g.get(p).keys())if(!reserved.has(q))
   for(const b of g.get(f).keys())if(!reserved.has(b)&&b!==p&&b!==q)
    return true;
 return false;
}
function distance(g,map,ring,sites){
 const [h,t,u,v]=sites;
 const locked=new Set([...ring,...map.get(u).path,...map.get(v).path]);
 const n=ring.length,i=ring.indexOf(h);
 const d=ring[(i+1)%n]===t?-1:1;
 const at=k=>ring[(i+k*d+n)%n];
 assert.equal(at(-1),t);
 let nstep=0;
 while(nstep<n-4&&exists(g,locked,at(nstep),at(nstep+1)))nstep++;
 return nstep;
}
const data=[];
cases.forEach((v,i)=>replay(i+1,s=>{
 if(s.num!==1)return;
 const ring=recover(s.g),nodes=new Set(ring);
 const long=ring.filter(x=>[...s.g.get(x).keys()].some(p=>
   !nodes.has(p)&&[...s.g.get(p).keys()].some(q=>!nodes.has(q)))).length;
 const row={row:i+1,seed:v.seed,m:ring.length,long,outputs:0,zero:0,one:0,two:0,across:0};
 for(const {g,map} of outgoing(s)){
  const [a,b]=[s.sites,[...s.sites].reverse()].map(z=>distance(g,map,ring,z));
  row.outputs++;row[["zero","one","two"][+(a>0)+ +(b>0)]]++;
  if(Math.max(a,b)===ring.length-4)row.across++;
 }
 data.push(row);
}));
fs.writeFileSync(path.join(__dirname,"old.csv"),csv(data));
console.log(data.length,"rings",data.filter(x=>x.long===x.m).length,"all long");
for(const k of ["outputs","zero","one","two","across"])
 console.log(k,data.reduce((a,r)=>a+r[k],0),data.filter(x=>x[k]>0).length,"rings with at least one");
