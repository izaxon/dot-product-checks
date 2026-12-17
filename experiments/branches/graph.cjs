"use strict";
// A state is a set of occupied outgoing arcs [here, next].
// Numeric labels only serve as array addresses and for comparing sets.
function check(ok,msg="check failed"){if(!ok) throw Error(msg)}
function key(x){return x.map(([u,v])=>u+":"+v).sort().join(",")}
function graph(n,edges){
 const g=Array.from({length:n},()=>[]);
 for(const [u,v] of edges){
  check(u!==v&&!g[u].includes(v),"not a simple graph");
  g[u].push(v);g[v].push(u);
 }
 return g;
}
function prepare(g,{cycles=true,flags=true}={}){
 const two=g.map((adj,v)=>Array.from(new Set(adj.flatMap(u=>g[u])))
                     .filter(x=>x!==v&&!adj.includes(x)));
 const squares=g.map((adj,v)=>new Map(adj.map(u=>{
  let count=0;
  if(cycles)for(const x of g[u])if(x!==v)
   for(const y of g[x])if(y!==u&&adj.includes(y))count++;
  return [u,count];
 })));
 function exchange(incoming){
  const occupied=new Set(incoming.map(a=>a[0]));
  const paired=new Map();
  for(const v of occupied){
   const active=flags&&!two[v].some(w=>occupied.has(w));
   const bins=new Map(),route=new Map();
   for(const u of g[v]){
    const signature=2*squares[v].get(u)+Number(active&&occupied.has(u));
    if(!bins.has(signature))bins.set(signature,[]);
    bins.get(signature).push(u);
   }
   for(const group of bins.values())if(group.length===2){
    const [a,b]=group;route.set(a,b);route.set(b,a);
   }
   paired.set(v,route);
  }
  return incoming.map(([v,u])=>[v,paired.get(v).get(u)??u]);
 }
 const reverse=x=>x.map(([u,v])=>[v,u]);
 const step=x=>exchange(reverse(x));
 const back=x=>reverse(exchange(x));
 function run(x,t){
  for(let i=0;i<t;i++) x=step(x);
  return x;
 }
 return {step,back,run,squares};
}
function ring(n,ladder=false){
 const e=[];
 for(let i=0;i<n;i++){
  const j=(i+1)%n;e.push([i,j]);
  if(ladder)e.push([i+n,j+n],[i,i+n]);
 }
 return graph(ladder?2*n:n,e);
}
function fork(len=96){
 const id=(a,d)=>d?1+a*len+d-1:0;
 const depth=i=>i?1+(i-1)%len:0;
 const arm=i=>i?Math.floor((i-1)/len):-1;
 const into=(a,d)=>[id(a,d),id(a,d-1)];
 const edges=[];
 for(let a=0;a<3;a++)for(let d=1;d<=len;d++)edges.push(into(a,d));
 const show=([u,v])=>u?"ABC"[arm(u)]+depth(u)+(depth(v)>depth(u)?"+":"-"):"O"+"ABC"[arm(v)];
 const label=x=>x.map(show).sort().join(" ");
 return {g:graph(3*len+1,edges),id,depth,arm,into,show,label};
}
function cubic(){
 const cube=[],k33=[],p=[];
 for(let i=0;i<8;i++)for(const d of [1,2,4])if(!(i&d))cube.push([i,i+d]);
 for(let i=0;i<3;i++)for(let j=3;j<6;j++)k33.push([i,j]);
 for(let i=0;i<5;i++)p.push([i,(i+1)%5],[5+i,5+(i+2)%5],[i,i+5]);
 return {cube:graph(8,cube),K33:graph(6,k33),Petersen:graph(10,p),ladder:ring(320,true)};
}
module.exports={graph,prepare,ring,fork,cubic,key,check};
