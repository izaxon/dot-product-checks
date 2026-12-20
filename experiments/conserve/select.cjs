"use strict";
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const {choices,energy,lookup}=require("./rule.cjs");
function solo(k,t){
 const count=k==="B"?3:4;
 for(const n of [12,16,19,31]){
  const empty=Array(n).fill(0);
  assert(!choices(empty,k,t).length);
  for(const d of [1,-1]){
   let s=empty.slice();s[0]=d===1?3:1;s[1]=d===1?1:3;
   const h=energy(k,s);
   for(let j=0;j<n;j++){
    const expected=s.map((_,i)=>s[(i-d+n)%n]);
    for(let b=0;b<count;b++){
     const a=choices(s,k,t);
     if(a.length!==1)return false;
     s=a[0];assert.equal(energy(k,s),h);
    }
    if(!expected.every((x,i)=>x===s[i]))return false;
   }
  }
 }
 return true;
}
const selected=[];
for(const k of ["D","P","B"]){
 const rules=k==="B"?require("./exchange.json"):require("../blind/rules.json");
 const seen=new Map();let passed=0;
 for(const r of rules){
  const t=lookup(k,r);
  if(!solo(k,t))continue;
  passed++;
  const key=Buffer.from(t).toString("base64");
  if(!seen.has(key)){
   const v={k,id:r.id,terms:r.terms,ids:[]};seen.set(key,v);selected.push(v);
  }
  seen.get(key).ids.push(r.id);
 }
 console.log(k,rules.length,passed,seen.size);
}
fs.writeFileSync(path.join(__dirname,"frozen.json"),JSON.stringify(selected)+"\n");
