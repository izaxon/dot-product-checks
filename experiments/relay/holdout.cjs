"use strict";
// Exploratory test of the first connected rule, selected because it
// alone gave schedule-independent laps on the original 27 rings.
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const {start}=require("../loop/run.cjs");
const {rng}=require("../rewire/scale.cjs");
const {contact}=require("../gradient/run.cjs");
const {index}=require("../sprout/rule.cjs");
const {select,step}=require("../priority/rule.cjs");
const {adjacent}=require("../edge/law.cjs");
const {isolate,walk}=require("./test.cjs");
const rule=require("./detour.json")[0];

function recreate(v){
 const n=+v.n,seed=+v.seed,random=rng(seed+20000000+(+v.j)*1000000);
 const {g}=start(n,seed);
 let I=index(g),alloc=n;
 for(let t=0;t<=64;t++){
  const sites=contact(g,I);
  if(sites){assert.equal(t,+v.t);return {sites,g}}
  const {out}=select(g,I,v.mode,"FVR");
  I=step(g,I,out[Math.floor(random()*out.length)],()=>alloc++);
 }
 throw Error("missing contact");
}
// Closed-form resource criterion. Observer only.
function predict(g,order){
 const n=order.length,ring=new Set(order);
 const bases=order.map(u=>[...g.get(u).keys()].find(v=>!ring.has(v)));
 const none={forever:0,safe:0};
 if(n<9||bases.includes(undefined))return none;
 const b=i=>bases[(i+n)%n];
 if(adjacent(g,b(0)).includes(b(-3)))return none;
 let safe=1;
 for(let i=0;i<n;i++){
  if(new Set([b(i-3),b(i),b(i+1),b(i+2)]).size!==4)return none;
  const q=[...g.get(b(i)).keys()].filter(v=>!ring.has(v)&&![b(i-4),b(i-1),b(i+1)].includes(v));
  if(!q.some(x=>x!==b(i-3)))return none;
  if(q.includes(b(i-3)))safe=0;
 }
 return {forever:1,safe};
}
const [head,...lines]=fs.readFileSync(path.join(__dirname,"../priority/fresh_cases.csv"),"utf8").trim().split(/\r?\n/);
const keys=head.split(","),summary={contacts:lines.length,starts:0,states:0,writes:0,possible:0,safe:0,
 possibleEither:0,safeEither:0,safeBoth:0};
for(const line of lines){
 const v=Object.fromEntries(line.split(",").map((x,i)=>[keys[i],x]));
 const s=recreate(v);
 let live=0,certain=0;
 for(const reverse of [false,true]){
  const {g,order}=isolate(s,reverse);
  assert.equal(order.length,+v.m);
  const pred=predict(g,order),observed=walk(s,reverse,rule);
  assert.equal(pred.forever,observed.forever,line);
  assert.equal(pred.safe,observed.safe,line);
  live+=pred.forever;certain+=pred.safe;
  summary.starts++;summary.states+=observed.states;summary.writes+=observed.written;
 }
 summary.possible+=live;summary.safe+=certain;
 summary.possibleEither+=+(live>0);summary.safeEither+=+(certain>0);summary.safeBoth+=+(certain===2);
 if(summary.starts%800===0)console.log(summary.starts);
}
console.log(summary);
fs.writeFileSync(path.join(__dirname,"holdout.json"),JSON.stringify(summary,null,2)+"\n");
