import {turn,midpoint,makeGate,lossAngle,drain} from './turn.mjs';

// Each canonical wavevector is in the positive y half-plane, or on y=0,x>0.
// A signed triad up to overall inversion has exactly one relation p+q=k
// between three canonical representatives. x_k = omega_k / |k|.
export function compile(modes, complex=false) {
  const n=modes.length, map=new Map(), weights=[];
  for (const [i,[x,y]] of modes.entries()) {
    if (!Number.isInteger(x)||!Number.isInteger(y)||!(y>0||(!y&&x>0))||map.has(x+','+y))
      throw new Error('Expected distinct canonical integer modes');
    map.set(x+','+y,i);
    weights.push(x*x+y*y);
  }
  const gates=[];
  for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) {
    const [x,y]=modes[i], [u,v]=modes[j];
    const k=map.get((x+u)+','+(y+v)), cross=x*v-y*u;
    if (k===undefined || !cross) continue;
    const lambda=[weights[i],weights[j],weights[k]];
    const g=cross/Math.sqrt(lambda[0]*lambda[1]*lambda[2]);
    function add(a,b,c,sign) {
      const gate=makeGate([a,b,c],lambda,g*sign);
      if (gate) gates.push(gate);
    }
    add(i,j,k,1);
    // Expand conj(b)*c, conj(a)*c and a*b in real components.
    if(complex) {
      add(i,j+n,k+n,1);
      add(i+n,j,k+n,1);
      add(i+n,j+n,k,-1);
    }
  }
  return {modes,n,complex,gates,weights:complex?weights.concat(weights):weights};
}

export function init(plan,seeds) {
  const {n,weights,complex,modes}=plan;
  const a=new Float64Array(weights.length+1);
  for (const [x,y,amp,phase=0] of seeds) {
    const i=modes.findIndex(([u,v])=>x===u&&y===v);
    if(i===-1 || (!complex && phase!==0)) throw new Error('Seed cannot be represented');
    const r=amp/(2*Math.sqrt(weights[i]));
    a[i]+=r*Math.cos(phase);
    if(complex) a[i+n]+=r*Math.sin(phase);
  }
  return a;
}

export function invariants(a,weights) {
  let E=0,Z=0;
  for(let i=0;i<weights.length;i++){
    const q=a[i]*a[i];
    E+=q; Z+=weights[i]*q;
  }
  return {E,Z};
}

export function integrator(plan,nu,h,rule=midpoint) {
  const {weights,gates}=plan;
  if(nu<0) throw new RangeError('Negative viscosity');
  const factors=nu?weights.map(v=>lossAngle(nu*v*h/2)):null;
  const ledger={heat:0,enstrophyLoss:0,maxIterations:0};
  function halfLoss(a) {
    if(!factors) return;
    for(let i=0;i<weights.length;i++) {
      const [c,s]=factors[i];
      const q=drain(a,i,weights.length,c,s);
      ledger.heat+=q;
      ledger.enstrophyLoss+=weights[i]*q;
    }
  }
  function step(a) {
    halfLoss(a);
    if(plan.groups){sweep(a,plan,h/2,ledger);halfLoss(a);return;}
    for(let j=0;j<gates.length;j++)
      ledger.maxIterations=Math.max(ledger.maxIterations,rule(a,gates[j],h/2));
    for(let j=gates.length-1;j>=0;j--)
      ledger.maxIterations=Math.max(ledger.maxIterations,rule(a,gates[j],h/2));
    halfLoss(a);
  }
  return {step,ledger};
}

// Minimal real product decomposition of Re(a b conj(c)).
// Each term acts on just three real projections. The conjugated leg has
// the opposite orientation. Only add the increments to avoid accumulating
// roundoff in the orthogonal (spectator) projections.
export function compileThree(modes) {
  const real=compile(modes,false);
  const gates=[];
  for(const g of real.gates){
    const ids=[g.i,g.j,g.k];
    const vectors=ids.map(i=>modes[i]);
    const target=vectors.findIndex(([x,y],t)=>
      x===vectors[(t+1)%3][0]+vectors[(t+2)%3][0] &&
      y===vectors[(t+1)%3][1]+vectors[(t+2)%3][1]);
    if(target<0) throw new Error('Invalid Fourier relation');
    const local={i:0,j:1,k:2,A:g.A*4/3,B:g.B*4/3,C:g.C*4/3,
                 scale:g.scale,omega:g.omega*4/3};
    for(const sign of [0,1,-1]){
      const v=sign*Math.sqrt(3)/2;
      gates.push({i:g.i,j:g.j,k:g.k,n:real.n,c:sign===0?1:-.5,
        si:target===0?-v:v,sj:target===1?-v:v,sk:target===2?-v:v,local});
    }
  }
  return {...real,complex:true,weights:real.weights.concat(real.weights),gates};
}

export function projectedRule(){
  const p=new Float64Array(3);
  return function three(a,g,h){
    const {i,j,k,n,c,si,sj,sk,local}=g;
    const x=c*a[i]+si*a[i+n], y=c*a[j]+sj*a[j+n], z=c*a[k]+sk*a[k+n];
    p[0]=x; p[1]=y; p[2]=z;
    const count=midpoint(p,local,h);
    const dx=p[0]-x, dy=p[1]-y, dz=p[2]-z;
    a[i]+=c*dx; a[i+n]+=si*dx;
    a[j]+=c*dy; a[j+n]+=sj*dy;
    a[k]+=c*dz; a[k+n]+=sk*dz;
    return count;
  };
}

// Preserve each projected vector field, but regroup compatible axes so a
// single basis change can serve many interactions. Ordering changes the
// finite-step splitting, so this version needs a separate accuracy audit.
export function compileGrouped(modes){
  const plan=compileThree(modes), groups=[{basis:new Map(),terms:[]}];
  for(const g of plan.gates) {
    const {i,j,k,si,sj,sk,local}=g;
    const term={...local,i,j,k};
    if(g.c===1){ groups[0].terms.push(term); continue; }
    const assignments=[[i,si],[j,sj],[k,sk]];
    let best=null, score=-1;
    for(let p=1;p<groups.length;p++) {
      const row=groups[p];
      if(assignments.some(([v,s])=>row.basis.has(v)&&row.basis.get(v)!==s)) continue;
      const reuse=assignments.filter(([v])=>row.basis.has(v)).length;
      if(reuse>score){best=row;score=reuse;}
      if(reuse===3)break;
    }
    if(!best){best={basis:new Map(),terms:[]};groups.push(best);}
    for(const [v,s] of assignments)best.basis.set(v,s);
    best.terms.push(term);
  }
  // Track each mode's current phase between groups. All orientation
  // differences are 0 or ±120 degrees. Unwind in exact reverse order.
  const current=new Float64Array(plan.n);
  let changes=0;
  for(const row of groups){
    row.changes=[];
    for(const [v,s] of row.basis){
      if(current[v]===s)continue;
      row.changes.push({v,s:current[v]===0?-s:s});
      current[v]=s;
      changes++;
    }
    delete row.basis;
  }
  return {...plan,gates:groups.flatMap(g=>g.terms),groups,changes};
}

function sweep(a,plan,t,ledger){
  const {groups,n}=plan;
  let it=ledger.maxIterations;
  for(let l=0;l<groups.length;l++){
    const {changes,terms}=groups[l];
    for(let r=0;r<changes.length;r++){
      const {v,s}=changes[r]; turn(a,v,v+n,-.5,s);
    }
    for(let r=0;r<terms.length;r++)it=Math.max(it,midpoint(a,terms[r],t));
  }
  for(let l=groups.length-1;l>=0;l--){
    const {changes,terms}=groups[l];
    for(let r=terms.length-1;r>=0;r--)it=Math.max(it,midpoint(a,terms[r],t));
    for(let r=changes.length-1;r>=0;r--){
      const {v,s}=changes[r]; turn(a,v,v+n,-.5,-s);
    }
  }
  ledger.maxIterations=it;
}
