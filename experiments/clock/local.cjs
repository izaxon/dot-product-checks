"use strict";
// Exploratory variant: one subupdate per event, no multi-step reservation.
const {triangles}=require("../single/law.cjs");
const {fire,close}=require("./law.cjs");
function prefer(x,want){
 const {g,arcs:[[u,v],[p,q]]}=x;
 if(![...g.get(v)].some(w=>close(g,w,q)))return want;
 const a=!!triangles(g,v).length,b=!!triangles(g,q).length;
 return a===b?want:+a; // closest unfinished passage first
}
function local(x,want,observe){
 return fire(x,"pair",prefer(x,want),observe);
}
// Read a mark from the snapshot alone. The criterion is specific to the
// ring family. Inspect linked source triangles and outgoing lit links.
function mark({g,arcs}){
 const blocks=[];
 for(const [u,v] of arcs){
  const t=triangles(g,u);
  if(t.length!==1||t[0].includes(v)||!triangles(g,v).length)return false;
  blocks.push([u,...t[0]]);
 }
 const [a,b]=blocks;
 return new Set([...a,...b]).size===6&&
  !a.includes(arcs[1][1])&&!b.includes(arcs[0][1])&&
  a.some(v=>b.some(w=>g.get(v).has(w)));
}
module.exports={prefer,local,mark};
