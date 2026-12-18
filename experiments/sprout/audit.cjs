"use strict";
const {simulate,save}=require("./run.cjs");
const {rows}=require("./follow.cjs");
const {index}=require("./rule.cjs");
const {validate,enabled}=require("../edge/run.cjs");
const {adjacent,deg}=require("../edge/law.cjs");
const assert=require("node:assert/strict");

// Direct definition on all edges, independent of the incremental index.
function check({g,I,events},mode){
 const slow=index(g);
 assert.deepEqual(slow.forks,I.forks);assert.deepEqual(slow.zeros,I.zeros);
 const expected=[];
 if(mode!=="old")for(const [u,nb] of g){
  const n=deg(g,u);
  if(!n&&[...nb.keys()].some(z=>!deg(g,z)&&[...g.get(z).keys()].every(v=>!deg(g,v)))){
   for(const v of nb.keys())if([1,2].includes(deg(g,v)))expected.push("add/"+u+"/"+v);
  }
  if(mode==="full"&&n===1){
   const [v]=adjacent(g,u);
   if(deg(g,v)===3&&adjacent(g,v).every(w=>deg(g,w)<3)&&adjacent(g,u,0).every(w=>deg(g,w)))
    expected.push("cut/"+u+"/"+v);
  }
 }
 const id=e=>!e.a?[e.op,e.u,e.v].join("/"):e.d?[e.a.h,e.d.h].sort().join("/"):String(e.a.h);
 for(const e of enabled(g,g.keys()))expected.push(id(e));
 assert.deepEqual(events.map(id).sort(),expected.sort());
}

// A complete active cycle with two disjoint pulses and a permanent
// positive neighbor for every dark vertex, excluding long-arm middles.
function certificate({g,heads}){
 if(heads.size!==2)return false;
 const [a,b]=heads.values(),p=new Set([a.p,b.p]);
 const arms=new Set([a.p,a.q,a.b,b.p,b.q,b.b]);
 if(arms.size!==6||new Set([a.t,a.h,b.t,b.h,...arms]).size!==10)return false;
 const ring=new Set();
 for(const v of g.keys()){
  if(!deg(g,v)){
   if(![...g.get(v).keys()].some(w=>deg(g,w)&&!p.has(w)))return false;
  }else if(!arms.has(v))ring.add(v);
 }
 if(ring.size<6)return false;
 const seen=new Set([a.t]);
 for(const v of seen){
  const nbr=adjacent(g,v).filter(x=>ring.has(x));
  if(nbr.length!==2)return false;
  for(const w of nbr)seen.add(w);
 }
 if(seen.size!==ring.size)return false;
 // Opposite orientations measured against one traversal of the cycle.
 let u=a.t,v=a.h;
 while(v!==b.h){
  const w=adjacent(g,v).find(x=>x!==u&&ring.has(x));u=v;v=w;
 }
 return u!==b.t;
}
function audit(v){
 const {m,r,seed,rep,mode}=v,eventSeed=+(v.eventSeed||+seed+4000000+(+rep)*1000000);
 let cert=-1,first=-1,paired=-1,initial=0,turns=[],previous=null;
 function inspect(state){
  const {g,e,steps,heads,S,add,cut}=state;
  check(state,mode);
  const a=validate(g);assert.equal(a.lights,+m+S+add-cut);
  if(!steps)initial=state.events.length;
  if(heads.size&&first<0)first=steps;
  if(heads.size===2&&paired<0)paired=steps;
  if(cert<0&&certificate(state))cert=steps;
  if(cert>=0){
   assert(certificate(state));assert(state.events.every(x=>x.a));
  }
  if(e&&e.d)turns.push([steps+1,S]);
  if(previous&&previous.a){
   for(const x of [previous.a,previous.d].filter(Boolean)){
    const y=heads.get(x.b);
    if(cert>=0&&steps>cert)assert(y&&y.p===x.p&&y.q===x.q&&y.h===(previous.d?x.t:x.f));
   }
  }
  previous=e;
 }
 const result=simulate(+m,+r,+seed,mode,+rep,false,inspect,eventSeed);
 for(const k in result)assert.equal(String(result[k]),v[k]);
 const renamed=simulate(+m,+r,+seed,mode,+rep,true,null,eventSeed);
 assert.deepEqual(renamed,result);
 assert.equal(turns.map(q=>q[0]).join("/"),v.ticks);
 assert.equal(turns.map(q=>q[1]).join("/"),v.global);
 return {set:v.set||mode,seed,eventSeed,initial,first,paired,cert,firstTurn:turns[0][0],last:v.steps};
}
if(require.main===module){
 const data=[...rows("full"),...rows("uncut"),...rows("hits")].filter(v=>+v.hit);
 const output=data.map(audit);
 save("audit",output);
 console.log("audited",output.length,"certified",output.filter(x=>x.cert>=0).length);
 console.log(output.slice(0,7));
}
module.exports={certificate,check};
