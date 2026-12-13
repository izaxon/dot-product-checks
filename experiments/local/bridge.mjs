import assert from 'node:assert/strict';
import fs from 'node:fs';
import {compile} from '../rotation/flow.mjs';
import {midpoint} from '../rotation/turn.mjs';
import {generated,layer} from './wave.mjs';

// A genuine equal-shell triad from the 100-mode support. Compile once.
// In physical order X,Y,Z the field is (-2.2 YZ,2.2 XZ,0).
const triad=[[1,2],[-1,2],[0,4]];
const {modes}=JSON.parse(fs.readFileSync(new URL('../rotation/results.json',import.meta.url))).flows[2];
for(const [x,y] of triad)assert(modes.some(([u,v])=>x===u&&y===v));
const plan=compile(triad),gate=plan.gates[0];
assert.equal(plan.gates.length,1);
assert.deepEqual([gate.i,gate.j,gate.k,gate.A,gate.B,gate.C],[1,0,2,2.2,-2.2,0]);
const scratch=new Float64Array([0,0,1]);
function propagate(a,l){
  const theta=.06/4*(l===5?1:.5);
  const dt=2*Math.tan(theta/2)/gate.A;
  function pair(i,j){
    scratch[0]=a[i];scratch[1]=a[j];
    midpoint(scratch,gate,dt);
    a[i]=scratch[0];a[j]=scratch[1];
  }
  layer(a,l,(i,k)=>{
    pair(4*i,4*k+1);
    pair(4*k,4*i+1);
  });
  assert.equal(scratch[2],1);
}
const cases=[];
for(const [offset,tilt] of [[0,0],[8,.14]]){
  const ref=generated(offset,tilt),trial=generated(offset,tilt,propagate);
  let maxL2=0,maxL1=0,maxAbs=0;
  for(let step=1;step<=1200;step++){
    ref.step();trial.step();
    let err=0,norm=0,loss=0;
    for(let i=0;i<ref.a.length-1;i+=4){
      const x=ref.a[i]-trial.a[i],y=ref.a[i+1]-trial.a[i+1];
      err+=x*x+y*y;norm+=ref.a[i]**2+ref.a[i+1]**2;
      maxAbs=Math.max(maxAbs,Math.abs(x),Math.abs(y));
      loss+=Math.abs(ref.a[i+2]-trial.a[i+2])+Math.abs(ref.a[i+3]-trial.a[i+3]);
    }
    maxL2=Math.max(maxL2,Math.sqrt(err/norm));maxL1=Math.max(maxL1,loss);
  }
  assert(maxL2<1e-10&&maxL1<1e-10);
  cases.push({offset,tilt,steps:1200,maxL2,maxL1,maxAbs});
  console.log(cases.at(-1));
}
fs.writeFileSync(new URL('./bridge.json',import.meta.url),JSON.stringify({triad,gate,cases},null,2)+'\n');
