"use strict";
// A port is a half-edge. Ports 3v..3v+2 belong to v. link[p] is the
// opposite port, x[p] is the bit sent from p. Numbering has no physical role.
const {strict:assert}=require("node:assert");
const {rng}=require("../rewire/scale.cjs");
const V=p=>Math.floor(p/3);
function blank(n){return {n,link:new Int32Array(3*n).fill(-1),x:new Uint8Array(3*n)}}
function join(g,p,q){g.link[p]=q;g.link[q]=p}
function seed(type,pulses=[]){
 const n={K4:4,K33:6,cube:8}[type],g=blank(n),d=new Uint8Array(n);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const diff=i^j;
  if(type==="K4"||(type==="K33"?i<3&&j>=3:(diff&(diff-1))===0))
   join(g,3*i+d[i]++,3*j+d[j]++);
 }
 for(const [u,v] of pulses){
  const k=[0,1,2].find(i=>V(g.link[3*u+i])===v);
  assert(k!==undefined);g.x[3*u+k]=1;
 }
 return g;
}
function draw(n,k,r){
 const v=Int32Array.from({length:n},(_,i)=>i);
 for(let i=0;i<k;i++){const j=i+Math.floor((n-i)*r());[v[i],v[j]]=[v[j],v[i]]}
 return v.subarray(0,k);
}
function advance(g,{randomCount=null,random,quiet=false}={}){
 const {n,link,x}=g,first=new Int32Array(n+1),split=new Uint8Array(n);
 const histogram=[0,0,0,0];
 if(randomCount!==null)for(const i of draw(n,randomCount,random))split[i]=1;
 for(let v=0;v<n;v++){
  const i=3*v,h=x[link[i]]+x[link[i+1]]+x[link[i+2]];
  histogram[h]++;
  if(randomCount===null)split[v]=+(h>0);
  first[v+1]=first[v]+1+2*split[v];
 }
 const out=blank(first[n]),map=new Int32Array(3*n);
 for(let v=0;v<n;v++)for(let i=0;i<3;i++){
  const p=3*v+i;
  if(!split[v]){map[p]=3*first[v]+i;continue}
  const q=3*(first[v]+i);
  map[p]=q;
  join(out,q+1,3*(first[v]+(i+1)%3)+2);
  out.x[q+1]=out.x[q+2]=x[link[p]];
  if(!quiet)out.x[q]=x[link[3*v+(i+1)%3]]^x[link[3*v+(i+2)%3]];
 }
 for(let p=0;p<3*n;p++)out.link[map[p]]=map[link[p]];
 return {out,first,split,map,histogram};
}
function adjacent(g,u,v){
 for(let p=3*u;p<3*u+3;p++)if(V(g.link[p])===v)return true;
 return false;
}
function triangles(g,litOnly=false){
 const list=[];
 for(let i=0;i<g.n;i++)for(let j=0;j<3;j++){
  const p=3*i+j,q=3*i+(j+1)%3,u=V(g.link[p]),v=V(g.link[q]);
  if(u<=i||v<=i)continue;
  for(let k=3*u;k<3*u+3;k++)if(V(g.link[k])===v){
   if(!litOnly||g.x[p]||g.x[q]||g.x[k]||g.x[g.link[p]]||g.x[g.link[q]]||g.x[g.link[k]])
    list.push([i,u,v]);
  }
 }
 return list;
}
// Input to undo is ONLY the current graph with bits. Domain is the image
// of one forward step. The two maps expose the quotient for test comparisons.
function undo(g){
 const tri=triangles(g,true),group=new Int32Array(g.n).fill(-1);
 let n=0;
 for(const t of tri){
  for(const u of t){assert.equal(group[u],-1);group[u]=n}
  n++;
 }
 for(let v=0;v<g.n;v++)if(group[v]<0)group[v]=n++;
 const old=blank(n),port=new Int32Array(3*g.n).fill(-1),degree=new Uint8Array(n);
 for(let v=0;v<g.n;v++)for(let p=3*v;p<3*v+3;p++){
  const a=group[v];
  if(a!==group[V(g.link[p])])port[p]=3*a+degree[a]++;
 }
 for(let p=0;p<port.length;p++)if(port[p]>=0)old.link[port[p]]=port[g.link[p]];
 for(const t of tri)for(const v of t){
  let incoming=-1,external=-1;
  for(let p=3*v;p<3*v+3;p++){
   if(port[p]>=0)external=p;
   else{if(incoming>=0)assert.equal(g.x[p],incoming);incoming=g.x[p]}
  }
  assert(external>=0&&incoming>=0);
  old.x[old.link[port[external]]]=incoming;
 }
 for(const d of degree)assert.equal(d,3);
 return {old,group,port};
}
function checkUndo(g,r){
 const {old,port}=undo(r.out);assert.equal(old.n,g.n);
 const seen=new Set();
 for(let i=0;i<g.n;i++){
  const v=V(port[r.map[3*i]]);
  assert(!seen.has(v));seen.add(v);
  for(let j=0;j<3;j++){
   const p=3*i+j,q=port[r.map[p]];
   assert.equal(V(q),v);assert.equal(old.x[q],g.x[p]);
   assert.equal(old.link[q],port[r.map[g.link[p]]]);
  }
 }
}
function validate(g){
 for(let v=0;v<g.n;v++){
  const a=new Set([v]);
  for(let p=3*v;p<3*v+3;p++){
   const q=g.link[p];assert.equal(g.link[q],p);a.add(V(q));
  }
  assert.equal(a.size,4);
 }
}
function measure(g,random){
 const n=g.n,t=triangles(g),on=new Uint8Array(n);
 for(const a of t)for(const v of a)on[v]=1;
 const centers=draw(n,Math.min(n,64),random);
 const q=new Int32Array(n),d=new Int32Array(n),bins=new Int32Array(n);
 let distance=0;
 for(const u of centers){
  d.fill(-1);d[u]=0;q[0]=u;let tail=1;
  for(let j=0;j<tail;j++){
   const a=q[j],s=d[a];bins[s]++;distance+=s;
   for(let p=3*a;p<3*a+3;p++){
    const b=V(g.link[p]);if(d[b]===-1){d[b]=s+1;q[tail++]=b}
   }
  }
  assert.equal(tail,n);
 }
 const row={n,mean:distance/centers.length/(n-1),triangles:t.length,coverage:on.reduce((a,b)=>a+b,0)/n};
 for(const radius of [2,4,8,16,32])row["b"+radius]=bins.subarray(0,radius+1).reduce((a,b)=>a+b,0)/centers.length;
 return row;
}
module.exports={V,seed,blank,join,advance,draw,triangles,undo,checkUndo,validate,measure,rng};
