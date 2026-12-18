"use strict";
const {simulate}=require("./run.cjs");
const assert=require("node:assert/strict");
const frames=[],marks=[];
function capture({g,ring,steps,S,heads,cert,turn,e,events}){
 const frame={S,turn,m:ring.length,choices:events.length,n:g.size};
 if(steps<=11){
  frame.edges=[];
  for(const [x,nb] of g)for(const [y,b] of nb)if(x<y)frame.edges.push([x,y,b]);
 }else{
  // Report distances from node 5, which remains in the active cycle.
  const k=ring.indexOf(5);assert(k>=0);
  frame.pulses=[...heads.values()].map(({t,h,b})=>{
   const i=(ring.indexOf(t)-k+ring.length)%ring.length;
   const j=(ring.indexOf(h)-k+ring.length)%ring.length;
   assert((i+1)%ring.length===j||(j+1)%ring.length===i);
   return [i,j,b];
  });
 }
 if(e?.d)marks.push([steps+1,S]);
 frames.push(frame);
 if(steps===4)assert(e.op==="bridge"&&e.w===10&&!g.get(5).has(13));
 if(steps===5)assert.equal(ring.length,8);
 if(steps===11)assert.equal(cert,11);
}
const v=simulate(20,52003864,0,"bridge",undefined,capture);
assert(v.reason==="hit"&&v.first===8&&v.closed===5&&v.cert===11);
assert.equal(frames.length,463);
assert.deepEqual(marks.map(p=>p[1]),[3,10,24,52,108,220,444]);
process.stdout.write(JSON.stringify({frames,marks}));
