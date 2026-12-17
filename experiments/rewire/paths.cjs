"use strict";
const {Net,check,csv}=require("./engine.cjs");
const {graph,ring}=require("../branches/graph.cjs");
const {metric}=require("./scale.cjs");
const fs=require("node:fs"),path=require("node:path");
function dist(g,v){
 const q=[v],r=g.map(()=>-1);r[v]=0;
 for(let h=0;h<q.length;h++)for(const u of g[q[h]])if(r[u]<0){
  r[u]=r[q[h]]+1;q.push(u);
 }
 return r;
}
function tree(lengths){
 const e=[[0,1]],arms=[],edges=[],at=[];
 let n=2;
 lengths.forEach((len,k)=>{
  const arm=[k>>1];
  for(let i=1;i<=len;i++){
   e.push([arm[i-1],n]);arm.push(n);at[n]="ABCD"[k];n++;
  }
  arms.push(arm);edges.push(n-1);
 });
 return {arms,at,ends:edges,g:graph(n,e)};
}
function shape(g){
 const centers=g.map((adj,i)=>adj.length===3?i:-1).filter(i=>i>=0);
 check(centers.length===2&&g[centers[0]].includes(centers[1]));
 return centers.map(v=>g[v].filter(i=>!centers.includes(i)).map(first=>{
  let p=v,x=first,d=1;
  while(g[x].length===2){const y=g[x].find(w=>w!==p);p=x;x=y;d++}
  return d;
 }).sort((a,b)=>a-b).join("/")).sort().join("|");
}
function hCase(equal,a,b,delta,fixed=false){
 const {arms,at,ends,g}=tree(equal?[96,96,96,96]:[96,112,128,152]);
 const input=(k,t)=>[arms[k][t],arms[k][t-1]];
 const x=new Net(g,[input(a,12),input(b,12+delta)]);
 const init=x.fingerprint();
 let count=0,last=0;
 for(let t=1;t<=72;t++)if(x.step(fixed)){count++;last=t}
 const end=x.graph(),before=shape(g),after=shape(end);
 const result={equal:+equal,armA:"AB"[a],armB:"ABCD"[b],delta,fixed:+fixed,
   changes:count,last,out:x.pulses().map(([v])=>at[v]).sort().join(""),
   before,after,nonisomorphic:+(before!==after)};
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  const pair="ABCD"[i]+"ABCD"[j];
  result[pair]=dist(end,ends[i])[ends[j]];
  result["delta"+pair]=result[pair]-dist(g,ends[i])[ends[j]];
 }
 for(let t=0;t<72;t++)x.back(fixed);
 check(x.fingerprint()===init);
 return result;
}
function H(){
 const rows=[];
 for(const eq of [false,true])for(const a of [0,1])for(const b of [2,3])
 for(let delta=-4;delta<=4;delta++)for(const fixed of [false,true])
  rows.push(hCase(eq,a,b,delta,fixed));
 return rows;
}
function same(g,h){return g.every((a,i)=>a.length===h[i].length&&a.every(v=>h[i].includes(v)))}
function ladder(L){
 const g=ring(L,true),start=[[0,1],[L,L+1]],p=[L-6,L-5];
 const full=new Net(g,[...start,p]),writer=new Net(g,start),single=new Net(g,[p]),fixed=new Net(g,[...start,p]);
 const base=g.map((_,i)=>dist(g,i));
 const records=[];
 let changes=0,probeSame=true,writerSame=true,soloStatic=true;
 for(let t=0;t<=2*L;t++){
  if(t){
   changes+=full.step();writer.step();single.step();fixed.step(true);
  }
  const h=full.graph();
  const select=net=>net.pulses().filter(([u])=>u%L===(L+t-6)%L);
  const side=net=>{
   const s=select(net);return s.length===1?Math.floor(s[0][0]/L):-1;
  };
  probeSame=probeSame&&same(h,writer.graph());
  writerSame=writerSame&&writer.pulses().every(([u,v])=>full.pulses().some(([a,b])=>u===a&&v===b));
  soloStatic=soloStatic&&same(g,single.graph());
  const m=metric(full,g);
  let changed=0,smaller=0,larger=0;
  h.forEach((_,i)=>{
   const d=dist(h,i);
   for(let j=0;j<i;j++){
    const diff=d[j]-base[i][j];changed+=diff!==0;smaller+=diff<0;larger+=diff>0;
   }
  });
  records.push({L,t,changes,probeSide:side(full),fixedSide:side(fixed),aloneSide:side(single),
   noBackAction:+probeSame,writersMatch:+writerSame,soloStatic:+soloStatic,
   sameGraph:+same(g,h),changed,smaller,larger,mean:m.mean,diameter:m.diameter,bipartite:m.bipartite});
 }
 return records;
}
if(require.main===module){
 const h=H(),b=[15,16,31,32,63,64].flatMap(ladder);
 for(const [name,r] of [["arms",h],["ladder",b]])fs.writeFileSync(path.join(__dirname,name+".csv"),csv(r));
 console.log(csv(h.filter(r=>!r.fixed&&!r.equal&&r.armA==="A"&&r.armB==="C")));
 console.log(csv(b.filter(r=>[1,8,r.L,2*r.L].includes(r.t))));
}
module.exports={H,ladder,tree,shape,dist,same};
