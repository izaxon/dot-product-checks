"use strict";
// Draw real graph snapshots just before a simultaneous reversal. The
// ancestral tree coordinates below are for display only. All choices use P.
const {edgesOf,triangles,route}=require("../single/law.cjs");
const {prism,validate}=require("./run.cjs");
const {state,advance}=require("./law.cjs");
const assert=require("node:assert/strict");
function example(t,omit){
 const {edges,a}=prism(0,0),s=state(edges,[a,[4,5]]);
 const half=[{root:0,child:new Map([[0,[1,3]]])},{root:4,child:new Map([[4,[5,6]]])}];
 const leaves=[[1,3],[5,6]];
 for(let k=1;k<t;k++){
  if(omit&&k===t-1)s.arcs.pop();
  const ends=s.arcs.map(p=>p[1]),r=advance(s);
  ends.forEach((v,i)=>{
   const {child}=half[i],list=leaves[i],j=list.indexOf(v),group=r.children.get(v);
   assert(j>=0);
   const p=[...group.keys()].find(x=>child.get(x)?.includes(v));
   const index=child.get(p).indexOf(v);
   const siblings=[...group.keys()].filter(w=>w!==p);
   const left=j?list[j-1]:siblings.find(w=>w!==list[1]);
   const right=siblings.find(w=>w!==left);
   assert(group.has(left)&&group.has(right));
   const pair=[group.get(left),group.get(right)];
   child.get(p)[index]=group.get(p);child.set(group.get(p),pair);
   list.splice(j,1,...pair);
  });
 }
 validate(s);
 const coords={},n=leaves[0].length;
 half.forEach(({child,root},i)=>{
  let offset=0;
  function place(v,d){
   const kids=child.get(v);
   const x=kids?kids.map(w=>place(w,d+1)).reduce((a,b)=>a+b)/2:offset++/(leaves[i].length-1);
   coords[v]=[+(46+364*x).toFixed(2),kids?+(i?348-d*122/Math.log2(n+1):32+d*122/Math.log2(n+1)).toFixed(2):(i?226:154)];
   return x;
  }
  place(root,0);assert.equal(offset,leaves[i].length);
 });
 assert.equal(Object.keys(coords).length,s.g.size);
 const [u,v]=s.arcs[0],w=route(s.g,u,v);
 const marked=[...s.g.get(v)].filter(i=>triangles(s.g,i).length);
 assert.equal(marked.length,omit?2:1);assert.equal(u===w,!omit);
 return {coords,edges:edgesOf(s.g),arcs:s.arcs,marked,w};
}
const data={};
for(const t of [2,4,8,16])data[t]=[example(t,false),example(t,true)];
process.stdout.write(JSON.stringify(data));
