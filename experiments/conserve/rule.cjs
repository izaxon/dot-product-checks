"use strict";
const {compile}=require("../blind/engine.cjs");
function weight(k,x,y){
 if(k==="B")return (x&1)+(x>>1);
 const w=x^y;
 return (w&1)+(w>>1)+Number(k==="P"&&x===y&&x!==0);
}
function energy(k,s){
 return s.reduce((e,x,i)=>e+weight(k,x,s[(i+1)%s.length]),0);
}
function keep(k,a,x,c,b){
 const y=x^(1<<b);
 return weight(k,a,x)+weight(k,x,c)===weight(k,a,y)+weight(k,y,c);
}
function lookup(k,r){
 if(k==="B"){
  const t=new Uint8Array(4096);
  for(let w=0;w<t.length;w++)for(const [m,v,b] of r.terms)
   if((w&m)===v&&(w>>(4+b)&1)&&!(w>>(6+b)&1))t[w]|=1<<b;
  return t;
 }
 const t=compile(r);
 for(let w=0;w<t.length;w++)for(let b=0;b<2;b++)
  if((t[w]>>b&1)&&!keep(k,w>>6&3,w>>8&3,w>>10&3,b))t[w]&=~(1<<b);
 return t;
}
function choices(s,k,t){
 const a=[],n=s.length;
 for(let i=0;i<n;i++)for(const d of k==="B"?[1,-1]:[1]){
  let w=0;
  const r=k==="B"?2:4;
  for(let j=-r;j<=(k==="B"?3:4);j++)w|=s[(i+d*j+n)%n]<<(2*(j+r));
  for(let b=0;b<2;b++)if(t[w]>>b&1){
   const z=s.slice();z[i]^=1<<b;
   if(k==="B")z[(i+d+n)%n]^=1<<b;
   a.push(z);
  }
 }
 return a;
}
module.exports={choices,energy,weight,lookup};
