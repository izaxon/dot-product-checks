"use strict";
// A state consists of an undirected adjacency map and a single ordered pair
// [source, target]. The pair is a sparse representation of the only lit bit.
// Fresh integer ids only allocate vertices. They never enter a routing choice.
function requireThat(ok,msg="invalid graph"){if(!ok)throw Error(msg)}
function graph(edges){
 const g=new Map();
 for(const [a,b] of edges){
  if(!g.has(a))g.set(a,new Set());
  if(!g.has(b))g.set(b,new Set());
  link(g,a,b);
 }
 return g;
}
function link(g,a,b){
 requireThat(a!==b&&!g.get(a).has(b));
 g.get(a).add(b);g.get(b).add(a);
}
function remove(g,v){
 for(const a of g.get(v))g.get(a).delete(v);
 g.delete(v);
}
function triangles(g,v){
 const n=[...g.get(v)],result=[];
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)
  if(g.get(n[i]).has(n[j]))result.push([n[i],n[j]]);
 return result;
}
function swapPorts(g,v){
 const tri=triangles(g,v);
 if(tri.length!==1){
  const pair=[...g.get(v)].filter(i=>triangles(g,i).length);
  return pair.length===2?pair:[];
 }
 const [a,b]=tri[0],inside=new Set([v,a,b]);
 const outside=i=>[...g.get(i)].find(w=>!inside.has(w));
 const marked=[a,b].filter(i=>triangles(g,outside(i)).length);
 if(marked.length===1)return [marked[0],outside(v)];
 return marked;
}
function route(g,u,v,fixed=false){
 requireThat(g.get(v).has(u));
 if(fixed)return u;
 const [a,b]=swapPorts(g,v);
 return u===a?b:u===b?a:u;
}
function expand(g,v,allocate){
 const byNeighbor=new Map();
 for(const i of g.get(v)){
  const w=allocate();requireThat(!g.has(w));
  byNeighbor.set(i,w);g.set(w,new Set());
 }
 remove(g,v);
 const [a,b,c]=byNeighbor.values();
 link(g,a,b);link(g,a,c);link(g,b,c);
 for(const [i,w] of byNeighbor)link(g,i,w);
 return byNeighbor;
}
function step(g,arc,allocate,fixed=false){
 const [u,v]=arc,w=route(g,u,v,fixed);
 const children=expand(g,v,allocate);
 return {arc:[children.get(w),w],children,turn:u===w};
}
function undo(g,arc,allocate,fixed=false){
 const [s,w]=arc,t=triangles(g,s);
 requireThat(t.length===1&&g.get(s).has(w)&&!t[0].includes(w),"not an output");
 const group=new Set([s,...t[0]]);
 const neighbors=[...group].map(i=>[...g.get(i)].find(j=>!group.has(j)));
 requireThat(new Set(neighbors).size===3);
 for(const i of group)remove(g,i);
 const v=allocate();requireThat(!g.has(v));g.set(v,new Set());
 for(const i of neighbors)link(g,i,v);
 return [route(g,w,v,fixed),v];
}
function state(edges,arc){
 const g=graph(edges);let id=Math.max(...g.keys())+1;
 return {g,arc,allocate:()=>id++};
}
function edgesOf(g){
 const edges=[];
 for(const [i,adj] of g)for(const j of adj)if(i<j)edges.push([i,j]);
 return edges;
}
function seed(pre=null){
 const s=state([[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],[0,1]);
 if(pre!==null)expand(s.g,pre,s.allocate);
 return s;
}
if(typeof module!=="undefined")module.exports={state,edgesOf,step,undo,route,seed,triangles,expand,graph};
