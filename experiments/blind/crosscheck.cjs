"use strict";
// Verify the exact probabilities by propagating probability mass directly.
// Also recheck the full frozen rule family without the Python bitset encoder.
const {pack,compile,events,canon,rotate}=require("./engine.cjs");
const assert=require("node:assert/strict");
const data=require("./outcomes.json"),rules=require("./rules.json");
const tables=rules.map(compile);
for(let i=0;i<tables.length;i++)for(let j=0;j<i;j++)assert.notDeepEqual(tables[i],tables[j]);
const table=tables[data.rule.id-1],s=pack(data.initial),kinds=new Map();
for(const w of data.rule.trace){
 kinds.set(canon(pack(w)),0);
 kinds.set(canon(pack([...w].reverse().join(""))),1);
}
kinds.set(0,2);kinds.set(canon(pack("22")),3);
const probs=[0,0,0,0];
let mass=new Map([[s,1]]);
for(let t=0;t<5000;t++){
 const after=new Map();
 for(const [x,p] of mass){
  const k=kinds.get(canon(x));
  if(k!==undefined){probs[k]+=p;continue}
  const a=events(x,table);assert(a.length);
  for(const y of a)after.set(y,(after.get(y)||0)+p/a.length);
 }
 mass=after;
 if(probs.reduce((a,b)=>a+b)>1-1e-12)break;
}
for(const [i,c] of data.cases.entries()){
 const [num,den]=c.chance.split("/").map(Number);
 assert(Math.abs(probs[i]-num/den)<1e-10);
 let x=s;
 for(const j of c.steps){
  const y=(x^(1<<j))>>>0;
  assert(events(x,table).includes(y));x=y;
 }
 assert.equal(kinds.get(canon(x)),i);
}
console.log("Distinct functions:",tables.length,"rule 25",probs);
