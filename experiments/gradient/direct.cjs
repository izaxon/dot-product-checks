"use strict";
const assert=require("node:assert/strict");
const {cases,replay,save}=require("./contact.cjs");
const {series}=require("./run.cjs");
const {index}=require("../sprout/rule.cjs");
const {copy,validate}=require("../edge/run.cjs");
const {deg}=require("../edge/law.cjs");

// Find two distinct dark endpoints by trying the two-element lists.
// This is an external witness selector, not part of the local rule.
function matching(out){
 const grow=out.filter(e=>e.op==="grow");
 for(const a of grow)for(const b of grow)if(a.p!==b.p&&a.q!==b.q)return [a,b];
}
function witness(s,inspect=null,script=null){
 const g=copy(s.g),lists=[],bits=[],sequence=[],groups=[s.e.a,s.e.d].map(x=>[x.p,x.b]);
 let phase=0,which=0,planned=null,alternatives=0,moveOptions=0;
 function choose(out){
  let pick;
  if(script){
   const code=script[sequence.length];
   pick=out.find(e=>label(e)===code);
  }else if(phase<2){
   pick=out.find(e=>e.op==="shrink");phase++;
  }else if(phase===2){
   [pick,planned]=matching(out)||[];phase++;
  }else if(phase===3){
   pick=out.find(e=>e.op==="grow"&&e.p===planned.p&&e.q===planned.q);phase++;
  }else if(out.some(e=>e.op==="shrink")){
   phase=1;pick=out.find(e=>e.op==="shrink");
  }else{
   pick=out.find(e=>e.op==="move"&&groups[which].includes(e.a.b));
   which=1-which;
  }
  assert(pick,"missing witness step");
  sequence.push(label(pick));
  if(pick.op==="move"){
   moveOptions++;
   if(out.some(x=>x.op!=="move"))alternatives++;
  }else{
   lists.push(out.length);bits.push(label(pick));
   assert.equal(g.get(pick.p).get(pick.q),+(pick.op==="shrink"));
   assert.equal(deg(g,pick.q),+(pick.op==="shrink"));
  }
  return (out.indexOf(pick)+0.5)/out.length;
 }
 const result=series(g,index(g),s.ring.slice(),s.mode,"bit",true,choose,inspect);
 assert.equal(result.reason,"hit");assert.equal(bits.length,28);
 assert.equal(moveOptions,result.S);assert.equal(sequence.length,result.steps);
 return {row:s.row,...result,alternatives,lists:lists.join("/"),bits:bits.join("/"),sequence};
}
function label(e){
 if(e.op==="move")return "m"+e.a.h;
 if(e.op==="grow"||e.op==="shrink")return (e.op==="grow"?"+":"-")+e.p+"."+e.q;
 return "?";
}
if(require.main===module){
 const rows=[];
 cases.forEach((v,i)=>replay(i+1,s=>{
  if(s.num!==1)return;
  const a=witness(s);
  // Replay by link identities and recheck all graph edges after every bit.
  let previous=null;
  const b=witness(s,state=>{
   if(previous){
    assert.equal(state.g.size,previous.g.size);
    let diff=0;
    for(const [u,nb] of previous.g)for(const [v,x] of nb){
     const y=state.g.get(u).get(v);assert(y!==undefined);
     if(y!==x)diff++;
    }
    assert.equal(diff,2);validate(state.g);
   }
   previous=state.e&&state.e.op!=="move"?{g:copy(state.g)}:null;
  },a.sequence);
  assert.deepEqual(a,b);delete a.sequence;rows.push(a);
 }));
 save("directed",rows);
 console.log("verified paths",rows.length,"moves with competing events",rows.reduce((a,v)=>a+v.alternatives,0));
}
module.exports={witness,matching};
