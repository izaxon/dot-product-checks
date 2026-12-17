"use strict";
const {prepare,fork,cubic,check,key,ring,graph}=require("./graph.cjs");

function permutations(xs){
 if(!xs.length)return [[]];
 return xs.flatMap(a=>permutations(xs.filter(b=>b!==a)).map(t=>[a,...t]));
}
function symmetric(){
 const perm=permutations([0,1,2]);
 const act=(p,x)=>p.reduce((v,r,i)=>v|(((x>>i)&1)<<r),0);
 let count=0,good=[];
 for(const a of perm)for(const b of perm){
  const f=[0,1<<a[0],1<<a[1],7^(1<<b[2]),1<<a[2],7^(1<<b[1]),7^(1<<b[0]),7];
  count++;
  if(perm.every(p=>f.every((y,x)=>f[act(p,x)]===act(p,y))))good.push(f);
 }
 check(good.length===1&&good[0].every((y,x)=>x===y));
 return {count,good};
}
function rename(g){
 // A permutation generated without changing graph dynamics.
 let seed=25403;
 const p=g.map((_,i)=>i);
 for(let i=p.length-1;i>0;i--){
  seed=(Math.imul(1664525,seed)+1013904223)>>>0;
  let j=seed%(i+1);[p[i],p[j]]=[p[j],p[i]];
 }
 const h=g.map(()=>[]);
 g.forEach((adj,i)=>h[p[i]]=adj.map(x=>p[x]).reverse());
 return {m:prepare(h),map:x=>x.map(([u,v])=>[p[u],p[v]])};
}
function validation(g){
 const a=prepare(g),b=rename(g),c=prepare(g.map(adj=>adj.slice().reverse()));
 return x=>{
  const y=a.step(x);
  check(new Set(y.map(e=>e.join(":"))).size===x.length,"count");
  check(key(a.back(y))===key(x),"inverse");
  check(key(b.m.step(b.map(x)))===key(b.map(y)),"relabel");
  check(key(c.step(x))===key(y),"order");
  return y;
 };
}
function small(){
 const K4=graph(4,[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]);
 const cases={Y:fork(2).g,ring5:ring(5),K4,diamond:graph(4,[[0,1],[1,2],[2,3],[3,0],[1,3]])};
 const counts={};
 for(const [name,g] of Object.entries(cases)){
  const step=validation(g),arcs=g.flatMap((adj,u)=>adj.map(v=>[u,v]));
  counts[name]=2**arcs.length;
  for(let k=0;k<counts[name];k++)step(arcs.filter((e,i)=>(k>>i)&1));
 }
 for(const g of Object.values(cubic())){
  const step=validation(g);
  for(let u=0;u<g.length;u++)for(const v of g[u])step([[u,v]]);
 }
 return counts;
}
// 25B B2 reference in 1D integer coordinates. The graph code never sees them.
function b2(x){
 const y=x.map(([p,d])=>[p+d,d]),n=new Set(y.map(e=>e[0]));
 return y.map(([p,d])=>[p,n.has(p+1)!==n.has(p-1)&&!n.has(p-2)&&!n.has(p+2)?-d:d]);
}
function reference(ladder){
 const g=ring(320,ladder),step=validation(g),wrap=p=>(p+320)%320;
 const embed=x=>x.map(([p,d])=>[wrap(p),wrap(p+d)]);
 let comparisons=0;
 for(const direction of [-1,1])for(const t of [64,65])for(const side of [1,-1,0]){
  let x=[[-3,1],[0,1],[4,direction]],y=embed(x);
  for(let k=0;k<t+64;k++){
   if(k===t&&side){
    const probe=[-24*side,side];x.push(probe);y.push(...embed([probe]));
   }
   x=b2(x);y=step(y);comparisons++;
   check(key(embed(x))===key(y),"B2 trace");
  }
 }
 return comparisons;
}
function junction(){
 const {g,into}=fork(),step=validation(g);
 let comparisons=0;
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a!==b)for(let d=-6;d<=6;d++){
  let x=[into(a,12),into(b,12+d)];
  for(let t=0;t<36;t++){x=step(x);comparisons++}
 }
 return comparisons;
}
function test(){
 return {symmetric:symmetric(),states:small(),ringSteps:reference(false),
         ladderSteps:reference(true),junctionSteps:junction()};
}
if(require.main===module)console.log(JSON.stringify(test(),null,2));
module.exports={test};
