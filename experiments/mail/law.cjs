"use strict";
// This handler sees just the recipient's finite state, the incoming port
// and the message type. It cannot inspect any other vertex or channel.
// A rim has three ports: outer link, other rim, inner corner. On a split,
// the child at the old inner port becomes the new inner corner.
const OUT=0,SIDE=1,HUB=2;
function requireLocal(ok){if(!ok)throw Error("unexpected local message")}
function receive(s,port,msg,ack,send,split){
 if(s.inner){
  requireLocal(msg==="ASK");
  if(!s.taken){s.taken=true;send(port,"YES")}
  return;
 }
 function leave(){
  if(s.own&&(s.peer||!ack)){
   s.wait=false;
   send(SIDE,"START");
  }
 }
 function bounce(){
  // Split this exit alone and choose the incoming link. Hold the
  // pulse at the outer child until its return path is ready.
  const emit=split(SIDE,SIDE,true);
  emit(SIDE,OUT,"BACK");
 }
 switch(msg){
 case "GO":{
  requireLocal(port===OUT||port===HUB); // HUB only at the two seed entries
  const emit=split(port,SIDE,false);
  emit(SIDE,OUT,"RUN");
  break;
 }
 case "RUN":
  requireLocal(port===SIDE&&!s.running);
  s.running=true;
  send(OUT,"OPEN");
  if(s.open)bounce();
  break;
 case "OPEN":
  requireLocal(port===OUT&&!s.open);
  s.open=true;
  if(s.running)bounce();
  else send(HUB,"ASK");
  break;
 case "BACK":
  requireLocal(port===OUT&&!s.open);
  s.back=true;send(HUB,"ASK");
  break;
 case "YES":
  requireLocal(port===HUB&&!s.running&&(s.open||s.back));
  send(OUT,s.back?"HOME":"CLEAR");
  break;
 case "CLEAR":{
  requireLocal(port===OUT&&s.running&&!s.open);
  const emit=split(SIDE,OUT,false);
  emit(OUT,OUT,"GO");
  break;
 }
 case "HOME":
  requireLocal(port===OUT);
  send(SIDE,"READY");
  break;
 case "READY":
  requireLocal(port===SIDE&&s.wait&&!s.own);
  s.own=true;
  if(ack)send(OUT,"DONE");
  leave();
  break;
 case "DONE":
  requireLocal(ack&&port===OUT&&s.wait&&!s.peer);
  s.peer=true;
  leave();
  break;
 case "START":
  requireLocal(port===SIDE);
  send(OUT,"GO");
  break;
 default:throw Error(msg);
 }
}
module.exports={receive};
