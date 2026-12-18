"use strict";
// Continue only censored runs with a separately reported larger budget.
const {test}=require("./fresh.cjs");
const {save}=require("./contact.cjs");
const {seeds}=require("../self/graph.cjs");
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const [cols,...rest]=fs.readFileSync(path.join(__dirname,"fresh_cases.csv"),"utf8").trim().split(/\r?\n/);
const extended=[];
for(const line of rest){
 const v=Object.fromEntries(line.split(",").map((x,i)=>[cols.split(",")[i],x]));
 if(v.reason!=="limit")continue;
 const r=test(+v.n,+v.seed,+v.j,v.mode,seeds(+v.n,+v.seed).edges,4096);
 assert(r.marks.startsWith(v.marks+"/")&&r.reason==="hit");
 extended.push(r);
}
save("extra",extended);
console.log("extra budget",extended.length,Math.max(...extended.map(x=>x.steps)));
