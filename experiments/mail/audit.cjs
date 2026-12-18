"use strict";
const {model}=require("./model.cjs");
const {selector,schedules,save}=require("./run.cjs");
const {bit}=require("./bit.cjs");
const assert=require("node:assert/strict");
const rows=[],traces=[];
for(const ack of [false,true])for(const [name,seed] of schedules()){
 const m=model(ack),other=model(ack,true),tiny=ack?model(true,false,true):null;
 const pick=selector(name,seed);
 let opened=0,cleared=0,afterFirst=0;
 while(!m.fail&&m.S<2048&&m.ready.length&&m.D<200000){
  const k=pick(m.ready),r=m.deliver(k),q=other.deliver(k);
  assert.equal(q.node,1000000-7*r.node);
  assert.equal(q.msg,r.msg);assert.equal(q.S,r.S);assert.equal(q.turn,r.turn);assert.equal(q.who,r.who);
  if(tiny){
   const rec=tiny.ready[k],s=rec.node.state.code;
   if(s===6&&rec.index===0){if(rec.q[0].msg)cleared++;else opened++}
   const t=tiny.deliver(k);
   assert.equal(t.msg,bit(r.msg));
   assert.equal(t.port,r.port);assert.equal(t.node,r.node);
   assert.equal(t.turn,r.turn);assert.equal(t.who,r.who);
   assert.equal(t.S,r.S);assert.equal(tiny.ready.length,m.ready.length);
  }
  if(!seed&&name==="newest"&&r.S<=4&&r.D<=13)
   traces.push({ack:+ack,D:r.D,msg:r.msg,node:r.node,port:r.port,S:r.S,
     pulse:r.who===undefined?"":r.who?"B":"A",turn:r.turn===undefined?"":+r.turn});
  if(r.S===3)afterFirst++;
 }
 m.validate();other.validate();assert.deepEqual(m.stats(),other.stats());
 if(tiny){
  tiny.validate();assert.deepEqual(tiny.stats(),m.stats());
  assert.deepEqual(tiny.counts,m.counts);
  assert.deepEqual(tiny.samples,m.samples);
 }
 rows.push({ack:+ack,name,seed,deliveries:m.D,renamed:1,compact:+!!tiny,
   runOpen:opened,runClear:cleared,afterFirst:afterFirst-1});
}
assert.equal(rows.length,264);
for(const a of [0,1]){
 const group=rows.filter(r=>r.ack===a);
 console.log("ack",a,group.length,group.reduce((n,r)=>n+r.deliveries,0),"deliveries");
}
assert(rows.some(r=>r.runOpen&&r.runClear));
save("audit",rows);save("trace",traces);
