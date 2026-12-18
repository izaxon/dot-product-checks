"use strict";
// Exploratory extension. Do not change any original thresholds.
const path=require("node:path"),fs=require("node:fs"),assert=require("node:assert/strict");
const {seeds}=require("../self/graph.cjs");
const {test}=require("./fresh.cjs");
const {saveHere}=require("./run.cjs");
const [cols,...rest]=fs.readFileSync(path.join(__dirname,"fresh_cases.csv"),"utf8").trim().split(/\r?\n/);
const extended=[];
for(const line of rest){
 const v=Object.fromEntries(line.split(",").map((x,i)=>[cols.split(",")[i],x]));
 if(v.reason!=="limit")continue;
 const r=test(+v.n,+v.seed,+v.j,v.mode,seeds(+v.n,+v.seed).edges,"FVR",4096);
 assert(r.marks.startsWith(v.marks+"/")&&r.bits.startsWith(v.bits));
 extended.push(r);
}
saveHere("extra",extended);
console.log("extra budget",extended.length,extended.filter(v=>v.reason==="hit").length,Math.max(...extended.map(x=>x.steps)));
