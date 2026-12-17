"use strict";
const {graph,state,seed,step,route,undo,edgesOf,triangles}=require("./law.cjs");
const {save,validate,scramble,iso,shuffle,frozen}=require("./run.cjs");
const {rng}=require("../rewire/scale.cjs");
const assert=require("node:assert/strict");
// Choose all remaining neighbors of the first vertex with free slots.
// Each labelled edge set is generated only once.
function enumerate(n){
 const d=Array(n).fill(3),edges=[],labelled=new Map(),index=Array.from({length:n},()=>[]);
 let j=0;
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)index[a][b]=index[b][a]=2**(j++);
 const encode=e=>e.reduce((s,[u,v])=>s+index[u][v],0);
 function visit(i,lo){
  while(i<n&&!d[i]){i++;lo=i+1}
  if(i===n){
   const g=graph(edges),seen=new Set([0]);
   for(const v of seen)for(const u of g.get(v))seen.add(u);
   if(seen.size===n){const id=encode(edges);assert(!labelled.has(id));labelled.set(id,edges.slice())}
   return;
  }
  for(let k=lo;k<n;k++)if(d[k]){
   d[i]--;d[k]--;edges.push([i,k]);visit(i,k+1);edges.pop();d[k]++;d[i]++;
  }
 }
 visit(0,1);
 const result=[];
 while(labelled.size){
  const e=labelled.values().next().value,p=[],before=labelled.size;
  function permute(){
   if(p.length===n){
    const id=e.reduce((s,[i,k])=>s+index[p[i]][p[k]],0);labelled.delete(id);return;
   }
   for(let i=0;i<n;i++)if(!p.includes(i)){p.push(i);permute();p.pop()}
  }
  permute();result.push({e,weight:before-labelled.size});
 }
 return result;
}
// Reference: build an entirely new edge list, use pair counts in
// neighborhoods rather than the triangle finder, and compare old/new arcs.
function reference(g,[u,v],first){
 const all=edgesOf(g),a=[...g.get(v)].reverse();
 function count(x){let c=0;for(const y of g.get(x))for(const z of g.get(y))c+=g.get(x).has(z);return c/2}
 const inner=a.filter(w=>a.some(x=>g.get(w).has(x)));
 let pair;
 if(count(v)===1){
  const tagged=inner.filter(w=>count([...g.get(w)].find(x=>x!==v&&!inner.includes(x)))>0);
  pair=tagged.length===1?[tagged[0],a.find(x=>!inner.includes(x))]:tagged;
 }else pair=a.filter(w=>count(w)>0);
 const target=pair.length===2&&pair.includes(u)?pair.find(x=>x!==u):u;
 const child=w=>first+2-a.indexOf(w);
 const output=all.map(([x,y])=>[x===v?child(y):x,y===v?child(x):y]);
 for(let i=0;i<3;i++)output.push([first+i,first+(i+1)%3]);
 return {h:graph(output),out:[child(target),target]};
}
function test(label,edges,arc,kind){
 const s=state(edges,arc),g=s.g,origin=new Map(Array.from(g.keys(),v=>[v,v])),seen=new Set();
 const period=frozen(g,arc),random=rng(3119+127*arc[0]+arc[1]);
 const {s:z,f}=scramble(g,arc,random);
 let firstTurn=0,turns=0;
 const pre=state(edges,arc);
 for(let t=1;t<=128;t++){
  const [u,v]=s.arc;seen.add(origin.get(v));
  const ref=t<=12?reference(g,s.arc,Math.max(...g.keys())+1):null;
  const r=step(g,s.arc,s.allocate),b=step(z.g,z.arc,z.allocate);
  if(ref){
   assert.deepEqual(r.arc,ref.out);assert.deepEqual(g,ref.h);
  }
  for(const [w,i] of r.children){
   origin.set(i,origin.get(v));f.set(i,b.children.get(f.get(w)));
  }
  f.delete(v);origin.delete(v);
  assert.deepEqual(r.arc.map(i=>f.get(i)),b.arc);
  s.arc=r.arc;z.arc=b.arc;
  if(r.turn){turns++;if(!firstTurn)firstTurn=t}
 }
 for(const [v,a] of g)assert.deepEqual(new Set([...a].map(w=>f.get(w))),z.g.get(f.get(v)));
 validate(s.g,s.arc);validate(z.g,z.arc);
 for(let t=0;t<128;t++)z.arc=undo(z.g,z.arc,z.allocate);
 assert(iso(pre.g,pre.arc,z.g,z.arc));
 return {label,kind,from:arc[0],to:arc[1],turns,firstTurn,areas:seen.size,all:+(seen.size===pre.g.size),period};
}
const rows=[],catalog=[];
for(const n of [4,6,8]){
 const classes=enumerate(n);
 for(const [i,{e,weight}] of classes.entries()){
  const label=n+"-"+(i+1),g=graph(e),tri=[...g.keys()].reduce((s,v)=>s+triangles(g,v).length,0)/3;
  const group=[];
  for(const [u,v] of e)for(const arc of [[u,v],[v,u]]){
   const kind=[...g.get(u)].some(w=>g.get(v).has(w))?"triangle":"other";
   const row=test(label,e,arc,kind);group.push(row);rows.push(row);
  }
  catalog.push({label,n,weight,edges:e.map(a=>a.join("-")).join("/"),triangles:tri,
   arcs:group.length,noTurn:group.filter(x=>!x.turns).length,all:group.filter(x=>x.all).length});
 }
}
save("catalog.csv",catalog);save("small.csv",rows);console.table(catalog);
const prism=seed(2),sp=[];
for(const [u,v] of edgesOf(prism.g))for(const arc of [[u,v],[v,u]]){
 const kind=[...prism.g.get(u)].some(w=>prism.g.get(v).has(w))?"triangle":"other";
 sp.push(test("prism",edgesOf(prism.g),arc,kind));
}
save("prism.csv",sp);
console.table(sp);
