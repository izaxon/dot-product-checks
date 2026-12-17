"use strict";
const {seed,blank,advance,draw,checkUndo,V,validate,rng,measure}=require("./law.cjs");
const {trace,save,start,cases}=require("./run.cjs");
const assert=require("node:assert/strict");
const g=seed("K4");
function perm(a){return !a.length?[[]]:a.flatMap(v=>perm(a.filter(i=>i!==v)).map(p=>[v,...p]))}
const permutations=perm([0,1,2,3]).map(a=>Array.from(g.link,(q,p)=>{
 const u=a[V(p)],v=a[V(q)];
 return 3*u+Number(v>u?-1:0)+v;
}));
const classes=new Map();
for(let m=0;m<4096;m++){
 let min=4096;
 for(const f of permutations){
  let y=0;
  for(let i=0;i<12;i++)if(m&(1<<i))y|=1<<f[i];
  min=Math.min(min,y);
 }
 classes.set(min,(classes.get(min)||0)+1);
}
// Arbitrary vertex permutation and reversal of the three slots at every node.
function symmetry(g,random){
 const h=blank(g.n),a=draw(g.n,g.n,random);
 const f=p=>3*a[V(p)]+2-p%3;
 for(let p=0;p<g.link.length;p++){h.x[f(p)]=g.x[p];h.link[f(p)]=f(g.link[p])}
 const left=advance(g),right=advance(h);
 for(let v=0;v<g.n;v++)assert.equal(left.split[v],right.split[a[v]]);
 const map=new Int32Array(left.out.n);
 for(let p=0;p<g.link.length;p++)map[V(left.map[p])]=V(right.map[f(p)]);
 assert.equal(new Set(map).size,left.out.n);
 for(let p=0;p<left.out.link.length;p++){
  const u=map[V(p)],v=map[V(left.out.link[p])];
  assert([0,1,2].some(k=>V(right.out.link[3*u+k])===v&&right.out.x[3*u+k]===left.out.x[p]));
 }
}
const orbits=[];
for(const [mask,weight] of classes){
 for(let p=0;p<12;p++)g.x[p]=(mask>>p)&1;
 symmetry(g,rng(888+mask));
 const {rows}=trace(g,6);
 const {n,signals,reached,unsplit,first}=rows.at(-1);
 orbits.push({mask,weight,k:rows[0].signals,n,signals,reached,unsplit,first,series:rows.map(r=>r.n).join("/")});
}
save("orbits",orbits);
let count=0;
for(const c of cases.slice(0,6)){
 let s=start(c),external=null;
 for(let t=0;t<9;t++){
  if(t<6)symmetry(s,rng(111+t));
  const r=advance(s),next=new Uint8Array(3*r.out.n);
  for(let p=0;p<s.link.length;p++){
   if(external&&external[p]&&s.x[p]){count++;assert.equal(r.out.x[r.map[p]],1)}
   next[r.map[p]]=1;
  }
  s=r.out;external=next;
 }
}
console.log("orbits",classes.size,"external ones checked",count);
let full=seed("K4");const rows=[];
for(let t=1;t<=9;t++){
 full=advance(full,{randomCount:full.n,random:rng(333+t)}).out;
 assert.equal(full.n,4*3**t);
 if(t>=5)for(let rep=0;rep<2;rep++)rows.push({t,rep,...measure(full,rng(400000+100*rep+t))});
}
save("uniform",rows);
