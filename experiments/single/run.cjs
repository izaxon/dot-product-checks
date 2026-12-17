"use strict";
const {seed,step,route,undo,edgesOf,state}=require("./law.cjs");
const {rng}=require("../rewire/scale.cjs");
const {csv}=require("../rewire/engine.cjs");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
function save(file,data){fs.writeFileSync(path.join(__dirname,file),csv(data))}
function validate(g,[u,v]){
 assert(g.has(u)&&g.get(u).has(v)&&u!==v);
 const queue=new Set([u]);
 for(const x of queue){
  const adj=g.get(x);assert.equal(adj.size,3);
  for(const w of adj){assert(x!==w&&g.get(w).has(x));queue.add(w)}
 }
 assert.equal(queue.size,g.size);
}
function shuffle(a,r){
 for(let i=0;i<a.length;i++){const j=i+Math.floor(r()*(a.length-i));[a[i],a[j]]=[a[j],a[i]]}
 return a;
}
function scramble(g,arc,random){
 const names=shuffle(Array.from(g.keys()),random),other=shuffle(Array.from(g.keys()),random);
 const f=new Map(names.map((v,i)=>[v,other[i]]));
 const e=shuffle(edgesOf(g),random).map(([v,u])=>[f.get(v),f.get(u)]);
 return {s:state(e,arc.map(a=>f.get(a))),f};
}
function iso(g,a,h,b){
 if(g.size!==h.size)return false;
 const f=new Map([[a[0],b[0]],[a[1],b[1]]]),used=new Set(b);
 function match(){
  if(f.size===g.size)return true;
  const i=[...g.keys()].find(v=>!f.has(v));
  for(const j of h.keys())if(!used.has(j)&&[...f].every(([x,y])=>g.get(i).has(x)===h.get(j).has(y))){
   f.set(i,j);used.add(j);
   if(match())return true;
   f.delete(i);used.delete(j);
  }
  return false;
 }
 return match();
}
function measure(g,arc,r){
 const n=g.size,vertices=Array.from(g.keys()),index=new Map(vertices.map((v,i)=>[v,i]));
 const a=Int32Array.from(vertices.flatMap(v=>Array.from(g.get(v),w=>index.get(w))));
 const d=new Int32Array(n),queue=new Int32Array(n);
 function bfs(i){
  queue[0]=i;d.fill(-1);d[i]=0;let tail=1,total=0;
  for(let k=0;k<tail;k++){
   const j=queue[k],dj=d[j];total+=dj;
   for(let p=3*j;p<3*j+3;p++)if(d[a[p]]<0){
    d[a[p]]=dj+1;queue[tail++]=a[p];
   }
  }
  assert.equal(tail,n);
  return total;
 }
 let distA="";
 if(index.has(0)){bfs(index.get(0));distA=d[index.get(arc[1])]}
 const sample=shuffle(Array.from(index.values()),rng(250800+r)).slice(0,64);
 return {distA,mean:sample.reduce((s,i)=>s+bfs(i),0)/sample.length/(n-1)};
}
const key=(u,v)=>u<v?u+":"+v:v+":"+u;
function run(label,pre,fixed){
 const {g,allocate}=seed(pre);
 const initialArc=label==="bridge"?[5,1]:[0,1];
 let arc=initialArc,turns=0,t=0;
 const base=g.size,origin=new Map(Array.from(g.keys(),v=>[v,v])),touched=new Set(),crossed=new Set(),sent=new Set();
 const eid=new Map();let fresh=0;
 for(const [u,v] of edgesOf(g))eid.set(key(u,v),fresh++);
 const rows=[];
 for(let r=0;r<=12;r++){
  const block=new Set(),outBlock=new Set();
  while(t<4*(2**r-1)){
   const [u,v]=arc,home=origin.get(v);
   const id=eid.get(key(u,v));assert.notEqual(id,undefined);block.add(id);crossed.add(id);
   touched.add(home);
   const next=step(g,arc,allocate,fixed);
   origin.delete(v);
   for(const [i,w] of next.children){
    origin.set(w,home);const k=key(i,v);eid.set(key(i,w),eid.get(k));eid.delete(k);
   }
   const a=[...next.children.values()];
   for(let i=0;i<3;i++)eid.set(key(a[i],a[(i+1)%3]),fresh++);
   turns+=next.turn;arc=next.arc;t++;
   const out=eid.get(key(...arc));assert.notEqual(out,undefined);sent.add(out);outBlock.add(out);
   assert.equal(g.size,base+2*t);assert(g.get(arc[0]).has(arc[1]));
  }
  assert.equal(eid.size,3*g.size/2);validate(g,arc);
  rows.push({label,r,t,n:g.size,edges:eid.size,ones:1,turns,distinct:crossed.size,
   block:block.size,sent:sent.size,outBlock:outBlock.size,areas:[...touched].sort().join("/"),...measure(g,arc,r)});
 }
 const {s}=scramble(g,arc,rng(17381));
 for(let k=t;k>0;k--){
  s.arc=undo(s.g,s.arc,s.allocate,fixed);
  assert.equal(s.g.size,base+2*(k-1));
  assert(s.g.get(s.arc[0]).has(s.arc[1]));
 }
 validate(s.g,s.arc);const initial=seed(pre);
 assert(iso(initial.g,initialArc,s.g,s.arc));
 return rows;
}
function frozen(g,arc){
 const initial=arc.join("/");
 for(let i=1;i<=g.size*3;i++){
  const [u,v]=arc;arc=[v,route(g,u,v)];
  if(arc.join("/")===initial)return i;
 }
 throw Error("expected a permutation");
}
const tests=[["K4",null,false],["C",2,false],["D",3,false],["mirror",2,true],["bridge",2,false]];
if(require.main===module){
 const rows=tests.flatMap(a=>run(...a));
 for(const label of ["C","D"])for(const r of rows.filter(x=>x.label===label&&x.r)){
  assert.equal(r.turns,0);assert.equal(r.distA,r.r+1);
  assert.equal(r.block,2**(r.r+1));assert.equal(r.distinct,r.block+Number(r.r>1));
  assert.equal(r.sent,r.block);assert.equal(r.outBlock,r.block);
 }
 for(const r of rows.filter(x=>x.label==="bridge")){
  assert.equal(r.turns,r.t);assert.equal(r.sent,Number(r.t>0));
 }
 save("long.csv",rows.filter(x=>x.label!=="bridge"));
 save("bridge.csv",rows.filter(x=>x.label==="bridge"));
 for(const row of rows.filter(x=>x.r===12))console.log(row);
 const p=seed(2);console.log("fixed graph period",frozen(p.g,p.arc));
}
module.exports={save,validate,scramble,iso,shuffle,frozen};
