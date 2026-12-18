"use strict";
const {model}=require("./model.cjs");
const {rng}=require("../rewire/scale.cjs");
const {csv}=require("../rewire/engine.cjs");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
function* schedules(){
 for(const name of ["oldest","newest","preferA","preferB"])yield [name,0];
 for(const [name,n,start] of [["random",64,2515001],["old90",32,2516001],["new90",32,2517001]])
  for(let i=0;i<n;i++)yield [name,start+i];
}
function selector(name,seed){
 const random=rng(seed);
 return list=>{
  if(name==="oldest")return 0;
  if(name==="newest")return list.length-1;
  if(name==="preferA"||name==="preferB"){
   const i=list.findIndex(p=>p.q[0].tag===+(name==="preferB"));
   return Math.max(0,i);
  }
  if(name!=="random"&&random()<.90)return name==="old90"?0:list.length-1;
  return Math.floor(random()*list.length);
 };
}
function run(ack,name,seed,{limit=2048,rename=false,trace=false}={}){
 const x=model(ack,rename),pick=selector(name,seed),log=[];
 while(x.ready.length&&!x.fail&&x.S<limit&&x.D<200000){
  const event=x.deliver(pick(x.ready));
  if(trace)log.push(event);
 }
 x.validate();
 const r=x.stats(),why=r.fail||(r.S<limit?(x.ready.length?"limit":"stuck"):(r.badMotif?"motif":"pass"));
 assert.equal(r.A+r.B,r.S);
 return {row:{ack:+ack,name,seed,...r,fail:why},samples:x.samples,log,counts:x.counts};
}
function save(file,rows){fs.writeFileSync(path.join(__dirname,file+".csv"),csv(rows))}
if(require.main===module){
 const rows=[],pairs=[];
 for(const ack of [false,true])for(const [name,seed] of schedules()){
  const {row,samples}=run(ack,name,seed);rows.push(row);
  if(!seed||seed%1000===1)for(const r of samples)pairs.push({ack:+ack,name,seed,...r});
 }
 assert.equal(rows.length,264);
 save("runs",rows);save("pairs",pairs);
 for(const ack of [0,1])for(const name of ["all","oldest","newest","preferA","preferB","random","old90","new90"]){
  const rs=rows.filter(r=>r.ack===ack&&(name==="all"||name===r.name));
  console.log(ack,name,rs.length,rs.filter(r=>r.fail==="pass").length,
   [...new Set(rs.map(r=>r.fail))].join(" "),Math.max(...rs.map(r=>r.maxBetween)),Math.max(...rs.map(r=>r.maxQueue)));
 }
}
module.exports={schedules,selector,run,save};
