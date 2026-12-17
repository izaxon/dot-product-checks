"use strict";
// Exploratory test suggested by the measured exchange of pulse and memory arms.
// Every command is present at time zero. No edits to the wave during the run.
const {fork,prepare,key,check}=require("./graph.cjs");
function experiment(n,hold){
 const duration=40+n*(40+hold);
 const {g,into,id,depth}=fork(duration+100);
 const {step}=prepare(g);
 const outward=(a,d)=>[id(a,d),id(a,d+1)];
 const mark=a=>[outward(a,1),outward(a,2)];
 function run(bits,seeded){
  const init=seeded?[3,6,10].map(d=>into(2,d)):[];
  let x=init.slice();
  for(let j=0;j<bits.length;j++){
   const k=40+j*(40+hold);
   x.push(into(+bits[j],k+18),into(2,k+hold+18));
  }
  let checks=0;
  for(let t=1;t<=duration;t++){
   x=step(x);
   if(t<40)continue;
   const phase=(t-40)%(40+hold);
   if(phase!==0&&phase!==hold&&phase!==40)continue;
   const j=Math.floor((t-40)/(40+hold));
   const expected=phase===0?2:+bits[j];
   check(key(x.filter(([u])=>depth(u)<=8))===key(seeded?mark(expected):[]),"wrong memory");
   if(t>40&&(phase===0||phase===40)){
    const returned=phase===0?(seeded?+bits[j-1]:2):(seeded?2:+bits[j]);
    check(key(x.filter(([u,v])=>depth(u)<=24&&depth(u)>=16&&depth(v)>depth(u)))===
      key([outward(returned,seeded?20:22)]),`wrong response for ${bits}, ${seeded}, ${t}, hold ${hold}`);
   }
   checks++;
  }
  const expected=seeded?[...mark(2),outward(2,duration-2)]:[];
  for(let j=0;j<bits.length;j++){
   const d=(n-1-j)*(40+hold)+(seeded?20:22);
   expected.push(outward(seeded?+bits[j]:2,d),outward(seeded?2:+bits[j],d+hold));
  }
  check(key(x)===key(expected),"full output");
  return checks;
 }
 let points=0;
 for(let k=0;k<2**n;k++)for(const seeded of [true,false]){
  points+=run(k.toString(2).padStart(n,"0"),seeded);
 }
 return {n,hold,duration,words:2**n,controls:2**n,points};
}
function test(){
 return [experiment(8,40),experiment(4,80),experiment(4,240)];
}
if(require.main===module)console.log(JSON.stringify(test(),null,2));
module.exports={experiment,test};
