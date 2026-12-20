"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const rules=require("./detour.json");
const {cases,replay}=require("../gradient/contact.cjs");
const {copy,validate}=require("../edge/run.cjs");
const {adjacent,deg}=require("../edge/law.cjs");
const {recover}=require("../gradient/run.cjs");
const {csv}=require("../rewire/engine.cjs");
const {options,flip}=require("./graph.cjs");

function isolate(s,reverse){
 const g=copy(s.g),sites=reverse?[...s.sites].reverse():s.sites;
 const [t,h]=sites,ring=recover(g),set=new Set(ring);
 for(const u of sites.slice(2)){
  const p=adjacent(g,u).find(v=>!set.has(v));
  for(const q of adjacent(g,p))flip(g,[p,q]);
 }
 const i=ring.indexOf(t),m=ring.length,d=ring[(i+1)%m]===h?1:-1;
 const order=ring.map((_,j)=>ring[(i+d*j+m)%m]);
 assert.equal(order[1],h);
 return {g,order};
}
// The observer reads all hot edges. Verify the entire pattern, the
// physical graph, and each individual write independently of options().
function observe(g,order){
 const n=order.length;
 let lights=0;
 const x=order.map((u,i)=>{
  assert(g.get(u).get(order[(i+1)%n])===1);
  const p=adjacent(g,u).find(v=>!order.includes(v));
  if(p===undefined)return 0;
  assert.equal(order.filter(w=>g.get(p).get(w)===1).length,1);
  if(deg(g,p)===2)assert.equal(deg(g,adjacent(g,p).find(v=>v!==u)),1);
  assert(deg(g,p)<=2);
  lights+=deg(g,p);
  return deg(g,p);
 });
 assert.equal(lights+n,validate(g).lights);
 return x.join("");
}
function bits(g){
 return [...g].flatMap(([u,nb])=>[...nb].filter(([v])=>v>u).map(([,b])=>b)).join("");
}
function walk(s,reverse,rule){
 const {g,order}=isolate(s,reverse),m=order.length;
 let written=0;
 const ids=new Map(),edges=[],states=[];
 function visit(h,j){
  const k=bits(h)+"/"+j;
  if(!ids.has(k)){
   ids.set(k,states.length);
   states.push({h,j});edges.push([]);
  }
  return ids.get(k);
 }
 visit(g,0);
 let firstStall=Infinity;
 for(let i=0;i<states.length;i++){
  const {h,j}=states[i],word=observe(h,order);
  const expected=Array(m).fill("0");
  [...rule.trace[j%6]].forEach((x,k)=>expected[(m+Math.floor(j/6)-3+k)%m]=x);
  assert.equal(word,expected.join(""));
  const list=options(h,rule);
  // Relabel vertices without changing a single edge.
  const rel=options(copy(h,true),rule);
  assert.deepEqual(rel,list.map(e=>e.map(v=>1000000-3*v)));
  if(!list.length)firstStall=Math.min(firstStall,j);
  for(const e of list){
   const z=copy(h),before=bits(h);flip(z,e);written++;
   assert.equal([...bits(z)].filter((x,n)=>x!==before[n]).length,1);
   edges[i].push(visit(z,(j+1)%(6*m)));
  }
 }
 // Remove dead ends recursively. Remaining states admit indefinite runs.
 const live=new Set(edges.keys());
 for(let again=true;again;){
  again=false;
  for(const i of live)if(!edges[i].some(k=>live.has(k))){live.delete(i);again=true}
 }
 return {row:s.row,side:reverse?"B":"A",rule:rules.indexOf(rule)+1,m,
   states:states.length,written,forever:+live.has(0),safe:+!isFinite(firstStall),
   dead:edges.filter(x=>!x.length).length,firstPhaseBlocked:isFinite(firstStall)?firstStall:""};
}
module.exports={walk,isolate};
if(require.main===module){
const results=[];
cases.forEach((v,i)=>replay(i+1,s=>{
 if(s.num!==1)return;
 for(const rule of rules)for(const rev of [false,true])results.push(walk(s,rev,rule));
}));
fs.writeFileSync(path.join(__dirname,"graph.csv"),csv(results));
for(const k of [1,2,3]){
 const a=results.filter(v=>v.rule===k);
 console.log(k,a.length,"starts",a.reduce((n,x)=>n+x.written,0),"writes");
 for(const key of ["forever","safe"]){
  const b=a.filter(x=>x[key]);
  console.log(key,b.length,"starts on",new Set(b.map(x=>x.row)).size,"rings");
 }
}
}
