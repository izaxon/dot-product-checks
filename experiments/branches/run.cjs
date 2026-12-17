"use strict";
const {prepare,fork,cubic,check,key}=require("./graph.cjs");

function yTests(){
 const {g,id,depth,arm,into,show,label}=fork();
 const ports=[],writes=[],probes=[],solos=[];
 const out=(x,r)=>x.filter(([u,v])=>depth(u)>=r&&depth(v)>depth(u));
 const inner=(x,r)=>x.filter(([u])=>depth(u)<=r);
 const fmt=x=>x.map(([u])=>"ABC"[arm(u)]).sort().join("");
 for(const flags of [true,false]){
  const {step,run}=prepare(g,{flags});
  for(let a=0;a<3;a++){
   const only=run([into(a,12)],36);
   check(label(only)==="ABC"[a]+"24+");
   solos.push({flags:+flags,arm:a,out:label(only)});
   for(let b=0;b<3;b++)if(a!==b)for(let delta=-6;delta<=6;delta++){
    const end=run([into(a,12),into(b,12+delta)],36);
    const outgoing=out(end,1);
    ports.push({flags:+flags,a,b,delta,third:3-a-b,usesThird:+outgoing.some(([u])=>arm(u)===3-a-b),
                outgoing:fmt(outgoing),end:label(end)});
   }
  }
  const pos=[];
  for(let a=0;a<3;a++)for(let d=3;d<=10;d++)pos.push([a,d]);
  let trials=0;
  const apart=([a,p],[b,q])=>a!==b||Math.abs(p-q)>=3;
  for(let i=0;i<pos.length;i++)for(let j=i+1;j<pos.length;j++)for(let k=j+1;k<pos.length;k++){
   const [u,v,w]=[pos[i],pos[j],pos[k]];
   if(!apart(u,v)||!apart(u,w)||!apart(v,w))continue;
   trials++;
   const start=[u,v,w].map(([a,d])=>into(a,d));
   const x=run(start,40),y=step(x),z=step(y);
   if(![x,y,z].every(f=>out(f,25).length===1&&inner(f,8).length===2))continue;
   const f0=inner(x,8),f1=inner(y,8);
   if(key(f0)===key(f1)||key(f0)!==key(inner(z,8)))continue;
   const center=+[...f0,...f1].some(([p])=>p===0);
   const item={flags:+flags,start:label(start),center,t40:label(f0),t41:label(f1),
               read:0,turn:0,kept:0,turnKept:0};
   for(const [t,h] of [[40,x],[41,y]])for(let a=0;a<3;a++){
    const pulse=into(a,18);
    const undisturbed=run(h,40),end=run([...h,pulse],40),empty=run([pulse],40);
    const old=out(undisturbed,12).map(show);
    check(old.every(name=>out(end,12).map(show).includes(name)),"unexpected outgoing change");
    const signal=out(end,12).filter(e=>!old.includes(show(e)));
    const read=+(key(signal)!==key(out(empty,12)));
    const turn=+signal.some(([p])=>arm(p)!==a);
    const intact=+(key(inner(end,11))===key(inner(undisturbed,11)));
    item.read+=read;item.turn+=turn;item.kept+=read*intact;item.turnKept+=turn*intact;
    probes.push({flags:+flags,start:item.start,center,t,arm:a,signal:label(signal),
                 after:label(inner(end,11)),read,turn,intact});
   }
   writes.push(item);
  }
  solos[solos.length-1].trials=trials;
 }
 const trials=solos[2].trials;
 check(trials===solos[5].trials);
 const summary=[];
 for(const flags of [1,0])for(const region of ["all","center"]){
  const w=writes.filter(r=>r.flags===flags&&(region==="all"||r.center));
  const sum=f=>w.reduce((acc,r)=>acc+r[f],0);
  summary.push({flags,region,trials,stored:w.length,anyRead:w.filter(r=>r.read).length,
    anyTurn:w.filter(r=>r.turn).length,anyKept:w.filter(r=>r.kept).length,
    anyTurnKept:w.filter(r=>r.turnKept).length,tests:w.length*6,
    read:sum("read"),turn:sum("turn"),kept:sum("kept"),turnKept:sum("turnKept")});
 }
 return {ports,writes,probes,summary};
}
function transport(){
 const rows=[];
 for(const [name,g] of Object.entries(cubic()))for(const cycles of [true,false]){
  const {step,squares}=prepare(g,{cycles});
  const groups={};
  for(let u=0;u<g.length;u++)for(const v of g[u]){
   const k=squares[u].get(v);
   const r=groups[k]??={name,cycles:+cycles,squares:k,starts:0,through:0};
   r.starts++;
   let x=[[u,v]],ok=true;
   for(let t=0;t<32;t++){
    const y=step(x);
    if(y[0][1]===x[0][0])ok=false;
    x=y;
   }
   if(ok)r.through++;
  }
  rows.push(...Object.values(groups));
 }
 return rows;
}
function csv(rows){
 if(!rows.length)return "";
 const names=Object.keys(rows[0]);
 return [names.join(","),...rows.map(r=>names.map(k=>r[k]).join(","))].join("\n")+"\n";
}
function files(){
 return Object.fromEntries(Object.entries({...yTests(),transport:transport()})
       .map(([k,v])=>[k+".csv",csv(v)]));
}
if(require.main===module){
 for(const [name,data] of Object.entries(files())){
  require("node:fs").writeFileSync(require("node:path").join(__dirname,name),data);
  if(["summary.csv","transport.csv"].includes(name))console.log(data);
 }
}
module.exports={files,yTests,transport};
