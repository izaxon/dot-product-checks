"use strict";
const {seed,step,edgesOf}=require("../single/law.cjs");
const {state,advance,reverse,checkArcs,key}=require("./law.cjs");
const {shuffle}=require("../single/run.cjs");
const {rng}=require("../rewire/scale.cjs");
const {csv}=require("../rewire/engine.cjs");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
function save(file,rows){fs.writeFileSync(path.join(__dirname,file),csv(rows))}
const directed=edges=>edges.flatMap(([u,v])=>[[u,v],[v,u]]);
const tag=arc=>arc.join("-");
function validate(s){
 checkArcs(s);
 const g=s.g,seen=new Set([g.keys().next().value]);
 for(const v of seen){
  assert.equal(g.get(v).size,3);
  for(const w of g.get(v)){assert(v!==w&&g.get(w).has(v));seen.add(w)}
 }
 assert.equal(seen.size,g.size);
}
function reader(edges,T){
 const cache=new Map();
 return a=>{
  const id=tag(a);
  if(!cache.has(id)){
   const s=state(edges,[a]);let arc=a,word="";
   for(let t=0;t<T;t++){
    const r=step(s.g,arc,s.fresh);
    word+=Number(r.turn);arc=r.arc;
   }
   cache.set(id,word);
  }
  return cache.get(id);
 };
}
function prism(lead,from){
 const s=seed(2);
 let a=[from,1],old=directed(edgesOf(s.g)).map(p=>[p,p]);
 for(let t=0;t<lead;t++){
  const [,v]=a,r=step(s.g,a,s.allocate);
  old=old.map(([orig,[i,j]])=>[orig,[i===v?r.children.get(j):i,j===v?r.children.get(i):j]]);
  a=r.arc;
 }
 return {edges:edgesOf(s.g),old:new Map(old.map(([o,i])=>[tag(i),o])),a};
}
function diff(x,y){
 if(y===undefined)return ["",""];
 let first="",count=0;
 for(let i=0;i<x.length;i++)if(x[i]!==y[i]){count++;if(!first)first=i+1}
 return [first,count];
}
// Projection is an observer-only certificate, never passed to reverse().
function rewind(s,origin,edges,arcs,T,random){
 const names=shuffle(Array.from(s.g.keys()),random),idx=new Map(names.map((v,i)=>[v,i]));
 const input=shuffle(edgesOf(s.g).map(([v,w])=>[idx.get(v),idx.get(w)]),random);
 const work=state(input,s.arcs.slice().reverse().map(a=>a.map(v=>idx.get(v))));
 const root=new Map(names.map((v,i)=>[i,origin.get(v)]));
 for(let k=0;k<T;k++){
  const parents=reverse(work);
  for(const [v,p] of parents){
   if(root.has(p))assert.equal(root.get(p),root.get(v));
   root.set(p,root.get(v));root.delete(v);
  }
 }
 validate(work);
 assert.equal(root.size,work.g.size);
 assert.equal(new Set(root.values()).size,work.g.size);
 const got=new Set(edgesOf(work.g).flatMap(([v,w])=>[key(root.get(v),root.get(w)),key(root.get(w),root.get(v))]));
 assert.equal(got.size,2*edges.length);for(const [v,w] of edges)assert(got.has(key(v,w)));
 assert.deepEqual(work.arcs.map(a=>a.map(v=>root.get(v))).reverse(),arcs);
}
function trial(edges,arcs,solo,meta,T,random,oldWord){
 const s=state(edges,arcs),n=s.g.size;
 const origin=new Map([...s.g.keys()].map(v=>[v,v])),visits=[new Set(),new Set()];
 const words=["",""];let firstContact="",sameTarget="",opposite="",overlap="",joint=0;
 for(let t=0;t<=T;t++){
  const [[u,v],[w,z]]=s.arcs;
  if(firstContact===""&&new Set([u,v,w,z]).size<4)firstContact=t;
  if(sameTarget===""&&v===z)sameTarget=t;
  if(opposite===""&&u===z&&w===v)opposite=t;
  for(let i=0;i<2;i++)for(const p of s.arcs[i]){
   const h=origin.get(p);visits[i].add(h);
   if(overlap===""&&visits[1-i].has(h))overlap=t;
  }
  if(t===T)break;
  if(v===z)joint++;
  const r=advance(s);
  for(const [a,children] of r.children){
   for(const c of children.values())origin.set(c,origin.get(a));
   origin.delete(a);
  }
  for(const i of [0,1])words[i]+=r.turn[i];
  assert.equal(s.g.size,n+4*(t+1)-2*joint);
 }
 const [A,B]=arcs.map(solo),[firstA,dA]=diff(words[0],A),[firstB,dB]=diff(words[1],B);
 const [firstOld,dOld]=diff(B,oldWord),[firstTotal,dTotal]=diff(words[1],oldWord);
 assert(firstA!==1&&firstB!==1);if(overlap==="")assert.equal(firstContact,"");
 validate(s);rewind(s,origin,edges,arcs,T,random);
 return {...meta,a:tag(arcs[0]),b:tag(arcs[1]),firstContact,sameTarget,opposite,overlap,joint,
  firstA,dA,firstB,dB,firstOld,dOld,firstTotal,dTotal,nEnd:s.g.size,
  areaA:[...visits[0]].sort((x,y)=>x-y).join("/"),areaB:[...visits[1]].sort((x,y)=>x-y).join("/")};
}
function main(){
 const T=128,random=rng(250911),rows=[],small=[];
 const start=prism(0,0),base=reader(start.edges,T),all=directed(start.edges);
 for(const a of all)for(const b of all)if(tag(a)!==tag(b))
  rows.push(trial(start.edges,[a,b],base,{lead:0,writer:tag(a),old:tag(b)},T,random,base(b)));
 for(const lead of [1,4,12,28,60])for(const from of [0,5]){
  const {edges,a,old}=prism(lead,from),solo=reader(edges,T);
  for(const b of directed(edges))if(tag(a)!==tag(b)){
   const original=old.get(tag(b));
   rows.push(trial(edges,[a,b],solo,{lead,writer:from+"-1",old:original?tag(original):""},T,random,original?base(original):undefined));
  }
 }
 save("prism.csv",rows);console.log("prism",rows.length);
 const lines=fs.readFileSync(path.join(__dirname,"../single/catalog.csv"),"utf8").trim().split(/\r?\n/).slice(1);
 for(const line of lines){
  const [label,,,text]=line.split(","),edges=text.split("/").map(a=>a.split("-").map(Number)),all=directed(edges),solo=reader(edges,T);
  for(let i=0;i<all.length;i++)for(let j=0;j<i;j++)
   small.push(trial(edges,[all[j],all[i]],solo,{label},T,random));
 }
 save("catalog.csv",small);console.log("catalog",small.length);
}
if(require.main===module)main();
module.exports={reader,prism,trial,validate,rewind,save,directed,tag};
