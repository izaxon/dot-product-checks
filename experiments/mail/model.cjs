"use strict";
const {bit,initial,one,WAIT,HOME}=require("./bit.cjs");
const {receive}=require("./law.cjs");
const {route}=require("../single/law.cjs");
const {mark}=require("../clock/local.cjs");
const assert=require("node:assert/strict");

// Each link has two stable sockets. Packets wait at the receiving
// socket; a split only changes the owners of the three local sockets.
function model(ack,rename=false,compact=false){
 const live=new Map(),ready=[],arcs=[],counts={},turns=[],samples=[];
 if(compact)assert(ack);
 let serial=0,S=0,D=0,maxQueue=0,wrong=0,fail="",last=null;
 const visits=[0,0],different=[0,0];
 function vertex(inner=false,taken=false,id=serial++){
  const n={id:rename?1000000-7*id:id,state:compact?{code:initial(inner,taken)}:{inner,taken},ports:[],token:null};
  live.set(n.id,n);return n;
 }
 function attach(v,i,p){p.node=v;p.index=i;v.ports[i]=p}
 function link(a,i,b,j){
  const u={q:[]},v={q:[]};u.other=v;v.other=u;
  attach(a,i,u);attach(b,j,v);
 }
 function send(p,msg,tag,token=null){
  const to=p.other;
  if(!to.q.length)ready.push(to);
  to.q.push({msg:compact?bit(msg):msg,tag,token});
  maxQueue=Math.max(maxQueue,to.q.length);
  counts[msg]=(counts[msg]||0)+1;
 }
 // Only the two seed triangles have a busy inner corner at start.
 const a=vertex(true,true,0),b=vertex(false,false,1),c=vertex(false,false,3);
 const d=vertex(true,true,4),e=vertex(false,false,5),f=vertex(false,false,6);
 serial=7;
 link(a,0,d,0);link(b,0,e,0);link(c,0,f,0);
 for(const [h,u,v] of [[a,b,c],[d,e,f]]){
  link(u,1,v,1);link(u,2,h,1);link(v,2,h,2);
 }
 for(const [i,n] of [a,d].entries()){
  arcs[i]=n.ports[1];send(arcs[i],"GO",i,i);
 }
 // Passive observer only. This graph view is never given to receive().
 const g={get(id){return new Set(live.get(id).ports.map(p=>p.other.node.id))}};
 const arc=p=>[p.node.id,p.other.node.id];
 function observe(who,back,disagrees){
  S++;visits[who]++;
  assert.equal(live.size,6+2*S);
  if(disagrees)different[who]++;
  const due=S>=3&&(((S+1)&S)===0||(S&(S-1))===0);
  if(back!==due)fail=back?"earlyTurn":"missingTurn";
  if(back){
   turns.push(S);
   if(last){
    if(last.who===who||S!==last.S+1)fail="badPair";
    const motif=+mark({g,arcs:arcs.map(arc)});
    if(!motif)wrong++;
    samples.push({S,D,first:last.who,between:D-last.D-1,A:visits[0],B:visits[1],motif});
    last=null;
   }else last={who,S,D};
  }
 }
 function deliver(index){
  const p=ready.splice(index,1)[0],port=p.index,v=p.node,packet=p.q.shift();
  if(p.q.length)ready.push(p);
  assert(live.has(v.id)&&v.ports[p.index]===p);
  D++;
  if(packet.token!==null){
   assert.equal(v.token,null);v.token=packet.token;
  }
  let owner=v,record=null;
  function post(source,port,msg){
   let token=null;
   if(["GO","RUN","START"].includes(msg)){
    token=owner.token;assert(token===0||token===1);owner.token=null;
   }
   send(source.ports[port],msg,packet.tag,token);
  }
  function split(input,output,hold){
   assert(!record&&owner===v&&!v.state.inner);
   const who=v.token;assert(who===0||who===1);
   const incoming=v.ports[input].other;
   assert.equal(arcs[who],incoming);
   const choice=route(g,incoming.node.id,v.id);
   record=[who,input===output,choice!==v.ports[output].other.node.id];
   const kids=[vertex(),vertex(),vertex(true)];
   live.delete(v.id);
   for(let j=0;j<3;j++)attach(kids[j],0,v.ports[j]);
   link(kids[0],1,kids[1],1);link(kids[0],2,kids[2],1);link(kids[1],2,kids[2],2);
   arcs[who]=kids[output].ports[0];
   owner=kids[0];owner.token=who;v.token=null;
   if(compact){
    if(hold){owner.state.code=WAIT;kids[1].state.code=HOME}
   }else owner.state.wait=hold;
   return (i,j,msg)=>post(kids[i],j,msg);
  }
  if(compact)one(v.state,p.index,packet.msg,(i,msg)=>post(v,i,msg),split);
  else receive(v.state,p.index,packet.msg,ack,(i,msg)=>post(v,i,msg),split);
  if(record)observe(...record);
  return {port,msg:packet.msg,node:v.id,who:record?.[0],turn:record?.[1],S,D};
 }
 function validate(){
  const seen=new Set([live.keys().next().value]),tokens=[];
  for(const id of seen){
   const v=live.get(id);assert(v&&v.ports.length===3&&g.get(id).size===3);
   if(v.token!==null)tokens.push(v.token);
   for(const p of v.ports){
    assert(p.node===v&&p.other.other===p&&p.other.node!==v);
    seen.add(p.other.node.id);
    for(const z of p.q)if(z.token!==null)tokens.push(z.token);
   }
  }
  assert.equal(seen.size,live.size);assert.deepEqual(tokens.sort(),[0,1]);
  assert.notEqual(arcs[0],arcs[1]);
 }
 function stats(){
  return {S,D,A:visits[0],B:visits[1],turns:turns.join("/"),pairs:samples.length,
   maxBetween:Math.max(0,...samples.map(r=>r.between)),badMotif:wrong,
   diffA:different[0],diffB:different[1],maxQueue,fail};
 }
 return {ready,deliver,validate,stats,samples,counts,get S(){return S},get D(){return D},get fail(){return fail}};
}
module.exports={model};
