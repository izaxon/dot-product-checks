"use strict";
// Extract actual start graphs for the offline viewer; no coordinates in the rule.
const {seeds}=require("../self/graph.cjs");
const {rng}=require("../rewire/scale.cjs");
const {join,adjacent,match}=require("./law.cjs");
const {noise}=require("./run.cjs");
const {identify}=require("./scan.cjs");
const fs=require("node:fs"),path=require("node:path");
const rows=fs.readFileSync(path.join(__dirname,"search.csv"),"utf8").trim().split(/\r?\n/).slice(1);
function example(g,head,name){
 const set=new Set([head]);
 for(const x of set)for(const y of adjacent(g,x))set.add(y);
 const pattern=identify(g,[...set]),{heads,kind}=pattern;
 const core=new Set(set);
 for(const a of heads)for(const v of [a.p,a.q,a.b])core.delete(v);
 const ring=[heads[0].t];let u=ring[0],v=heads[0].h;
 while(v!==ring[0]){
  ring.push(v);const w=adjacent(g,v).find(x=>x!==u&&core.has(x));u=v;v=w;
 }
 const edges=[];
 for(const [a,nb] of g)for(const [b,z] of nb)if(a<b)edges.push([a,b,z]);
 return {name,kind,n:g.size,edges,ring,heads:heads.map(a=>a.h)};
}
const out=[];
for(const line of rows){
 const [id,trial,,kind,,,h]=line.split(",");
 if(kind!=="opposite"||![63,421].includes(+id))continue;
 const r=rng(5000000+(+id)),g=new Map(Array.from({length:48},(_,i)=>[i,new Map()]));
 for(let i=1;i<+trial;i++)for(let j=0;j<72;j++)r();
 for(const [u,v] of seeds(48,4000000+(+id)).edges)join(g,u,v,+(r()<.5));
 out.push(example(g,+h,"Par · nät "+id+" / "+trial));
}
const g=noise(48,seeds(48,2518062).edges,.5,3538062);
out.push(example(g,[...g.keys()].find(v=>match(g,v)),"Ensam · frö 2518062"));
process.stdout.write(JSON.stringify(out));
