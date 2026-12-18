"use strict";
// A plain Map<vertex,Map<neighbor,bit>>. No node data or port order.
// The caller chooses which enabled pattern fires. H,T etc. exist only
// during one local match; no labels survive in the state.
function join(g,u,v,b){
 if(u===v||g.get(u).has(v))throw Error("loop or duplicate");
 g.get(u).set(v,b);g.get(v).set(u,b);
}
function cut(g,u,v,b){
 if(g.get(u).get(v)!==b||g.get(v).get(u)!==b)throw Error("wrong old bit");
 g.get(u).delete(v);g.get(v).delete(u);
}
function adjacent(g,u,b=1){
 const a=[];for(const [v,x] of g.get(u))if(b===x)a.push(v);
 return a;
}
function deg(g,u){let n=0;for(const x of g.get(u).values())n+=x;return n}
function next(g,u,prev){
 for(const [v,b] of g.get(u))if(b&&v!==prev)return v;
}
function read(g,h){
 if(deg(g,h)!==3)return;
 const hot=adjacent(g,h),leaves=hot.filter(v=>deg(g,v)===1);
 if(leaves.length!==1)return;
 const b=leaves[0];
 let found;
 for(const t of hot){
  if(deg(g,t)!==3)continue;
  const side=adjacent(g,t).filter(v=>v!==h);
  if(side.some(v=>deg(g,v)<2))continue;
  const arms=side.filter(v=>deg(g,v)===2&&deg(g,next(g,v,t))===1);
  if(arms.length!==1)continue;
  const p=arms[0],q=next(g,p,t),r=side.find(v=>v!==p);
  const f=hot.find(v=>v!==b&&v!==t);
  if(new Set([r,t,h,f,p,q,b]).size!==7)continue;
  if(found)return;
  found={r,t,h,f,p,q,b};
 }
 return found;
}
function match(g,h){
 const a=read(g,h);if(!a)return;
 const {r,t,f,p,q,b}=a;
 if(deg(g,f)===2){
  const x=next(g,f,h);
  if(deg(g,x)<2||[t,h,p,q,b].includes(x))return;
  return {a};
 }
 const d=read(g,f);
 if(d&&d.f===h&&new Set([h,t,p,q,b,d.h,d.t,d.p,d.q,d.b]).size===10&&
    ![d.p,d.q,d.b,d.h,d.t].includes(r)&&![t,h,p,q,b].includes(d.r))
  return {a,d};
}
function flip(g,{t,h,p,b}){
 cut(g,t,p,1);cut(g,h,b,1);join(g,t,b,1);join(g,h,p,1);
}
function apply(g,{a,d},fresh){
 if(d){flip(g,a);flip(g,d);return}
 // r-t-h-f becomes r-z-t-h-f. Old h and f carry the new
 // branches. The cold wire at p is subdivided to support z.
 const {r,t,h,f,p,b}=a,z=fresh(),c=fresh();
 g.set(z,new Map());g.set(c,new Map());
 const [s]=adjacent(g,p,0);
 cut(g,p,s,0);join(g,p,c,0);join(g,c,s,0);join(g,z,c,0);
 const [y]=adjacent(g,f,0);
 cut(g,f,y,0);
 cut(g,r,t,1);cut(g,t,p,1);cut(g,h,b,1);
 join(g,r,z,1);join(g,z,t,1);join(g,t,y,0);
 join(g,h,p,1);join(g,f,b,1);
}
module.exports={join,adjacent,deg,read,match,apply};
