// Standalone cross-checks. No datasets, imported project code or dependencies.
// Run with node experiments/audit/check.cjs
"use strict";

function check(condition, message) {
  if (!condition) throw new Error(message);
}

// Study 08. Sum ordered zero-sum quartets directly. Scale 2*dM3/dt
// by 65, a common denominator of 1/|p|^2 on this particular support.
function cubic(useAlternative, count) {
  const support = [[1,0],[0,1],[1,2],[-2,-3]].slice(0,count)
    .flatMap(([x,y]) => [[x,y],[-x,-y]]);
  const weight = ([x,y]) => 65 / (x*x+y*y);
  let total = 0;
  for (const p of support) for (const q of support)
    for (const r of support) for (const s of support) {
      if (p[0]+q[0]+r[0]+s[0] || p[1]+q[1]+r[1]+s[1]) continue;
      const det = p[0]*q[1]-p[1]*q[0];
      const factor = useAlternative && det%3===0 ? 2 : 1;
      total += 3*factor*det*(weight(q)-weight(p));
    }
  check(Number.isSafeInteger(total), "quartet scaling");
  return total;
}

// Study 11. All 64 possible edge sets among four neighbours of a hub.
// Verify the common invariant subspace (hub value, common leaf value).
function hub() {
  const edges = [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]];
  for (let mask=0; mask<64; ++mask) {
    for (const x of [[1,0,0,0,0],[0,1,1,1,1]]) {
      const y = [0,0,0,0,0];
      function link(a,b) { y[a]+=x[a]-x[b]; y[b]+=x[b]-x[a]; }
      for (let j=1; j<=4; ++j) link(0,j);
      edges.forEach(([i,j],k) => { if (mask & (1<<k)) link(i,j); });
      check(y[0]===4*(x[0]-x[1]) && y.slice(1).every(v=>v===x[1]-x[0]), "hub");
    }
  }
  return 64;
}

// Study 23. Work directly on signed positions, without building a codebook.
// A mask and its complement partition a set identically.
function decisionTree() {
  const states = [];
  for (let a=0;a<16;a++) for (let b=a+1;b<16;b++)
    for (const x of [-1,1]) for (const y of [-1,1])
      states.push({a:1<<a,b:1<<b,x,y});
  const answer = (h,m) => ((m&h.a ? -h.x : h.x)+(m&h.b ? -h.y : h.y))/2;
  const hist = {};
  function visit(set,d) {
    if (!set.length) return;
    if (set.length===1) { hist[d]=(hist[d]||0)+1; return; }
    let best=set.length**2, pick=-1;
    for (let m=0;m<32768;m++) {
      let neg=0,pos=0;
      for (const h of set) {
        const v=answer(h,m);
        if (v<0) neg++;
        if (v>0) pos++;
      }
      const cost=neg**2+pos**2+(set.length-neg-pos)**2;
      if (cost<best) { best=cost; pick=m; }
    }
    check(pick>=0,"indistinguishable states");
    for (const v of [-1,0,1]) visit(set.filter(h=>answer(h,pick)===v),d+1);
  }
  visit(states,0);
  let remaining=Infinity;
  for (let k=0;k<=16;k++) remaining=Math.min(remaining,k*(k-1)+(16-k)*(15-k));
  check(remaining>3**4,"lower bound");
  check(hist[5]===64 && hist[6]===266 && hist[7]===150 &&
        Object.values(hist).reduce((a,b)=>a+b,0)===states.length,"depths");
  return {remaining,hist};
}

// Study 24A, before the simulation. Check the derivative of the
// instantaneous law on a cosine and the sign of the dynamic roots.
function linearModes() {
  const solve = s => {
    let q=6*s;
    for (let i=0;i<15;i++)
      q-=(q*Math.cosh(q)**2-6*s)/(Math.cosh(q)**2*(1+2*q*Math.tanh(q)));
    check(Math.abs(q*Math.cosh(q)**2-6*s)<1e-13,"static residual");
    return q;
  };
  const q=solve(2/32), A=1/Math.cosh(q)**2, B=1+2*q*Math.tanh(q);
  const gamma=q*A/B, rates=[];
  let error=0;
  for (let m=1;m<=16;m++) {
    const k=2*Math.PI*m/32, l=4*Math.sin(k/2)**2;
    const discriminant=(l*l-4*B)**2+32*l*q*A;
    const largerRoot=(-(l*l+4*B)+Math.sqrt(discriminant))/2;
    const r2=l*(2*gamma-l);
    check((largerRoot>0)===(m<4) && (r2>0)===(m<4),"unstable modes");
    if (r2>0) rates.push(Math.sqrt(r2));
    // Full edge flux at column zero, divided by the unperturbed
    // top amplitude. Neighbours are equal for this perturbation.
    function f(h) {
      const u=1+h, v=1+h*Math.cos(k);
      return 2*(u-v)*(1-.5*Math.tanh(solve((u-v)**2/64)))+
        (Math.tanh(q)-Math.tanh(solve(2*u*u/32)))*u;
    }
    const derivative=(f(1e-5)-f(-1e-5))/2e-5;
    error=Math.max(error,Math.abs(derivative-(l-2*gamma)));
  }
  check(error<1e-8,"linearization");
  return {rates,error};
}

function verify() {
  const scaled=[cubic(false,4),cubic(true,3),cubic(true,4)];
  check(scaled.join(",")==="0,0,4320","cubic moment");
  return {scaledBy130:scaled,hubGraphs:hub(),tree:decisionTree(),modes:linearModes()};
}

if (typeof module!=="undefined" && require.main===module) console.log(verify());
