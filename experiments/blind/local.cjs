"use strict";
// Exploratory search for *existence* of a path confined to twelve sites.
// Skipping other enabled events is legal for finite paths. Only the chosen
// events (not every proposal) must fit in the window.
const {pack,show,compile,events}=require("./engine.cjs");
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const rules=require("./rules.json");
const start=pack("0000210000120000"),inside=0x0ffffff0;
function search(rule){
 const table=compile(rule),states=[start],prev=new Map([[start,null]]);
 const found={};let cap=false;
 for(let i=0;i<states.length&&!cap;i++){
  const x=states[i],w=show(x).replace(/^0+|0+$/g,"");
  const tag=w==="21"?"cw":w==="12"?"ccw":!w?"empty":null;
  if(tag&&!(tag in found)){
   const flips=[];
   for(let v=x;v!==start;v=prev.get(v))flips.push(31-Math.clz32(v^prev.get(v)));
   found[tag]=flips.reverse();
   if(Object.keys(found).length===3)break;
  }
  for(const t of events(x,table)){
   if((t&~inside)||prev.has(t))continue;
   if(states.length>=20000){cap=true;break}
   states.push(t);prev.set(t,x);
  }
 }
 if(found.cw&&!found.ccw)found.ccw=found.cw.map(i=>30-(i&~1)+(i&1));
 if(found.ccw&&!found.cw)found.cw=found.ccw.map(i=>30-(i&~1)+(i&1));
 for(const [k,f] of Object.entries(found)){
  let s=start;
  for(const i of f){
   const t=(s^(1<<i))>>>0;
   assert(events(s,table).includes(t)&&!(t&~inside));s=t;
  }
  assert.equal(show(s).replace(/^0+|0+$/g,""),{cw:"21",ccw:"12",empty:""}[k]);
 }
 return {id:rule.id,cap,...found};
}
const data=rules.map(search);
fs.writeFileSync(path.join(__dirname,"paths.json"),JSON.stringify(data)+"\n");
for(const k of ["cw","empty","cap"])console.log(k,data.filter(x=>x[k]).length);
console.log(data.filter(x=>[12,19].includes(x.id)));
