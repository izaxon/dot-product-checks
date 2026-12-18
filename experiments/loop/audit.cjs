"use strict";
const {simulate,save}=require("./run.cjs");
const {validate}=require("../edge/run.cjs");
const {check,certificate}=require("../sprout/audit.cjs");
const {deg,adjacent}=require("../edge/law.cjs");
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
function rows(file){
 const [first,...rest]=fs.readFileSync(path.join(__dirname,file+".csv"),"utf8").trim().split(/\r?\n/);
 const fields=first.split(",");
 return rest.map(s=>Object.fromEntries(s.split(",").map((x,i)=>[fields[i],x])));
}
// Independent of the stored route, recover the active cycle by peeling leaves.
function peel(g){
 const d=new Map(),peel=[];
 for(const u of g.keys()){
  const k=deg(g,u);if(k)d.set(u,k);if(k===1)peel.push(u);
 }
 const seen=new Set([d.keys().next().value]);
 for(const x of seen)for(const y of adjacent(g,x))seen.add(y);
 assert.equal(seen.size,d.size);
 const active=d.size;
 for(const x of peel){
  d.delete(x);
  for(const y of adjacent(g,x))if(d.has(y)){
   const k=d.get(y)-1;d.set(y,k);if(k===1)peel.push(y);
  }
 }
 for(const k of d.values())assert.equal(k,2);
 return {active,core:new Set(d.keys())};
}
function audit(v){
 const n=+v.n,seed=+v.seed,j=+v.j,mode=v.mode;
 let pure=0,preFork=0,preTurn=0,initial=[],leaves=null,orders=[],original=0;
 function inspect(s){
  const {g,events,heads,extra,ring,steps,S,closed,cert,add,cut,e}=s;
  check({...s,events:events.filter(x=>!extra.includes(x))},"full");
  const {lights,tri}=validate(g),{active,core}=peel(g);
  assert.equal(lights-active+1,+!!closed);
  assert.equal(lights,1+add-cut+S+(closed?(mode==="bridge"?3:1):0));
  assert.equal(g.size,n+2*S+(closed&&mode==="bridge"?2:0));
  assert.deepEqual(core,new Set(ring));
  if(!steps){assert(!tri&&lights===1);initial=[...g.keys()].filter(u=>deg(g,u))}
  if(!closed&&s.I.forks.size)preFork=1;
  if(closed===steps&&closed){
   pure=+(active===ring.length);
   original=+initial.every(x=>core.has(x));
  }
  if(closed){
   assert.equal(ring.length,+v.m+S);
   ring.forEach((x,i)=>assert.equal(g.get(x).get(ring[(i+1)%ring.length]),1));
  }
  const ends=[...g.keys()].filter(u=>deg(g,u)===1);
  const alt=[];
  for(let i=0;i<ends.length;i++)for(const b of ends.slice(i+1)){
   const a=ends[i],key=[a,b].sort().join("/");
   if(mode==="link"&&g.get(a).get(b)===0)alt.push(key);
   if(mode==="bridge"&&!g.get(a).has(b))for(const z of g.get(a).keys())
    if(!deg(g,z)&&g.get(b).has(z))alt.push(key+"/"+z);
  }
  assert.deepEqual(extra.map(x=>[x.u,x.v].sort().join("/")+(mode==="link"?"":"/"+x.w)).sort(),alt.sort());
  if(cert){
   assert(certificate(s)&&!extra.length);
   const ids=[...heads.values()].map(x=>[x.b,x.p,x.q].join("/")).sort();
   if(!leaves)leaves=ids;
   assert.deepEqual(ids,leaves);
   if(e?.d)preTurn++;
  }
  if(e&&steps<+v.cert)orders.push(events.length);
 }
 const result=simulate(n,seed,j,mode,undefined,inspect);
 for(const [k,value] of Object.entries(result))assert.equal(String(value),v[k]);
 assert.deepEqual(simulate(n,seed,j,mode,undefined,null,true),result);
 assert.equal(preTurn,7);
 return {n,seed,j,mode,initial:initial.join("/"),pure,preFork,original,options:orders.join("/")};
}
if(require.main===module){
 const out=rows("hits").map(audit);save("audit",out);
 console.log("audited",out.length,"bare cycle",out.filter(x=>x.pure));
}
module.exports={rows,peel};
