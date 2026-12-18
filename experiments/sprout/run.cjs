"use strict";
const {join}=require("../edge/law.cjs");
const {validate}=require("../edge/run.cjs");
const {shuffle}=require("../self/graph.cjs");
const {rng}=require("../rewire/scale.cjs");
const {csv}=require("../rewire/engine.cjs");
const {index,options,step}=require("./rule.cjs");
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const name=(v,rev)=>rev?1000000-3*v:v;
function bare(m,r,seed,rev=false){
 const random=rng(seed),id=v=>name(v,rev),n=m+r;
 for(let pass=0;pass<100000;pass++){
  const g=new Map(Array.from({length:n},(_,i)=>[id(i),new Map()]));
  const stubs=[];
  for(let i=0;i<m;i++)join(g,id(i),id((i+1)%m),1);
  for(const [u,nb] of g)for(let k=nb.size;k<3;k++)stubs.push(u);
  shuffle(stubs,random);
  let ok=true;
  for(let i=0;i<stubs.length;i+=2){
   const u=stubs[i],v=stubs[i+1];
   if(u===v||g.get(u).has(v)||[...g.get(u).keys()].some(w=>g.get(v).has(w))){ok=false;break}
   join(g,u,v,0);
  }
  if(!ok)continue;
  const seen=new Set([id(0)]);
  for(const v of seen)for(const w of g.get(v).keys())seen.add(w);
  if(seen.size===n)return g;
 }
 throw Error("sampling exhausted "+seed);
}
function twice(a){
 return a.length===7&&a[1]>a[0]&&a.slice(2).every((v,i)=>v-a[i+1]===2*(a[i+1]-a[i]));
}
// A lifetime follows a short leaf with the same long arm (p,q).
// A meeting with a third pulse invalidates the run of seven.
function track(runs,e,S,T){
 if(!e.a)return;
 const {a,d}=e;
 let found;
 for(const run of runs){
  const i=run.ids.findIndex(x=>x.b===a.b);
  const j=d?run.ids.findIndex(x=>x.b===d.b):-1;
  if(!d){if(i>=0)run.moves[i]++;continue}
  if(i>=0&&j>=0)found=run;
  else if(i>=0||j>=0)runs.delete(run);
 }
 if(!d)return;
 if(!found){
  found={ids:[a,d],moves:[0,0],marks:[],global:[],ticks:[]};runs.add(found);
 }
 const w=found;
 w.marks.push([...w.moves]);w.global.push(S);w.ticks.push(T);
 if(w.marks.length>7){w.marks.shift();w.global.shift();w.ticks.shift()}
 const own=w.marks.map(([x,y])=>x+y);
 if(twice(own)&&w.moves.every((x,i)=>x>w.marks[0][i]))return w;
}
function simulate(m,r,seed,mode="full",rep=0,rev=false,inspect=null,eventSeed=seed+4000000+rep*1000000){
 const g=bare(m,r,seed,rev),I=index(g),initial=validate(g),n0=g.size;
 assert(!initial.tri&&!I.forks.size);
 assert.equal(initial.lights,m);
 const random=rng(eventSeed);
 // apply() asks for both new identifiers before inserting either.
 let alloc=g.size;
 const next=()=>name(alloc++,rev);
 let steps=0,S=0,add=0,cut=0,turn=0,fork=0,pulse=0,idle=0,hit=null;
 const runs=new Set();
 while(true){
  const {events,heads}=options(g,I,mode);
  if(!steps)assert(!heads.size);
  if(I.forks.size)fork=1;
  if(heads.size)pulse=1;
  for(const w of runs)if(w.ids.some(x=>{
   const y=heads.get(x.b);return !y||x.p!==y.p||x.q!==y.q;
  }))runs.delete(w);
  if(hit&&!runs.has(hit))hit=null;
  const end=!!hit||!events.length||steps>=2048;
  const e=end?null:events[Math.floor(random()*events.length)];
  if(inspect)inspect({g,I,events,heads,e,steps,S,turn,add,cut});
  if(end){idle=+!events.length;break}
  steps++;
  if(e.op==="move")S++;
  else if(e.op==="turn")turn++;
  else if(e.op==="add")add++;
  else cut++;
  hit=track(runs,e,S,steps);
  step(g,I,e,next);
 }
 const final=validate(g);
 assert.equal(g.size,n0+2*S);
 assert.equal(final.lights,initial.lights+S+add-cut);
 const marks=hit?hit.marks.map(([x,y])=>x+y):[];
 const moves=hit?hit.moves.map((x,i)=>x-hit.marks[0][i]):[0,0];
 return {m,r,seed,mode,rep,steps,add,cut,fork,pulse,S,turn,idle,hit:+!!hit,
  A:moves[0],B:moves[1],globalOK:+!!(hit&&twice(hit.global)),ticksOK:+!!(hit&&twice(hit.ticks)),
  local:marks.map(x=>x-marks[0]).join("/"),global:hit?hit.global.join("/"):"",
  ticks:hit?hit.ticks.join("/"):""};
}
function save(file,rows){fs.writeFileSync(path.join(__dirname,file+".csv"),csv(rows))}
function main(mode){
 const rows=[],more=[];
 for(const m of [6,8,12,16])for(const r of [10,14,18,24,32]){
  let count=0;
  for(let i=1;i<=512;i++){
   const seed=7000000+100000*m+1000*r+i;
   const row=simulate(m,r,seed,mode);rows.push(row);
   if(row.hit){
    count++;
    if(mode==="full")for(let j=1;j<=3;j++)more.push(simulate(m,r,seed,mode,j));
   }
  }
  console.log(mode,m,r,count);
 }
 save(mode,rows);
 if(mode==="full"&&more.length)save("repeats",more);
}
if(require.main===module){
 const mode=process.argv[2];assert(["full","old","uncut"].includes(mode));main(mode);
}
module.exports={bare,simulate,save,twice};
