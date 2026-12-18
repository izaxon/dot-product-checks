"use strict";
const {join,adjacent,deg,match,apply}=require("./law.cjs");
const {rng}=require("../rewire/scale.cjs");
const {seeds,shuffle}=require("../self/graph.cjs");
const {csv}=require("../rewire/engine.cjs");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
function save(file,rows){fs.writeFileSync(path.join(__dirname,file+".csv"),csv(rows))}
function validate(g){
 const seen=new Set([g.keys().next().value]);
 let lights=0,tri=0;
 for(const u of seen){
  const adj=g.get(u);
  assert.equal(adj.size,3);
  for(const [v,b] of adj){
   assert(u!==v&&(b===0||b===1)&&g.get(v).get(u)===b);
   seen.add(v);lights+=b;
   for(const w of g.get(v).keys())tri+=+adj.has(w);
  }
 }
 assert.equal(seen.size,g.size);
 return {lights:lights/2,tri:tri/6};
}
function graph(n){return new Map(Array.from({length:n},(_,i)=>[i,new Map()]))}
function prepared(m,k,seed){
 const random=rng(seed);
 for(let attempt=0;attempt<50000;attempt++){
  const g=graph(m+6);
  for(let i=0;i<m;i++)join(g,i,(i+1)%m,1);
  for(const [t,h,p] of [[0,1,m],[k+3,k+2,m+3]]){
   join(g,t,p,1);join(g,p,p+1,1);join(g,h,p+2,1);
  }
  const ends=[];
  for(const [v,nb] of g)for(let j=nb.size;j<3;j++)ends.push(v);
  shuffle(ends,random);
  let ok=true;
  for(let j=0;j<ends.length;j+=2){
   const u=ends[j],v=ends[j+1];
   if(u===v||g.get(u).has(v)||[...g.get(u).keys()].some(w=>g.get(v).has(w))){ok=false;break}
   join(g,u,v,0);
  }
  if(ok)return g;
 }
 throw Error("cannot complete");
}
function copy(g,rename=false){
 const name=id=>rename?1000000-3*id:id,h=new Map();
 for(const [i,nb] of g)h.set(name(i),new Map([...nb].map(([v,b])=>[name(v),b])));
 return h;
}
// The index of degree-three vertices can always be rebuilt. A match
// never reads the index. A two-ended collision is one eligible event.
function enabled(g,index){
 const events=[],seen=new Set();
 for(const h of index){
  const e=match(g,h);
  if(e&&!seen.has(h)){events.push(e);if(e.d)seen.add(e.d.h)}
 }
 return events;
}
function trianglesAt(g,vs){
 let count=0;const done=new Set();
 for(const u of new Set(vs)){
  for(const v of g.get(u).keys())if(!done.has(v))
   for(const w of g.get(v).keys())if(!done.has(w)&&g.get(u).has(w))count++;
  done.add(u);
 }
 return count/2;
}
function execute(g,mode,seed,heads=null,rename=false,trace=null){
 const random=rng(seed),old=g.size;
 let alloc=old;const fresh=()=>rename?1000000-3*alloc++:alloc++;
 const index=new Set([...g.keys()].filter(v=>deg(g,v)===3));
 const start=validate(g),moves=[0,0],meetings=[],ticks=[],touched=new Set(),orig=new Set(g.keys());
 assert.equal(start.tri,0);
 let idle=0,tt=0,peak=0,S=0,steps=0,initial=0,maxOptions=0;
 // An observer follows each original short leaf, including through
 // an encounter when its attachment moves to the former tail. This map never enters the update rule.
 const owners=new Map();let label=0;
 for(const v of g.keys())if(deg(g,v)===1)owners.set(v,label++);
 let ids=heads&&heads.map(h=>owners.get(match(g,h).a.b));
 const pairs=new Map();
 while(steps<4096){
  const list=enabled(g,index);
  if(!steps)initial=list.length;
  maxOptions=Math.max(maxOptions,list.length);
  if(!list.length){idle=1;break}
  if(heads)assert((list.length===2&&list.every(e=>!e.d))||(list.length===1&&list[0].d));
  const pick=mode==="random"?Math.floor(random()*list.length):0;
  let e=list[pick];
  if(heads&&!e.d&&mode!=="random"){
   const who=mode==="A"?0:mode==="B"?1:S%2;
   e=list.find(item=>owners.get(item.a.b)===ids[who]);assert(e);
  }
  const {a,d}=e,who=owners.get(a.b);
  const local=d?[a.h,a.t,a.p,a.b,d.h,d.t,d.p,d.b]:
   [a.r,a.t,a.h,a.f,a.p,a.b,...adjacent(g,a.p,0),...adjacent(g,a.f,0)];
  const before=trianglesAt(g,local);
  const size=g.size;
  if(trace)trace(g,e,steps,S);
  apply(g,e,fresh);steps++;
  if(!d){
   assert.equal(g.size,size+2);index.delete(a.t);index.add(a.f);
   local.push(rename?1000000-3*(alloc-2):alloc-2,rename?1000000-3*(alloc-1):alloc-1);
   if(heads){
    const moved=match(g,a.f);
    assert(moved&&moved.a.h===a.f&&moved.a.t===a.h&&moved.a.b===a.b);
    moves[ids.indexOf(who)]++;
   }
   if(orig.has(a.f))touched.add(a.f);
   S++;
  }else{
   const other=owners.get(d.b);
   const key=[who,other].sort((a,b)=>a-b).join("/");
   if(!pairs.has(key))pairs.set(key,[]);
   pairs.get(key).push(S);meetings.push(S);ticks.push(steps);
   if(heads)assert.deepEqual(new Set([who,other]),new Set(ids));
  }
  tt+=trianglesAt(g,local)-before;peak=Math.max(peak,tt);
  if(heads&&meetings.length===7)break;
 }
 const end=validate(g);
 assert.equal(g.size,old+2*S);assert.equal(end.lights,start.lights+S);assert.equal(end.tri,tt);
 const double=seq=>seq.length>=7&&seq[1]>seq[0]&&seq.slice(2,7).every((v,i)=>v-seq[i+1]===2*(seq[i+1]-seq[i]));
 const candidates=[...pairs.values()].filter(a=>a.length>=7).length;
 return {initial,maxOptions,steps,S,nodes:g.size,lights:end.lights,orig:touched.size,
   A:heads?moves[0]:"",B:heads?moves[1]:"",turns:meetings.length,candidates,
   hit:+(heads?double(meetings):[...pairs.values()].some(double)),idle,peak,finalTri:tt,
   marks:meetings.slice(0,7).join("/"),ticks:ticks.slice(0,7).join("/")};
}
function noise(n,edges,p,seed){
 const g=graph(n),r=rng(seed);
 for(const [v,w] of edges)join(g,v,w,+(r()<p));
 return g;
}
function main(){
 const runs=[],raw=[];
 for(const m of [6,8,12,16,24,32]){
  for(let k=1;k<m-4;k++)for(let j=0;j<2;j++){
   const seed=2600000+m*1000+k*10+j,g=prepared(m,k,seed);
   for(const mode of ["A","B","alternate","random"]){
    runs.push({m,k,seed,mode,...execute(copy(g),mode,seed+100000,[1,k+2])});
   }
  }
  console.log("prepared",m,runs.length);
 }
 save("prepared",runs);
 for(const [i,n] of [48,96,192].entries())for(let j=1;j<=64;j++){
  const seed=2518000+i*1000+j,{edges}=seeds(n,seed);
  for(const p of [0,.25,.5,.75,1]){
   const tag=seed+1000000+40000*p;
   raw.push({n,seed,p,...execute(noise(n,edges,p,tag),"random",tag+50000)});
  }
 }
 save("noise",raw);
 console.log("noise",raw.length);
}
if(require.main===module)main();
module.exports={execute,copy,prepared,noise,enabled,validate,save};
