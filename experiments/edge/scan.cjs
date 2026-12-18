"use strict";
const {rng}=require("../rewire/scale.cjs");
const {seeds}=require("../self/graph.cjs");
const {validate,save}=require("./run.cjs");
const {join,adjacent,deg,read,match,apply}=require("./law.cjs");
const assert=require("node:assert/strict");
// Recognize a component using active degrees. Removing the short and
// long branches must leave a connected degree-two core. Neither arc
// between two motifs may have zero ordinary vertices.
function identify(g,component){
 const forks=component.filter(u=>deg(g,u)===3);
 const heads=forks.map(h=>read(g,h)).filter(Boolean);
 if(heads.length!==forks.length/2||!heads.length||heads.length>2)return;
 const used=new Set(),core=new Set(component);
 for(const a of heads){
  for(const z of [a.t,a.h,a.p,a.q,a.b]){
   if(used.has(z))return;
   used.add(z);
  }
  for(const z of [a.p,a.q,a.b])core.delete(z);
  if(deg(g,a.r)!==2||deg(g,a.f)!==2)return;
 }
 if(core.size<4)return;
 const [a,b]=heads;
 const ring=[a.t];let u=a.t,v=a.h;
 while(v!==a.t){
  if(ring.includes(v)||!core.has(v))return;
  ring.push(v);
  const links=adjacent(g,v).filter(w=>core.has(w));
  if(links.length!==2)return;
  [u,v]=[v,links.find(w=>w!==u)];
 }
 if(ring.length!==core.size)return;
 if(!b)return {kind:"solo",m:ring.length,k:0,heads};
 const i=ring.indexOf(b.h);
 const kind=ring[(i+1)%ring.length]===b.t?"opposite":"same";
 return {kind,m:ring.length,k:kind==="opposite"?i-2:0,heads};
}
function verify(g,pattern,rounds=4){
 const {kind,m,k,heads}=pattern,h0=heads[0].h;
 let h=h0,j=heads[1]?.h,fresh=g.size,steps=0;
 const marks=[],limit=kind==="same"?32:8000;
 for(let t=0;t<limit;t++){
  const a=match(g,h),b=kind==="solo"?null:match(g,j);
  if(kind==="same"){
   if(!a&&!b)break;
   const move=a&&b?(t%2?a:b):(a||b);
   assert(!move.d);
   apply(g,move,()=>fresh++);
   if(move.a.h===h)h=move.a.f;else j=move.a.f;
   steps++;continue;
  }
  assert(a);
  if(kind==="solo"){
   assert(!a.d);
   apply(g,a,()=>fresh++);h=a.a.f;steps++;
   if(h===h0){
    marks.push(steps);
    assert.equal(steps,(m+2)*(2**marks.length-1));
    if(marks.length===rounds)break;
   }
  }else{
   assert(b&&!!a.d===!!b.d);
   if(a.d){
    apply(g,a,()=>fresh++);h=a.a.t;j=a.d.t;
    marks.push(steps);assert.equal(steps,k+(m-4+k)*(2**(marks.length-1)-1));
    if(marks.length===7)break;
   }else{
    const e=steps%2?a:b;
    apply(g,e,()=>fresh++);steps++;
    if(e.a.h===h)h=e.a.f;else j=e.a.f;
   }
  }
 }
 if(kind!=="same")assert.equal(marks.length,kind==="solo"?rounds:7);
 validate(g);return marks.join("/");
}
function scan(graph){
 const n=48,{edges}=seeds(n,4000000+graph),r=rng(5000000+graph);
 const on=new Uint8Array(edges.length),nb=new Uint8Array(n*3);
 const d=new Uint8Array(n),seen=new Uint8Array(n),queue=new Uint8Array(n);
 const rows=[];
 for(let trial=1;trial<=2048;trial++){
  d.fill(0);seen.fill(0);
  for(let i=0;i<edges.length;i++){
   on[i]=+(r()<.5);if(!on[i])continue;
   const [u,v]=edges[i];nb[3*u+d[u]++]=v;nb[3*v+d[v]++]=u;
  }
  for(let root=0;root<n;root++){
   if(seen[root]||d[root]!==3)continue;
   let end=1,forks=0,leaves=0;
   queue[0]=root;seen[root]=1;
   for(let p=0;p<end;p++){
    const u=queue[p];forks+=+(d[u]===3);leaves+=+(d[u]===1);
    for(let i=0;i<d[u];i++){
     const w=nb[3*u+i];
     if(!seen[w]){seen[w]=1;queue[end++]=w}
    }
   }
   if((forks!==2&&forks!==4)||leaves!==forks||end<(forks===2?7:12))continue;
   // Cheap necessary condition: a short leaf next to a fork whose
   // other neighbors are a fork and an ordinary node.
   let candidates=0;
   for(let i=0;i<end;i++){
    const u=queue[i];if(d[u]!==3)continue;
    const mask=(1<<d[nb[3*u]])|(1<<d[nb[3*u+1]])|(1<<d[nb[3*u+2]]);
    if(mask===14)candidates++;
   }
   if(candidates!==forks/2)continue;
   const g=new Map(Array.from({length:n},(_,i)=>[i,new Map()]));
   edges.forEach(([a,b],i)=>join(g,a,b,on[i]));
   const pattern=identify(g,Array.from(queue.slice(0,end)));
   if(!pattern)continue;
   const {kind,m,k,heads}=pattern;
   rows.push({graph,trial,root,kind,m,k,head:heads[0].h,marks:verify(g,pattern)});
  }
 }
 return rows;
}
if(require.main===module){
 const rows=[];
 for(let i=1;i<=512;i++){
  rows.push(...scan(i));
  if(i%128===0)console.log(i,rows.length);
 }
 save("search",rows);
 for(const kind of ["solo","opposite","same"]){
  const rr=rows.filter(q=>q.kind===kind);
  console.log(kind,rr.length,new Set(rr.map(q=>q.graph+"/"+q.trial)).size,new Set(rr.map(q=>q.graph)).size,rr.slice(0,2));
 }
}
module.exports={identify,verify,scan};
