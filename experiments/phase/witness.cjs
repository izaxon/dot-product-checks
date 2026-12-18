"use strict";
// Exploratory checks. Recognize entire chains by walking from the lit
// links at each predicted turn. The test never supplies directions to P.
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
const {prepare}=require("./run.cjs");
const {triangles,edgesOf,step,route}=require("../single/law.cjs");
const {state,advance}=require("../twin/law.cjs");
const {validate,rewind}=require("../twin/run.cjs");
const {rng}=require("../rewire/scale.cjs");
const {csv}=require("../rewire/engine.cjs");

function certificate({g,arcs},near,far,target,exhaustive=true){
 const terminals=[];
 const used=new Set(),T=v=>triangles(g,v).length>0;
 const ends=[],length=[];
 for(const [u,v] of arcs){
  let entry=u,prev=null,count=0;
  while(true){
   const tri=triangles(g,entry);
   assert.equal(tri.length,1);
   const block=[entry,...tri[0]];
   for(const z of block){assert(!used.has(z));used.add(z)}
   const ports=block.map(z=>[...g.get(z)].find(w=>!block.includes(w)));
   if(prev===null){
    assert.equal(ports[0],v);
    ends.push(ports.slice(1).filter(T).map(w=>[block[ports.indexOf(w)],w]));
    assert.equal(ends.at(-1).length,near==="cap"?0:1);
    prev=u;entry=v;
   }else{
    assert.equal(ports[0],prev);
    const out=ports.slice(1).filter(T);
    assert(out.length<=1);
    if(!out.length){assert.equal(far,"cap");break}
    prev=block[ports.indexOf(out[0])];entry=out[0];
    if(far==="bridge"&&count===target){
     terminals.push([prev,entry]);break;
    }
   }
   count++;
  }
  length.push(count);
 }
 assert.deepEqual(length,[target,target]);
 const paired=([a,b])=>assert.deepEqual(a,b.slice().reverse());
 if(near==="bridge")paired(ends.map(a=>a[0]));
 if(far==="bridge")paired(terminals);
 if(exhaustive)for(const z of g.keys())assert.equal(used.has(z),T(z));
 return length[0]+1;
}
function omitted(g,arc){
 const x=state(edgesOf(g),[arc]);
 const [u,v]=step(x.g,arc,x.fresh).arc;
 return +(route(x.g,u,v)===u);
}
function verify(kind,p,first,gap,H){
 const x=prepare(kind,0,p),original=edgesOf(x.g),start=x.arcs.slice();
 const roots=new Map([...x.g.keys()].map(z=>[z,z]));
 const rows=[];let next=first,near="bridge",without;
 for(let t=1;t<=H;t++){
  assert.equal(new Set(x.arcs.flat()).size,4);
  if(t===next-1)without=x.arcs.map(a=>omitted(x.g,a));
  const result=advance(x);
  for(const [v,kids] of result.children){
   for(const w of kids.values())roots.set(w,roots.get(v));
   roots.delete(v);
  }
  const expected=t<first?(kind==="pause"?[0,+(t===1)]:[+(t===1),+(t===1||t===2)]):[+(t===next),+(t===next)];
  assert.deepEqual(result.turn,expected);
  if(t===next){
   const far=kind==="split"?"bridge":(near==="bridge"?"cap":"bridge");
   const blocks=certificate(x,near,far,Math.ceil(gap/2));
   assert.equal(gap,2*(blocks-1)-(far==="cap"?1:0));
   assert.deepEqual(without,Array(2).fill(+(near==="cap")));
   rows.push({kind,p,t,n:x.g.size,blocks,near,far,gap,omitB:without[0],omitA:without[1]});
   next+=gap;
   gap=2*gap-(kind==="pause"&&near==="cap"?1:0);
   near=far;
  }
 }
 validate(x);assert.equal(new Set(x.arcs.flat()).size,4);
 rewind(x,roots,original,start,H,rng(251001));
 return rows;
}
if(require.main===module){
 const rows=[...verify("split",3,5,6,32768),...verify("pause",4,4,5,32768)];
 fs.writeFileSync(path.join(__dirname,"witness.csv"),csv(rows));
 console.log(rows.length,"turns, structure, omissions and inverses OK");
}
module.exports={certificate};
