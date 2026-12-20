"use strict";
// A 16-site ring fits in one unsigned word. Site i is bits 2i and 2i+1.
const alpha="01X2";
function pack(s){
 let x=0;
 for(let i=0;i<s.length;i++)x|=alpha.indexOf(s[i])<<(2*i);
 return x>>>0;
}
function show(x){
 let s="";
 for(let i=0;i<16;i++,x>>>=2)s+=alpha[x&3];
 return s;
}
function rotate(x,bits){return (x>>>bits|x<<(32-bits))>>>0}
function canon(x){
 let y=x;
 for(let j=1;j<16;j++){x=rotate(x,2);if(x<y)y=x}
 return y;
}
function mirror(x){
 let y=0;
 for(let i=0;i<9;i++,x>>>=2)y=y*4+(x&3);
 return y;
}
function compile(rule){
 const table=new Uint8Array(1<<18);
 for(const [m,v,b] of rule.terms){
  const u=mirror(m),w=mirror(v);
  for(let j=0;j<table.length;j++)if((j&m)===v||(j&u)===w)table[j]|=1<<b;
 }
 return table;
}
function events(x,table){
 const a=[];
 let w=rotate(x,24);
 for(let i=0;i<32;i+=2){
  const opt=table[w&262143];w=rotate(w,2);
  if(opt&1)a.push((x^(1<<i))>>>0);
  if(opt&2)a.push((x^(2<<i))>>>0);
 }
 return a;
}
const pair=g=>canon(pack("21"+"0".repeat(g)+"12"));
const start=pair(6),contact=pair(0),out=pair(12);
const gaps=new Map(Array.from({length:13},(_,g)=>[pair(g),g]));
function random(seed){
 return ()=>{
  seed=(seed+0x6D2B79F5)|0;
  let t=Math.imul(seed^seed>>>15,1|seed);
  t=(t+Math.imul(t^t>>>7,61|t))^t;
  return ((t^t>>>14)>>>0)/4294967296;
 };
}
module.exports={pack,show,rotate,canon,compile,events,pair,start,contact,out,gaps,random};
