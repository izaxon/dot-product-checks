"use strict";
// v owns slots 3*v ... 3*v+d[v]-1. Slot order is storage only.
function check(x,msg="invariant failed"){if(!x)throw Error(msg)}
const bits=[0,1,1,2,1,2,2,3],single=[-1,0,1,-1,2,-1,-1,-1];
class Net{
 constructor(g,p=[]){
  const n=this.n=g.length;
  this.d=Uint8Array.from(g,x=>x.length);
  this.a=new Int32Array(n*3).fill(-1);
  this.inv=new Int32Array(n*3).fill(-1);
  this.x=new Uint8Array(n);this.tmp=new Uint8Array(n);
  this.pairs=new Int32Array(n*2);
  this.sig=new Int32Array(3);
  for(let i=0;i<n;i++){
   check(g[i].length<=3&&new Set(g[i]).size===g[i].length);
   for(const [k,j] of g[i].entries()){
    const b=g[j].indexOf(i);
    check(j!==i&&b>=0);
    this.a[3*i+k]=j;this.inv[3*i+k]=3*j+b;
   }
  }
  for(const [i,j] of p){
   const b=g[i].indexOf(j);
   check(b>=0&&!(this.x[i]&(1<<b)));
   this.x[i]|=1<<b;
  }
 }
 graph(){
  return Array.from(this.d,(d,i)=>Array.from(this.a.subarray(3*i,3*i+d)));
 }
 pulses(){
  const p=[];
  for(let v=0;v<this.n;v++)for(let j=0;j<this.d[v];j++)
   if(this.x[v]&(1<<j))p.push([v,this.a[3*v+j]]);
  return p;
 }
 count(){let s=0;for(let i=0;i<this.n;i++)s+=bits[this.x[i]];return s}
 has(v,w){
  const a=this.a,i=3*v;
  return a[i]===w||a[i+1]===w||a[i+2]===w;
 }
 transport(){
  const {tmp,x,inv}=this;
  tmp.fill(0);
  for(let i=0;i<this.n;i++)if(x[i]){
   for(let j=0;j<3;j++)if(x[i]&(1<<j)){
    const k=inv[3*i+j];tmp[(k/3)|0]|=1<<(k%3);
   }
  }
  this.x=tmp;this.tmp=x;
 }
 // Only edges from active to inactive nodes move. Endpoints of the
 // central edge are matched mutually, without ordering competitors.
 unique(v){
  if(this.d[v]!==3||single[this.x[v]]<0)return -1;
  let k=-1;
  for(let j=0;j<3;j++)if(this.x[this.a[3*v+j]]){
   if(k!==-1||j===single[this.x[v]])return -1;
   k=j;
  }
  return k;
 }
 rewire(){
  const {a,inv,x,pairs}=this;
  let m=0;
  for(let v=0;v<this.n;v++)if(x[v]){
   const k=this.unique(v);
   if(k<0)continue;
   const w=a[3*v+k];
   if(w<v)continue; // visit a mutual pair once
   const l=this.unique(w);
   if(l<0)continue;
   const i=3*v+3-k-single[x[v]],j=3*w+3-l-single[x[w]];
   if(a[i]===a[j]||this.has(v,a[j])||this.has(w,a[i]))continue;
   pairs[m++]=i;pairs[m++]=j;
  }
  for(let h=0;h<m;h+=2){
   const i=pairs[h],j=pairs[h+1],r=inv[i],s=inv[j];
   const u=a[i];a[i]=a[j];a[j]=u;
   a[r]=(j/3)|0;a[s]=(i/3)|0;
   inv[r]=j;inv[s]=i;inv[j]=r;inv[i]=s;
  }
  return m/2;
 }
 squares(v,w){
  let c=0;
  for(let i=3*v;i<3*v+this.d[v];i++){
   const h=this.a[i];if(h===w)continue;
   for(let j=3*w;j<3*w+this.d[w];j++){
    const k=this.a[j];if(k!==v&&this.has(h,k))c++;
   }
  }
  return c;
 }
 far(v){
  const {a,d,x}=this;
  for(let j=0;j<d[v];j++){
   const u=a[3*v+j];
   for(let k=0;k<d[u];k++){
    const w=a[3*u+k];
    if(w!==v&&x[w]&&!this.has(v,w))return true;
   }
  }
  return false;
 }
 scatter(){
  const {sig,x,d,a}=this;
  for(let v=0;v<this.n;v++)if(x[v]&&d[v]>=2){
   const marked=!this.far(v);
   for(let i=0;i<d[v];i++){
    const u=a[3*v+i];
    sig[i]=2*this.squares(v,u)+Number(marked&&x[u]!==0);
   }
   for(let i=0;i<d[v];i++)for(let j=i+1;j<d[v];j++)
    if(sig[i]===sig[j]&&(d[v]===2||sig[3-i-j]!==sig[i])){
     if(((x[v]>>i)^(x[v]>>j))&1)x[v]^=(1<<i)|(1<<j);
    }
  }
 }
 step(fixed=false){
  this.transport();const m=fixed?0:this.rewire();this.scatter();return m;
 }
 back(fixed=false){
  this.scatter();const m=fixed?0:this.rewire();this.transport();return m;
 }
 fingerprint(){
  return JSON.stringify([this.graph().map(a=>a.sort((u,v)=>u-v)),this.pulses().map(a=>a.join(":")).sort()]);
 }
}
function csv(rows){
 const names=Object.keys(rows[0]);
 return [names.join(","),...rows.map(r=>names.map(k=>r[k]).join(","))].join("\n")+"\n";
}
module.exports={Net,check,csv};
