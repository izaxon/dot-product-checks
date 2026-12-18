"use strict";
const assert=require("node:assert/strict");
const {join}=require("../edge/law.cjs");
const {validate}=require("../edge/run.cjs");
const {index}=require("../sprout/rule.cjs");
const {contact}=require("../gradient/run.cjs");
const {saveHere}=require("./run.cjs");
const {enumerate}=require("./contacts.cjs");
// Deliberately constructed, independent of all random cohorts.
function fixture(){
 const g=new Map(Array.from({length:14},(_,v)=>[v,new Map()]));
 for(let i=0;i<6;i++)join(g,i,(i+1)%6,1);
 for(const [x,y] of [[0,6],[6,7],[1,10],[2,11],[3,8],[8,9]])join(g,x,y,1);
 for(const [x,y] of [[10,12],[10,13],[11,12],[11,4],[12,5],[13,7],[13,9],[7,8],[6,9]])join(g,x,y,0);
 assert.equal(validate(g).tri,0);
 return {g,mode:"link",row:0,num:1,sites:contact(g,index(g))};
}
if(require.main===module){
 const s=fixture(),data=["F","FV","FVR1","FVR"].map(p=>enumerate(s,p));
 console.log(data);saveHere("conflict",data);
 assert(Math.abs(data[1].prob-2/3)<1e-10);
 assert(data[3].sure);
}
module.exports={fixture};
