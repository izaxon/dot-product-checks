"use strict";
const {state,advance}=require("../twin/law.cjs");
const {prism,validate,reader}=require("../twin/run.cjs");
const {edgesOf,step,expand}=require("../single/law.cjs");
const {csv}=require("../rewire/engine.cjs");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
function setup(s){
 const {edges,a}=prism(0,0),x=state(edges,[a,[4,5]]);
 for(let t=0;t<s;t++)advance(x);
 assert.equal(x.g.size,6+4*s);
 return x;
}
function lift([u,v],z,kids){
 return [u===z?kids.get(v):u,v===z?kids.get(u):v];
}
function prepare(kind,s,p){
 const x=setup(s);
 if(kind==="pause"){
  for(let t=0;t<p;t++){
   const [a,b]=x.arcs,r=step(x.g,a,x.fresh);
   x.arcs=[r.arc,lift(b,a[1],r.children)];
  }
 }else if(kind==="split"){
  const kids=expand(x.g,p,x.fresh);
  x.arcs=x.arcs.map(a=>lift(a,p,kids));
 }else assert.equal(kind,"base");
 const [a,b]=x.arcs;
 if(a[0]===b[0]&&a[1]===b[1])return null;
 validate(x);return x;
}
function encode(times){
 const out=[];
 for(let i=0;i<times.length;i++){
  const j=i;
  while(times[i+1]===times[i]+1)i++;
  out.push(i===j?times[j]:times[j]+"-"+times[i]);
 }
 return out.join("/");
}
function times(word){
 const ans=[];for(let i=0;i<word.length;i++)if(word[i]==="1")ans.push(i+1);
 return ans;
}
function trial(kind,s,p,T=2048){
 const x=prepare(kind,s,p);
 const row={kind,s,p,valid:+!!x,contact:"",a:"",b:"",soloA:"",soloB:""};
 if(!x)return row;
 const solo=reader(edgesOf(x.g),T);
 [row.soloA,row.soloB]=x.arcs.map(a=>encode(times(solo(a))));
 const both=[[],[]];let n=x.g.size;
 for(let t=0;t<=T;t++){
  const [[u,v],[w,z]]=x.arcs;
  if(row.contact===""&&(u===w||u===z||v===w||v===z))row.contact=t;
  if(t===T)break;
  n+=v===z?2:4;
  const r=advance(x);
  if(r.turn[0])both[0].push(t+1);
  if(r.turn[1])both[1].push(t+1);
 }
 validate(x);assert.equal(x.g.size,n);
 [row.a,row.b]=both.map(encode);
 if(kind==="base"){
  const expected=[];
  for(let i=2;i<=s+T;i*=2)if(i>s)expected.push(i-s);
  assert.deepEqual(both,[expected,expected]);assert.equal(row.contact,"");
 }
 return row;
}
if(require.main===module){
 const rows=[];
 for(let s=0;s<=32;s++){
  rows.push(trial("base",s,0));
  if(s<32)for(let d=1;d<=16;d++)rows.push(trial("pause",s,d));
  if([0,2,4,8,16,32].includes(s))for(const v of setup(s).g.keys())rows.push(trial("split",s,v));
 }
 console.log(rows.length,"rows",rows.filter(r=>!r.valid).length,"invalid");
 fs.writeFileSync(path.join(__dirname,"turns.csv"),csv(rows));
}
module.exports={setup,prepare,trial,times,encode};
