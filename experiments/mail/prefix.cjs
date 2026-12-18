"use strict";
// Enumerate all choices of ready channel until the fourth division.
const {model}=require("./model.cjs");
const {save}=require("./run.cjs");
const assert=require("node:assert/strict");
const rows=[];
for(const ack of [false,true]){
 const counts=new Map();
 function visit(path){
  const m=model(ack);
  for(const index of path)m.deliver(index);
  if(m.S===4){
   m.validate();
   const s=m.stats(),key=[s.fail||"pass",m.D].join("/");
   counts.set(key,1+(counts.get(key)||0));return;
  }
  assert(!m.fail&&m.ready.length&&path.length<30);
  for(let i=0;i<m.ready.length;i++)visit([...path,i]);
 }
 visit([]);
 for(const [key,n] of counts){
  const [outcome,D]=key.split("/");
  rows.push({ack:+ack,outcome,D,n});
 }
}
save("prefix",rows);
console.log(rows);
