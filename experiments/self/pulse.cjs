"use strict";
// Unchanged receiver from 25L. A cycle is embedded in the physical
// network. Its unused hub links cannot carry packets (asserted below).
const {bit,initial,one,WAIT,HOME}=require("../mail/bit.cjs");
const {rng}=require("../rewire/scale.cjs");
const assert=require("node:assert/strict");
function predictions(ring,starts){
 const m=ring.length,at=ring.filter(v=>starts.has(v));
 const plus=at.filter(v=>ring[(ring.indexOf(v)+1)%m]===starts.get(v));
 if(plus.length!==1)return {kind:"same",k:0,expected:[]};
 const i=ring.indexOf(plus[0]),j=ring.indexOf(at.find(v=>v!==plus[0]));
 const k=(j-i+m)%m+1;
 return {kind:"opposite",k,expected:Array.from({length:6},(_,t)=>2*k+2*(m+k-2)*(2**t-1))};
}
function pair(net,f,ring,starts,schedule,seed){
 const random=rng(seed),ready=[],nodes=new Map(),sample=[],visits=[0,0];
 let D=0,S=0,hold=null,fail="";
 function vertex(inner=false,busy=false){return {s:{code:initial(inner,busy)},p:[],token:null}}
 function attach(v,i,p){p.node=v;p.index=i;v.p[i]=p}
 function link(a,i,b,j){
  assert(!a.p[i]&&!b.p[j]);const p={q:[]},z={q:[]};p.other=z;z.other=p;
  attach(a,i,p);attach(b,j,z);
 }
 function send(p,label,token){
  assert(p.other,"message escaped along a hub support");
  const dest=p.other;
  if(!dest.q.length)ready.push(dest);
  dest.q.push({b:bit(label),token});
 }
 const corner=(u,v)=>net.adj.get(u).get(v);
 // Role depends only on the two active ports. Generation order is
 // independent of the order in which the observer walked the ring.
 const members=new Set(ring),units=[...f.active.keys()].filter(v=>members.has(v));
 let tokens=0;
 for(const u of units){
  const [a,b]=f.active.get(u),x=corner(u,a),y=corner(u,b);
  const z=net.blocks.get(u).find(v=>v!==x&&v!==y);
  const v=vertex(),w=vertex(),h=vertex(true,starts.has(u));
  nodes.set(x,v);nodes.set(y,w);nodes.set(z,h);
  link(v,1,w,1);link(v,2,h,1);link(w,2,h,2);
  // Inert external port. Its physical endpoint is outside the traffic layer.
  attach(h,0,{q:[],other:null});
  if(starts.has(u))send(h.p[starts.get(u)===b?1:2],"GO",tokens++);
 }
 assert.equal(tokens,2);
 for(const u of units)for(const v of f.active.get(u)){
  const a=nodes.get(corner(u,v)),b=nodes.get(corner(v,u));
  if(!a.p[0])link(a,0,b,0);
 }
 function deliver(){
  const k=schedule==="old"?0:schedule==="new"?ready.length-1:Math.floor(random()*ready.length);
  const port=ready.splice(k,1)[0],v=port.node,msg=port.q.shift();
  if(port.q.length)ready.push(port);
  D++;
  if(msg.token!==null){
   if(v.token!==null){fail="overlap";return}
   v.token=msg.token;
  }
  let owner=v,division=null;
  function post(source,i,label){
   let token=null;
   if(["GO","RUN","START"].includes(label)){
    token=owner.token;if(token===null){fail="missingToken";return}
    owner.token=null;
   }
   send(source.p[i],label,token);
  }
  function split(input,output,wait){
   assert(!division&&v.token!==null);
   division={back:input===output,who:v.token};
   const kids=[vertex(),vertex(),vertex(true)];
   for(let j=0;j<3;j++)attach(kids[j],0,v.p[j]);
   link(kids[0],1,kids[1],1);link(kids[0],2,kids[2],1);link(kids[1],2,kids[2],2);
   owner=kids[0];owner.token=v.token;v.token=null;
   if(wait){owner.s.code=WAIT;kids[1].s.code=HOME}
   return (i,j,label)=>post(kids[i],j,label);
  }
  try{one(v.s,port.index,msg.b,(i,label)=>post(v,i,label),split)}
  catch(e){if(!e.message.startsWith("unexpected state/port"))throw e;fail="invalid";return}
  if(!division||fail)return;
  S++;visits[division.who]++;
  if(hold!==null){
   if(!division.back||hold===division.who){fail="brokenPair";return}
   sample.push(S);hold=null;
   const n=sample.length;
   if(n>=3&&sample[n-1]-sample[n-2]!==2*(sample[n-2]-sample[n-3]))fail="gap";
  }else if(division.back)hold=division.who;
 }
 while(!fail&&sample.length<6&&ready.length&&D<30000)deliver();
 if(!fail&&sample.length<6)fail=ready.length?"limit":"stuck";
 if(!fail)assert.equal(visits[0]+visits[1],S);
 return {result:fail||"pass",ends:sample.join("/"),D,S,A:visits[0],B:visits[1]};
}
module.exports={pair,predictions};
