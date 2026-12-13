// Compare with the previous real rotation model after recovery.
// Additional inputs for replay: one squared length, one nonzero sign,
// initial amplitudes, time step, viscosity and a common triad order.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {compile,init,integrator} from '../rotation/flow.mjs';
import {makeGate} from '../rotation/turn.mjs';
const read=n=>JSON.parse(fs.readFileSync(new URL(n+'.json',import.meta.url)));
const truth=read('truth'),input=read('input');
const key=(t,n)=>[t.i,t.j,t.k].sort((a,b)=>a-b).reduce((s,v)=>s*n+v,0);
const sorted=plan=>plan.gates.sort((p,q)=>key(p,plan.n)-key(q,plan.n));
function coeff(g,i){return i===g.i?g.A:i===g.j?g.B:g.C;}
function run({n,basis,gram:[a,b,c],search},caseId) {
  const {modes,seeds}=truth[caseId],ref=compile(modes);
  const inner=([x,y],[u,v])=>a*x*u+b*(x*v+y*u)+c*y*v;
  const sq=basis.map(p=>inner(p,p));
  const anchor=search.anchor[0],scale2=ref.weights[anchor]/sq[anchor];
  const weights=sq.map(t=>t*scale2);
  assert.deepEqual(weights,ref.weights);
  for(let i=0;i<n;i++)for(let j=0;j<i;j++){
    const [x,y]=modes[i],[u,v]=modes[j];
    assert.equal(Math.abs(inner(basis[i],basis[j])*scale2),Math.abs(x*u+y*v));
  }
  function build(hand){
    const map=new Map(basis.map((v,i)=>[v.join(','),i]));
    const gates=[];
    for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
      const [x,y]=basis[i],[u,v]=basis[j],cross=x*v-y*u;
      const k=map.get([x+u,y+v].join(','));
      if(k===undefined||!cross)continue;
      const lam=[weights[i],weights[j],weights[k]];
      const g=hand*scale2*Math.sqrt(a*c-b*b)*cross/Math.sqrt(lam[0]*lam[1]*lam[2]);
      gates.push(makeGate([i,j,k],lam,g));
    }
    const plan={n,gates,weights};sorted(plan);return plan;
  }
  sorted(ref);
  let plan=build(1);
  const orig=ref.gates[0];
  const hand=Math.sign(coeff(plan.gates[0],orig.i)*orig.A);
  if(hand<0)plan=build(hand);
  assert.equal(plan.gates.length,ref.gates.length);
  const full=[];
  for(const [t,g] of plan.gates.entries()){
    const f=ref.gates[t];
    assert.equal(key(g,n),key(f,n));
    for(const i of [g.i,g.j,g.k])assert.ok(coeff(g,i)===coeff(f,i));
    if(g.A*g.B*g.C)full.push([g.i,g.j,g.k].sort((a,b)=>a-b));
  }
  assert.deepEqual(full,input[caseId].triples);
  const x=init(ref,seeds),y=x.slice();
  const old=integrator(ref,.03,.005),fresh=integrator(plan,.03,.005);
  let peak=0;
  for(let r=1;r<=600;r++){
    old.step(x);fresh.step(y);
    peak=Math.max(peak,Math.hypot(...x.map((a,i)=>a-y[i]))/Math.hypot(...x));
  }
  assert(peak<1e-10);
  return {n,scale2,hand,calibration:ref.weights[anchor],pairChecks:n*(n-1)/2,
          coefficientChecks:3*ref.gates.length,steps:600,maxRelativeError:peak};
}
const data=read('recovered').map(run);
console.log(data);
fs.writeFileSync(new URL('check.json',import.meta.url),JSON.stringify(data,null,2));
