import assert from 'node:assert/strict';
import fs from 'node:fs';
import {compile,compileThree,integrator,init,projectedRule,invariants} from '../rotation/flow.mjs';
import {lattice} from '../rotation/wave.mjs';
import {generated,layer} from './wave.mjs';
import {buildGeometry} from '../../docs/quantum3d-model.js';
import {encode,simulate,intervals,byRow} from './flow.mjs';
import {optimize} from './search.mjs';
const source=JSON.parse(fs.readFileSync(new URL('../rotation/results.json',import.meta.url))).flows;
const rows=[0,1,2,4].map(i=>source[i]);
const h=.005,nu=.03;
function equal(a,b){
  assert.equal(Buffer.compare(Buffer.from(a.buffer),Buffer.from(b.buffer)),0);
}
function measure(runners,steps){
  const times=runners.map(()=>[]);
  for(let round=-2;round<9;round++)for(let j=0;j<runners.length;j++){
    const i=(j+round+runners.length)%runners.length,fn=runners[i]();
    const t=performance.now();
    for(let k=0;k<steps;k++)fn();
    const ms=(performance.now()-t)/steps;
    if(round>=0)times[i].push(ms);
  }
  return times.map(ms=>({median:ms.toSorted((a,b)=>a-b)[4],ms}));
}
function flow({modes,seeds,complex,gateCount}){
  const ref=complex?compileThree(modes):compile(modes),n=modes.length;
  assert.equal(ref.gates.length,gateCount);
  const old=()=>integrator(ref,nu,h,complex?projectedRule():undefined);
  const domains=[true,false].map(flag=>encode(modes,flag));
  const sorted=modes.toSorted(byRow);
  const reordered=complex?compileThree(sorted):compile(sorted);
  const oldSorted=()=>integrator(reordered,nu,h,complex?projectedRule():undefined);
  const baseline=old(), a=init(ref,seeds),b=init(reordered,seeds),control=oldSorted();
  const permutation=modes.map(([x,y])=>sorted.findIndex(([u,v])=>x===u&&y===v));
  let orderError=0;
  domains.push(intervals(modes));
  const solvers=domains.map(domain=>simulate(domain,complex,nu,h));
  const states=solvers.map((_,i)=>i===2?b.slice():a.slice());
  for(let t=0;t<600;t++){
    baseline.step(a);control.step(b);
    let sum=0,norm=0;
    for(let i=0;i<a.length-1;i++){
      sum+=(a[i]-b[permutation[i%n]+(i>=n?n:0)])**2;norm+=a[i]**2;
    }
    orderError=Math.max(orderError,Math.sqrt(sum/norm));
    solvers.forEach((s,i)=>{s.step(states[i]);equal(i===2?b:a,states[i]);assert.deepEqual(s.ledger,(i===2?control:baseline).ledger);});
  }
  const time=measure([old,...domains.map(d=>()=>simulate(d,complex,nu,h)),oldSorted].map((make,i)=>()=>{
    const s=make(),z=init(i>=3?reordered:ref,seeds);return ()=>s.step(z);
  }),n===19?600:n===47?180:complex?30:70);
  const closed=domains.map(d=>{
    const plan=d.rows?reordered:ref,z=init(plan,seeds),start=z.slice(),base=invariants(z,plan.weights);
    let drift=0;
    for(const dt of [h,-h]){
      const {step}=simulate(d,complex,0,dt);
      for(let j=0;j<200;j++){
        step(z);
        const {E,Z}=invariants(z,plan.weights);
        drift=Math.max(drift,Math.abs(E/base.E-1),Math.abs(Z/base.Z-1));
      }
    }
    const error=Math.hypot(...z.map((v,i)=>v-start[i]))/Math.hypot(...start);
    assert(drift<1e-10&&error<1e-10);
    return {drift,error};
  });
  const result={n,complex,gateCount,stepsChecked:600,orderError,time,closed,bytes:domains.map(d=>d.bytes),
    minimums:[true,false].map(strict=>optimize(modes,strict))};
  console.log(n,complex,orderError,time.map(t=>t.median),closed[0],result.bytes);
  return result;
}
function wave(){
  const {mask}=buildGeometry({n:32,experiment:'double'});
  const counts=[];
  for(let l=0;l<6;l++){
    const s=32**(l>>1),expected=[],got=[];
    for(let i=0;i<mask.length;i++){
      const c=Math.floor(i/s)%32;
      if(c<31&&c%2===l%2&&mask[i]&&mask[i+s])expected.push(i);
    }
    layer(null,l,(i,k)=>{assert.equal(k,i+s);got.push(i);});
    assert.deepEqual(got,expected); counts.push(got.length);
  }
  const cases=[[0,0],[8,.14]].map(([offset,tilt])=>{
    const a=lattice(offset,tilt),b=generated(offset,tilt);
    equal(a.a,b.a);
    for(let t=0;t<1200;t++){a.step();b.step();equal(a.a,b.a);}
    let total=0;
    for(let i=0;i<b.a.length-1;i+=4)total+=b.a[i]**2+b.a[i+1]**2+b.a[i+2]+b.a[i+3];
    assert(Math.abs(total-1)<1e-10);
    return {offset,tilt,stepsChecked:1200,total};
  });
  const time=measure([()=>lattice(8,.14).step,()=>generated(8,.14).step],32);
  console.log(counts,cases,time.map(t=>t.median));
  return {counts,cases,time};
}
const result={runtime:process.version,platform:process.platform,arch:process.arch,flow:rows.map(flow),wave:wave()};
fs.writeFileSync(new URL('./results.json',import.meta.url),JSON.stringify(result,null,2)+'\n');

