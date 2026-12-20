"use strict";
const rules=require("./rules.json");
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const {pack,show,rotate,canon,compile,events,start,contact,out,gaps,random}=require("./engine.cjs");

function single(n,d,table){
 let s=(d===1?"21":"12").padEnd(n,"0");
 assert.equal(table[0],0);
 for(let j=0;j<n;j++){
  const target=d===1?s.at(-1)+s.slice(0,-1):s.slice(1)+s[0];
  for(let k=0;k<4;k++){
   const choices=[],a=s.slice(-4)+s+s.slice(0,4);
   for(let i=0;i<n;i++){
    const mask=table[pack(a.slice(i,i+9))];
    for(let b=0;b<2;b++)if(mask&(1<<b))choices.push([i,b]);
   }
   assert.equal(choices.length,1);
   const [[i,b]]=choices;
   s=s.slice(0,i)+"01X2"["01X2".indexOf(s[i])^(1<<b)]+s.slice(i+1);
  }
  assert.equal(s,target);
 }
}
// Any wrong bit makes the Hamming distance unattainable in the time left.
function strict(table){
 const target=pack("1221");
 function walk(s){
  if(s===target)return {ways:1,all:true,p:1};
  const a=events(s,table);
  let all=!!a.length,p=0,ways=0;
  for(const t of a){
   if(!((t^s)&(s^target))){all=false;continue}
   const r=walk(t);all=all&&r.all;p+=r.p/a.length;ways+=r.ways;
  }
  return {ways,all,p};
 }
 return walk(pack("2112"));
}

function graph(table,observe=null){
 const ids=new Map([[start,0]]),states=[start],next=[];
 let dead=0,first="";
 for(let i=0;i<states.length;i++){
  const a=events(states[i],table).map(canon);
  if(a.length===0){dead++;if(!first)first=show(states[i])}
  const row=[];
  for(const v of a){
   if(!ids.has(v)){
    if(ids.size>=20000)return {cap:1,states:ids.size,dead,first,contact:+ids.has(contact),out:+ids.has(out)};
    ids.set(v,ids.size);states.push(v);
   }
   row.push(ids.get(v));
  }
  next.push(row);
 }
 // Iterative Kosaraju. Separate transient loops from closed recurrent classes.
 const rev=states.map(()=>[]),seen=new Set(),order=[];
 next.forEach((a,i)=>a.forEach(j=>rev[j].push(i)));
 for(let i=0;i<states.length;i++)if(!seen.has(i)){
  const stack=[[i,0]];seen.add(i);
  while(stack.length){
   const f=stack.at(-1),v=f[0];
   if(f[1]===next[v].length){order.push(v);stack.pop();continue}
   const j=next[v][f[1]++];
   if(!seen.has(j)){seen.add(j);stack.push([j,0])}
  }
 }
 seen.clear();
 let cyclic=0,closed=0,maxClosed=0,example="";
 for(const i of order.reverse()){
  if(seen.has(i))continue;
  const set=new Set([i]);seen.add(i);
  for(const v of set)for(const j of rev[v])if(!seen.has(j)){set.add(j);seen.add(j)}
  if(set.size>1||next[i].includes(i)){
   cyclic++;
   if([...set].every(v=>next[v].every(j=>set.has(j)))){
    if(observe)observe([...set].map(i=>states[i]));
    closed++;maxClosed=Math.max(maxClosed,set.size);
    if(!example)example=show(states[i]);
   }
  }
 }
 const follow=new Set(states.map((x,i)=>gaps.get(x)<=2?i:-1).filter(i=>i>=0));
 for(const i of follow)for(const j of next[i])follow.add(j);
 const weak=+[...follow].some(i=>gaps.get(states[i])>=9);
 return {cap:0,states:ids.size,dead,first,contact:+ids.has(contact),out:+ids.has(out),
    cyclic,closed,maxClosed,example,weak};
}
function runs(rule,table){
 let stopped=0,near=0,weakHits=0,arrive=0,exit=0,zero=0,stepsTotal=0;
 for(let j=0;j<64;j++){
  const rnd=random(25000000+rule.id*1000+j);
  let s=start,close=false,recovered=false,hit=false,turned=false;
  for(let step=0;step<=512;step++){
   const c=canon(s),g=gaps.get(c);
   if(g<=2)close=true;
   if(close&&g>=9)recovered=true;
   if(c===contact)hit=true;
   if(hit&&c===out)turned=true;
   const a=events(s,table);
   if(!a.length||step===512){
    stopped+=+!a.length;stepsTotal+=step;zero+=+(s===0);break;
   }
   s=a[Math.floor(rnd()*a.length)];
  }
  near+=+close;weakHits+=+recovered;arrive+=+hit;exit+=+turned;
 }
 return {stopped,near,weakHits,arrive,exit,zero,stepsTotal};
}
function main(){
 const results=rules.map(r=>{
  const table=compile(r);
  for(const n of [12,16,19,31])for(const d of [1,-1])single(n,d,table);
  const a=strict(table),g=graph(table),m=runs(r,table);
  return {id:r.id,r:r.r,reads:r.reads,...a,...g,...m};
 });
 const keys=[...new Set(results.flatMap(Object.keys))];
 fs.writeFileSync(path.join(__dirname,"results.csv"),[keys.join(","),...results.map(x=>keys.map(k=>x[k]??"").join(","))].join("\n")+"\n");
 for(const k of ["ways","all","cap","dead","contact","out","cyclic","closed","weak","stopped","near","weakHits","arrive","exit","zero"])
  console.log(k,results.filter(x=>x[k]).length,results.reduce((a,x)=>a+(+x[k]||0),0));
 console.log("strict possible",results.filter(x=>x.ways).map(x=>x.id));
}
if(require.main===module)main();
module.exports={strict,graph};
