"use strict";
// Exploratory follow-up. Minimum separation among all four cross-pairs
// of arc endpoints. Stop the search at two hops and report 3+ as such.
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
const {state,advance}=require("./law.cjs");
const {prism,save}=require("./run.cjs");
const [cols,...rows]=fs.readFileSync(path.join(__dirname,"prism.csv"),"utf8").trim().split(/\r?\n/).map(x=>x.split(","));
const results=[];
for(const data of rows){
 const r=Object.fromEntries(cols.map((k,i)=>[k,data[i]]));
 if(r.overlap)continue;
 const {edges}=prism(+r.lead,+r.writer[0]);
 const s=state(edges,[r.a,r.b].map(str=>str.split("-").map(Number)));
 let dist=3;
 for(let t=0;t<=128;t++){
  for(const a of s.arcs[0])for(const b of s.arcs[1]){
   assert.notEqual(a,b);
   if(s.g.get(a).has(b))dist=1;
   else if([...s.g.get(a)].some(c=>s.g.get(b).has(c)))dist=Math.min(dist,2);
  }
  if(t<128)advance(s);
 }
 const {lead,writer,a,b,firstA,firstB}=r;
 results.push({lead,writer,a,b,firstA,firstB,separation:dist===3?"3+":String(dist)});
}
save("distance.csv",results);
for(const separation of ["1","2","3+"]){
 const rows=results.filter(x=>x.separation===separation);
 console.log(separation,rows.length,"one",rows.filter(x=>!!x.firstA!==!!x.firstB).length,
  "both",rows.filter(x=>x.firstA&&x.firstB).length);
}
