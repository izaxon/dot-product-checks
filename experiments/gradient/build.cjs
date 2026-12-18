"use strict";
const path=require("node:path"),fs=require("node:fs"),assert=require("node:assert/strict");
const {replay,pattern,rules,tree}=require("./contact.cjs");
const {choices,step,local}=require("./rule.cjs");
const {index}=require("../sprout/rule.cjs");
const {copy}=require("../edge/run.cjs");
function label(e){
 switch(e.op){
  case "move":return "Gå från "+e.a.h;
  case "add":return "Förgrena eller förläng "+e.v+"–"+e.u;
  case "cut":return "Gallra "+e.v+"–"+e.u;
  case "bridge":return "Bygg bro "+e.u+"–"+e.v+" via "+e.w;
  case "link":return "Slut väg "+e.u+"–"+e.v;
  case "grow":return "Tänd "+e.p+"–"+e.q;
  case "shrink":return "Släck "+e.p+"–"+e.q;
  case "swap":return "Byt grenar vid "+e.u+" och "+e.v;
  case "tip":return "Flytta "+e.q+" till "+e.b+" · flytta kontakt "+e.y;
  default:throw Error(e.op);
 }
}
function graph(s,kind,mutual){
 const nodes=[],memo=new Map();
 function visit(g,depth){
  const key=[...g].map(([u,nb])=>[...nb].filter(([v])=>u<v).map(([v,b])=>v*2+b).sort().join(".")).join("/");
  if(memo.has(key))return memo.get(key);
  const i=nodes.length,{out,map}=choices(g,index(g),s.mode,kind,mutual);
  const node={arms:s.sites.map(x=>map.get(x).path),p:0,actions:[]};
  nodes.push(node);memo.set(key,i);
  if(pattern(map,s.sites)==="1221"){node.p=1;return i}
  if(depth===(kind==="bit"?4:2))return i;
  for(const e of out){
   let j=e.op==="move"?-1:-2;
   if(local(e)){
    const h=copy(g);step(h,index(h),e);j=visit(h,depth+1);
    node.p+=nodes[j].p/out.length;
   }
   node.actions.push([label(e),j]);
  }
  return i;
 }
 visit(s.g,0);
 assert(Math.abs(tree(s,kind,mutual).hit-nodes[0].p)<1e-10);
 return nodes;
}
replay(16,s=>{
 if(s.num!==1)return;
 const data={sites:s.sites};
 for(const kind of rules)for(const m of [0,1])data[kind+m]=graph(s,kind,m);
 const html=fs.readFileSync(path.join(__dirname,"lab.html.in"),"utf8").replace("CONTACT_DATA",JSON.stringify(data));
 fs.writeFileSync(path.join(__dirname,"../../docs/grenbyte.html"),html);
});
