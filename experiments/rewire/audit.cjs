"use strict";
const {Net,check}=require("./engine.cjs");
const {graph,prepare,key,ring}=require("../branches/graph.cjs");
const {build,launch,rng,metric}=require("./scale.cjs");
const {same,dist}=require("./paths.cjs");
// Different representation. Enumerate the unlit central edges in the old
// adjacency lists and then use the exact 25C code on the resulting graph.
function ref(g,x){
 const arrivals=g.map(()=>[]);
 for(const [u,v] of x)arrivals[v].push(u);
 const can=(v,w)=>g[v].length===3&&arrivals[v].length===1&&arrivals[v][0]!==w&&
   g[v].every(z=>z===w||!arrivals[z].length);
 const h=g.map(a=>[...a]);
 const set=(u,v,w)=>{h[u][h[u].indexOf(v)]=w};
 let count=0;
 for(let v=0;v<g.length;v++)for(const w of g[v])if(w>v&&can(v,w)&&can(w,v)){
  const a=g[v].find(z=>z!==w&&z!==arrivals[v][0]);
  const b=g[w].find(z=>z!==v&&z!==arrivals[w][0]);
  if(a===b||g[v].includes(b)||g[w].includes(a))continue;
  set(a,v,w);set(b,w,v);set(v,a,b);set(w,b,a);count++;
 }
 return {h,y:prepare(h).step(x),count};
}
function rename(g,p,seed){
 const rand=rng(seed),map=g.map((_,i)=>i);
 for(let j=g.length-1;j>0;j--){
  const i=Math.floor(rand()*(j+1));[map[i],map[j]]=[map[j],map[i]];
 }
 const h=g.map(()=>[]);
 g.forEach((a,i)=>h[map[i]]=a.map(j=>map[j]).reverse());
 return {map,other:new Net(h,p.map(([u,v])=>[map[u],map[v]]))};
}
function validate(g,p,ticks,seed){
 const n=new Net(g,p),{map,other}=rename(g,p,seed),before=n.fingerprint();
 let peak=0;
 for(let t=0;t<ticks;t++){
  const old=n.graph(),base=ref(old,n.pulses()),count=n.step();
  peak=Math.max(peak,count);
  check(base.count===count&&same(n.graph(),base.h)&&key(n.pulses())===key(base.y),"reference");
  check(n.count()===p.length&&dist(n.graph(),0).every(d=>d>=0),"graph");
  check(other.step()===count,"map count");
  for(let i=0;i<g.length;i++){
   const vv=base.h[i];check(new Set(vv).size===g[i].length&&!vv.includes(i));
   for(const j of vv)check(other.has(map[i],map[j])&&n.has(j,i));
  }
  check(key(other.pulses())===key(base.y.map(([i,j])=>[map[i],map[j]])),"permutation");
 }
 for(let t=0;t<ticks;t++)n.back();
 check(n.fingerprint()===before,"undo");
 return peak;
}
function exact(){
 const g=graph(6,[[0,1],[0,2],[0,3],[1,4],[1,5]]);
 const arcs=g.flatMap((a,u)=>a.map(v=>[u,v]));
 for(let m=0;m<2**arcs.length;m++)validate(g,arcs.filter((e,i)=>(m>>i)&1),1,m);
 let peak=0;
 for(const f of ["ladder","brick","matching"])for(let s=250400;s<250404;s++){
  const h=build(f,64,s);peak=Math.max(peak,validate(h,launch(h,s),64,s));
 }
 const h=ring(24,true),p=[];
 for(let i=0;i<24;i+=4)p.push([i,i+1],[i+24,i+25]);
 peak=Math.max(peak,validate(h,p,32,1));check(peak>=6);
 return {allOnH:2**arcs.length,randomSteps:12*64,parallelSteps:32,peak};
}
// Exhaustive labelled ensemble. Select 9 of 15 possible undirected edges.
function ensemble(){
 const possible=[];
 for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)possible.push([i,j]);
 const graphs=[];
 for(let m=0;m<32768;m++){
  const e=possible.filter((a,i)=>m>>i&1);
  if(e.length!==9)continue;
  const g=graph(6,e);
  if(g.every(a=>a.length===3))graphs.push(g);
 }
 check(graphs.length===70);
 const id=g=>possible.reduce((k,[v,w],i)=>k+(g[v].includes(w)?1<<i:0),0);
 const index=new Map(graphs.map((g,i)=>[id(g),i]));
 const bip=graphs.map(g=>metric(new Net(g),g).bipartite);
 const rows=[];
 for(const pulses of [2,3]){
  const seen=new Set(),counts=graphs.map(()=>0);
  let forward=0,reverse=0,writes=0;
  for(let k=0;k<graphs.length;k++){
   const g=graphs[k],arcs=g.flatMap((a,u)=>a.map(v=>[u,v]));
   function visit(start,chosen){
    if(chosen.length<pulses){
     for(let j=start;j<arcs.length;j++)visit(j+1,[...chosen,arcs[j]]);
     return;
    }
    const n=new Net(g,chosen),m=n.step(),i=index.get(id(n.graph()));
    check(i!==undefined);counts[i]++;writes+=m;
    forward+=!bip[k]&&bip[i];reverse+=bip[k]&&!bip[i];
    const label=i+"|"+key(n.pulses());
    check(!seen.has(label));seen.add(label);
    n.back();check(same(n.graph(),g)&&key(n.pulses())===key(chosen));
   }
   visit(0,[]);
  }
  check(counts.every(q=>q===(pulses===2?153:816))&&forward===reverse);
  rows.push({graphs:graphs.length,pulses,states:seen.size,writes,forward,reverse,perGraph:counts[0]});
 }
 return rows;
}
if(require.main===module){
 const data={validation:exact(),ensemble:ensemble()};
 console.log(data);
 require("node:fs").writeFileSync(require("node:path").join(__dirname,"checks.json"),JSON.stringify(data,null,2)+"\n");
}
module.exports={exact,ensemble};
