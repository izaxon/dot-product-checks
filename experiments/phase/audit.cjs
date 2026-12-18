"use strict";
// Cross-check the Python classifications by forward enumeration of all
// candidates. Check a structural certificate for each positive trace.
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const {prepare}=require("./run.cjs");
const {advance}=require("../twin/law.cjs");
const {certificate}=require("./witness.cjs");
const {csv}=require("../rewire/engine.cjs");
function read(name){
 const [head,...lines]=fs.readFileSync(path.join(__dirname,name+".csv"),"utf8").trimEnd().split(/\r?\n/);
 const fields=head.split(",");
 return lines.map(line=>Object.fromEntries(line.split(",").map((v,i)=>[fields[i],v])));
}
function decode(s){
 const a=[];
 if(s)for(const field of s.split("/")){
  const [v,w=v]=field.split("-").map(Number);
  for(let i=v;i<=w;i++)a.push(i);
 }
 return a;
}
function suffix(a,b){
 const short=Math.min(a.length,b.length);
 for(let n=short;n>=5;n--){
  const x=a.slice(-n),y=b.slice(-n);
  if(x[0]!==y[0])continue;
  const g=x[1]-x[0];
  if(g<2||x[0]+g*(2**n-1)<=2048)continue;
  if(x.every((v,i)=>v===y[i]&&v===x[0]+g*(2**i-1)))return x;
 }
 return [];
}
const raw=read("turns"),scores=read("scores"),report=[];
assert.equal(raw.length,829);assert.equal(scores.length,raw.length);
for(const [i,r] of raw.entries()){
 const m=scores[i];
 for(const key of ["kind","s","p","valid","contact"])assert.equal(r[key],m[key]);
 assert.equal(r.valid,"1");
 const [a,b,u,v]=[r.a,r.b,r.soloA,r.soloB].map(decode);
 const d=suffix(a,b);
 assert.equal(d.length,+m.length);
 assert.equal(+(suffix(u,v).length>0),+m.soloPass);
 assert.equal(+(r.a!==r.soloA&&r.b!==r.soloB),+m.bothChanged);
 assert.equal(+(d.length>0&&r.a!==r.b&&!r.contact&&+m.bothChanged&&!+m.soloPass),+m.strict);
 const extra=r.kind==="pause"&&[[0,4],[1,3],[3,7],[7,15]].some(([s,p])=>s===+r.s&&p===+r.p);
 if(!d.length&&!extra)continue;
 const joint=extra?(a.length<b.length?a:b):d;
 assert.deepEqual(a.slice(-joint.length),joint);assert.deepEqual(b.slice(-joint.length),joint);
 const x=prepare(r.kind,+r.s,+r.p);
 const first=joint[0],gap=joint[1]-first;
 for(let t=0;t<first;t++)advance(x);
 const far=gap%2?"cap":"bridge",near=extra&&far==="bridge"?"cap":"bridge";
 certificate(x,near,far,Math.ceil(gap/2),false);
 const predicted=[];
 let dt=gap,start=near,end=far;
 for(let t=first;t<=2048;){
  predicted.push(t);
  t+=dt;dt=2*dt-Number(start==="cap");
  [start,end]=[end,start];
 }
 assert.deepEqual(predicted,joint);
 report.push({kind:r.kind,s:r.s,p:r.p,outcome:m.outcome,first,gap,near,far,certifiedAt:first});
}
console.log("checked",raw.length,"certificates",report.length,"misses",report.filter(r=>!r.certifiedAt).length);
fs.writeFileSync(path.join(__dirname,"chains.csv"),csv(report));
