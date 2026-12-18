"use strict";
const {simulate,save}=require("./run.cjs");
const fs=require("node:fs"),path=require("node:path");
function rows(file){
 const [first,...rest]=fs.readFileSync(path.join(__dirname,file+".csv"),"utf8").trim().split(/\r?\n/);
 const fields=first.split(",");
 return rest.map(s=>Object.fromEntries(s.split(",").map((x,i)=>[fields[i],x])));
}
function main(){
 const all=[],hits=[];
 function test(set,m,r,seed,n){
  let total=0,first=0;
  for(let j=0;j<n;j++){
   const eventSeed=set==="selected"?seed+20000001+j:seed+4000000+j*1000000;
   const v=simulate(m,r,seed,"full",j,false,null,eventSeed);
   if(v.hit){hits.push({set,eventSeed,...v});total++;if(!j)first=1}
  }
  all.push({set,m,r,seed,n,first,total});
 }
 for(const v of rows("full"))if(+v.hit)test("selected",+v.m,+v.r,+v.seed,1024);
 console.log(all);
 for(const m of [6,8,12]){
  for(let j=1;j<=4096;j++)test("new",m,14,30000000+100000*m+j,4);
  console.log(m,hits.length);
 }
 save("orders",all);save("hits",hits);
}
if(require.main===module)main();
module.exports={rows};
