"use strict";
const path=require("node:path"),fs=require("node:fs"),assert=require("node:assert/strict");
const {replay,pattern}=require("../gradient/contact.cjs");
const {index}=require("../sprout/rule.cjs");
const {copy}=require("../edge/run.cjs");
const {select,step}=require("./rule.cjs");
const {fixture}=require("./conflict.cjs");
function label(e){
 switch(e.op){
  case "move":return "Gå från "+e.a.h;
  case "add":return "Anslut "+e.v+"–"+e.u;
  case "cut":return "Gallra "+e.v+"–"+e.u;
  case "bridge":return "Bygg bro "+e.u+"–"+e.v+" via "+e.w;
  case "link":return "Slut väg "+e.u+"–"+e.v;
  case "grow":return "Tänd "+e.p+"–"+e.q;
  case "shrink":return "Släck "+e.p+"–"+e.q;
  default:throw Error(e.op);
 }
}
function graph(s){
 const nodes=[],memo=new Map();
 function visit(g,changes){
  const k=[...changes].sort().join("/");
  if(memo.has(k))return memo.get(k);
  const I=index(g),{map,out}=select(g,I,s.mode,"Q");
  const i=nodes.length,node={arms:s.sites.map(x=>map.get(x).path),actions:[]};
  nodes.push(node);memo.set(k,i);
  if(pattern(map,s.sites)==="1221"){node.won=true;return i}
  assert(changes.length<4);
  const blocks=policy=>new Map(select(g,I,s.mode,policy).blocked.map(({e,reason})=>[label(e),reason]));
  const full=blocks("FVR"),one=blocks("FVR1");
  for(const e of out){
   const text=label(e);let j=e.op==="move"?-1:-2;
   let filter=full.get(text)||"";
   if(filter==="V"&&!one.has(text))filter="2";
   if(e.op==="grow"||e.op==="shrink"){
    const h=copy(g);step(h,index(h),e);j=visit(h,[...changes,text]);
   }
   node.actions.push([text,j,filter]);
  }
  return i;
 }
 visit(s.g,[]);
 return {sites:s.sites,nodes};
}
replay(16,s=>{
 if(s.num!==1)return;
 const data=[graph(s),graph(fixture())];
 const page=fs.readFileSync(path.join(__dirname,"lab.html.in"),"utf8").replace("CONTACT_DATA",JSON.stringify(data));
 fs.writeFileSync(path.join(__dirname,"../../docs/lokal-ordning.html"),page);
});
