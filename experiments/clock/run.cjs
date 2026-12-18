"use strict";
const {fire}=require("./law.cjs");
const {setup,encode}=require("../phase/run.cjs");
const {validate}=require("../twin/run.cjs");
const {rng}=require("../rewire/scale.cjs");
const {csv}=require("../rewire/engine.cjs");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
function save(file,rows){fs.writeFileSync(path.join(__dirname,file),csv(rows))}
const power=n=>n>=2&&(n&(n-1))===0;
function* lists(){
 for(const pattern of ["A","B","AB","BA"])yield [pattern,0];
 for(const [k,n] of [["fair",64],["biased",32],["burst",32]].entries())
  for(let i=1;i<=n[1];i++)yield [n[0],2511000+1000*k+i];
}
function driver(name,seed){
 let pos=0,left=0,side=0;
 const r=rng(seed);
 return ()=>{
  if(!seed)return +(name[pos++%name.length]==="B");
  if(name==="burst"){
   if(!left){left=1+Math.floor(16*r());side=+(r()>=.5)}
   left--;return side;
  }
  return +(r()>=(name==="biased"?.9:.5));
 };
}
function run(mode,name,seed,H=4096){
 const x=setup(0),want=driver(name,seed);
 let S=0,events=0,shared=0,maxLead=0,miss=0,locked=0,pairs=0,last=0;
 const visits=[0,0],turns=[[],[]],marks=[],localBad=[0,0],sample=[];
 function observe(t,count){
  const before=S;S+=count;
  assert.equal(6+2*S,x.g.size);assert.equal(x.arcs.length,2);
  if(count===1&&t[0]!==null&&t[1]!==null)shared++;
  if(count===2)pairs++;
  for(const i of [0,1])if(t[i]!==null){
   visits[i]++;
   if(t[i])turns[i].push(visits[i]);
   if(!localBad[i]&&!!t[i]!==power(visits[i]))localBad[i]=visits[i];
  }
  maxLead=Math.max(maxLead,Math.abs(visits[0]-visits[1]));
  const mark=count===2&&t[0]===1&&t[1]===1;
  if(mark){
   marks.push(S);
   sample.push({mode,name,seed,S,n:x.g.size,event:events,A:visits[0],B:visits[1],gap:S-last});
   last=S;
  }
  for(let j=before+1;j<=Math.min(S,H);j++){
   const needed=j>=4&&power(j),hit=j===S&&mark;
   if(!miss&&(needed!==hit||(j===S&&!hit&&t.some(Boolean))))miss=j;
  }
 }
 while(S<H){
  events++;
  if(!fire(x,mode,want(),observe)){locked=1;events--;break}
 }
 validate(x);
 assert.equal(visits[0]+visits[1],S+shared);
 const eligible=Math.min(...visits)>=128;
 return {row:{mode,name,seed,S,events,shared,pairs,locked,A:visits[0],B:visits[1],maxLead,
   common:+(!locked&&!miss),firstMiss:miss||"",eligible:+eligible,local:+(eligible&&!localBad.some(Boolean)),
   badA:localBad[0]||"",badB:localBad[1]||"",marks:encode(marks),turnA:encode(turns[0]),turnB:encode(turns[1])},sample};
}
if(require.main===module){
 const rows=[],sample=[];
 for(const mode of ["sync","free","pair","pass"]){
  const group=[];
  for(const [name,seed] of mode==="sync"?[["AB",0]]:lists()){
   const test=run(mode,name,seed);
   if(!seed||seed%1000===1)sample.push(...test.sample);
   group.push(test.row);
  }
  assert.equal(group.length,mode==="sync"?1:132);
  if(mode==="sync")assert(group[0].common&&group[0].local);
  for(const k of ["common","eligible","local","locked"])console.log(mode,k,group.filter(r=>r[k]).length);
  rows.push(...group);
 }
 save("runs.csv",rows);save("marks.csv",sample);
}
module.exports={driver,lists,run,save};
