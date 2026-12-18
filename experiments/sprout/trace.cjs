"use strict";
const {simulate}=require("./run.cjs");
const {adjacent}=require("../edge/law.cjs");
const {certificate}=require("./audit.cjs");
const assert=require("node:assert/strict");
function record(m,r,seed,rep,limit){
 const frames=[],marks=[],signatures=[];
 let last="start";
 const ring=Array.from({length:m},(_,i)=>i);
 const result=simulate(m,r,seed,"full",rep,false,state=>{
  const {g,e,steps,S,heads,events,turn}=state;
  if(steps>limit)return;
  const core=new Set(ring),arms=[];
  ring.forEach((v,j)=>{
   let prev=v,x=adjacent(g,v).find(w=>!core.has(w)),l=0;
   while(x!==undefined){
    const nb=adjacent(g,x).filter(w=>w!==prev);
    assert(!core.has(x)&&nb.length<=1);
    l++;prev=x;x=nb[0];
   }
   if(l)arms.push([j,l]);
  });
  const pulses=[...heads.values()].map(a=>[ring.indexOf(a.t),ring.indexOf(a.h),a.b]);
  frames.push([ring.length,arms,pulses,last,S,turn,+certificate(state),events.length]);
  if(!e)return;
  if(e.d&&limit===12){
   assert.equal(events.length,1);
   signatures.push(JSON.stringify([...g].map(([v,nb])=>[v,[...nb].sort()])));
  }
  if(e.d)marks.push([steps+1,S]);
  if(e.op==="move"){
   const i=ring.indexOf(e.a.r),j=ring.indexOf(e.a.t);
   assert(i>=0&&j>=0);ring.splice(((i+1)%ring.length===j?i:j)+1,0,g.size);
  }
  last=e.op;
 });
 if(limit===12){
  assert.equal(result.turn,2039);assert.equal(result.S,0);
  assert.equal(signatures[0],signatures[3]);assert.equal(new Set(signatures).size,3);
 }
 return {seed,rep,frames,marks};
}
const traces=[record(8,14,7814245,0,457),record(8,14,7814245,1,6),record(6,18,7618264,0,12)];
assert.deepEqual(traces[0].marks.map(q=>q[1]),[3,10,24,52,108,220,444]);
process.stdout.write(JSON.stringify(traces));
