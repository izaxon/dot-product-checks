"use strict";
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const {choices,energy,lookup}=require("./rule.cjs");
const rules=require("./frozen.json");
const encode=s=>s.map(x=>"01X2"[x]).join("");
function canonical(s){
 const t=s+s;let c=s;
 for(let j=1;j<s.length;j++)if(t[j]<=c[0]){
  const v=t.slice(j,j+s.length);if(v<c)c=v;
 }
 return c;
}
function explore(rule,n=16,spec=choices,cap=100000){
 const {k,id}=rule,t=lookup(k,rule);
 const gaps=new Map();
 for(let g=0;g<=n-4;g++)gaps.set(canonical(("21"+"0".repeat(g)+"12").padEnd(n,"0")),g);
 const start=[3,1,...Array(Math.floor((n-4)/2)).fill(0),1,3];
 while(start.length<n)start.push(0);
 const h=energy(k,start),states=[start],ids=new Map([[canonical(encode(start)),0]]);
 const out=[],rev=[[]],labels=[];let dead=0,edges=0,example="";
 const basic=()=>({k,id,n,h,states:states.length,edges,dead,example});
 for(let i=0;i<states.length;i++){
  const s=states[i],a=spec(s,k,t),row=[];
  labels.push(gaps.get(canonical(encode(s)))??-1);
  if(!a.length){dead++;if(!example)example=encode(s)}
  for(const z of a){
   assert.equal(energy(k,z),h);
   const v=canonical(encode(z));
   if(!ids.has(v)){
    if(ids.size>=cap)return {...basic(),cap:1};
    ids.set(v,ids.size);states.push(z);rev.push([]);
   }
   const j=ids.get(v);row.push(j);rev[j].push(i);edges++;
  }
  out.push(row);
 }
 // Revisit almost surely iff every reachable state can reach the set.
 // Revisit on every schedule iff no cycle avoids it (and no dead end).
 function visit(pred){
  const set=new Set();labels.forEach((g,i)=>{if(g>=0&&pred(g))set.add(i)});
  const count=set.size;
  if(!count||dead)return {count,sure:false,all:false};
  const reached=new Set(set);
  for(const i of reached)for(const j of rev[i])reached.add(j);
  const sure=reached.size===states.length;
  const remaining=out.map(x=>x.length);
  for(const i of set)for(const j of rev[i])if(--remaining[j]===0)set.add(j);
  return {count,sure,all:set.size===states.length};
 }
 const a=visit(g=>g<=2),b=visit(g=>g>=n-8),c=visit(g=>g===0),d=visit(g=>g===n-4);
 return {...basic(),cap:0,near:a.count,far:b.count,inward:c.count,outward:d.count,
  recurring:+(a.sure&&b.sure),all:+(a.all&&b.all),exact:+(c.sure&&d.sure),exactAll:+(c.all&&d.all)};
}
function save(name,data){
 const keys=[...new Set(data.flatMap(Object.keys))];
 fs.writeFileSync(path.join(__dirname,name+".csv"),[keys.join(","),...data.map(x=>keys.map(k=>x[k]??"").join(","))].join("\n")+"\n");
}
if(require.main===module){
 const main=[],extra=[];
 for(const k of ["P","B","D"]){
  const group=rules.filter(r=>r.k===k).map(r=>explore(r));main.push(...group);
  console.log(k,group.length,["cap","dead","near","far","recurring","all","exact","exactAll"].map(p=>p+"="+group.filter(x=>x[p]).length));
  for(const v of group.filter(x=>x.recurring)){
   console.log(v.k,v.id,v.states);
   for(const n of [12,13,19,24,31])extra.push(explore(rules.find(r=>r.k===v.k&&r.id===v.id),n));
  }
 }
 save("meet",main);
 if(extra.length)save("sizes",extra);
}
module.exports={explore,save,canonical};
