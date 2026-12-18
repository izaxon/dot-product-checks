"use strict";
// Exploratory one-bit implementation for the acknowledged protocol.
// The packet payload is one bit. Names at send sites are trace labels
// only. No name, pulse identity or emitter state reaches this handler.
const bit=label=>+(label==="BACK"||label==="CLEAR");
const OUT=0,SIDE=1,HUB=2;
const FREE=0,TAKEN=1,IDLE=2,PENDING=3,RETURNING=4,GRANTED=5,RUNNING=6,
      WAIT=7,OWN=8,PEER=9,HOME=10,START=11;
const initial=(inner,taken)=>inner?(taken?TAKEN:FREE):IDLE;
function one(s,p,b,send,split){
 function forward(){
  const emit=split(p,SIDE,false);
  emit(SIDE,OUT,"RUN");
 }
 function turn(){
  const emit=split(SIDE,SIDE,true);
  emit(SIDE,OUT,"BACK");
 }
 switch(s.code){
 case FREE:
  s.code=TAKEN;send(p,"YES");return;
 case TAKEN:
  return;
 case IDLE:
  if(p===HUB)return forward();
  if(p===SIDE){s.code=RUNNING;send(OUT,"OPEN");return}
  s.code=b?RETURNING:PENDING;send(HUB,"ASK");return;
 case PENDING:
  if(p===SIDE){send(OUT,"OPEN");return turn()}
  if(p===HUB){s.code=GRANTED;send(OUT,"CLEAR");return}
  break;
 case RETURNING:
  if(p===HUB){s.code=GRANTED;send(OUT,"HOME");return}
  break;
 case GRANTED:
  if(p===OUT)return forward();
  break;
 case RUNNING:
  if(p!==OUT)break;
  if(!b)return turn();
  split(SIDE,OUT,false)(OUT,OUT,"GO");return;
 case HOME:
  if(p===OUT){s.code=START;send(SIDE,"READY");return}
  break;
 case START:
  if(p===SIDE){s.code=IDLE;send(OUT,"GO");return}
  break;
 case WAIT:
  if(p===SIDE){s.code=OWN;send(OUT,"DONE");return}
  if(p===OUT){s.code=PEER;return}
  break;
 case PEER:
  if(p===SIDE){s.code=IDLE;send(OUT,"DONE");send(SIDE,"START");return}
  break;
 case OWN:
  if(p===OUT){s.code=IDLE;send(SIDE,"START");return}
  break;
 }
 throw Error("unexpected state/port "+s.code+"/"+p);
}
module.exports={bit,initial,one,WAIT,HOME};
