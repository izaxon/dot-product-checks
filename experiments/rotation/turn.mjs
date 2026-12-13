// The same planar rotation is used for wave bonds, viscosity, and the scaled
// coordinate pair in a conservative triad. scale=1 is an ordinary rotation.
export function turn(a, i, j, c, s, scale = 1) {
  const x = a[i], y = a[j];
  a[i] = c*x - (s/scale)*y;
  a[j] = c*y + (s*scale)*x;
}

// A fresh auxiliary coordinate absorbs amplitude. Return the squared loss.
export function drain(a, i, aux, c, s) {
  a[aux] = 0;
  turn(a, i, aux, c, s);
  const loss = a[aux]**2;
  a[aux] = 0;
  return loss;
}

export function lossAngle(rateTimesStep) {
  if (!(rateTimesStep >= 0)) throw new RangeError('Damping requires forward time');
  return [Math.exp(-rateTimesStep), Math.sqrt(-Math.expm1(-2*rateTimesStep))];
}

// dx/dt = A*y*z, dy/dt = B*z*x, dz/dt = C*x*y.
// Put the largest and second largest |coefficient| in B and A. They have
// opposite signs. The smallest coefficient C controls the implicit update.
export function makeGate(indices, weights, coupling) {
  const [u,v,w] = weights;
  const g = [coupling*(v-w), coupling*(w-u), coupling*(u-v)];
  const order = [0,1,2].sort((a,b) => Math.abs(g[b])-Math.abs(g[a]));
  const [b,a,c] = order;
  if (!g[b]) return null;
  const A=g[a], B=g[b], C=g[c];
  const scale=Math.sqrt(-B/A);
  return {i:indices[a], j:indices[b], k:indices[c], A,B,C,scale,omega:B/scale};
}

// Implicit midpoint reduced to a scalar fixed point for the third midpoint.
// The local guard bounds |h|max(|A|,|B|,|C|)||a||_2 by 0.4. Reject on
// non-convergence instead of silently using an unconverged local step.
export function midpoint(a, gate, h) {
  const {i,j,k,A,B,C,scale,omega} = gate;
  const x=a[i], y=a[j], z=a[k];
  if (x===0 && y===0) return 0;
  const r2 = x*x+y*y+z*z;
  if (h*h*B*B*r2 > .16) throw new RangeError('Reduce the local step');
  const d = h*.5;
  let m=z;
  for (let it=1; it<=24; it++) {
    const t=d*omega*m, f=1/(1+t*t);
    const mx=(x+d*A*m*y)*f, my=(y+d*B*m*x)*f;
    const dz=h*C*mx*my, next=z+dz*.5;
    if (next===m || Math.abs(next-m)<=4*Number.EPSILON*Math.sqrt(r2)) {
      turn(a,i,j,(1-t*t)*f,2*t*f,scale);
      a[k]=z+dz;
      return it;
    }
    m=next;
  }
  throw new Error('Midpoint failed to converge');
}

// Control: compose two energy-preserving rotations with the correct
// infinitesimal generator. Their individual enstrophy changes need not cancel.
export function pairsOnly(a, gate, h) {
  const {i,j,k,A,C} = gate;
  let angle=-.5*h*A*a[k];
  turn(a,i,j,Math.cos(angle),Math.sin(angle));
  angle=h*C*a[i];
  turn(a,j,k,Math.cos(angle),Math.sin(angle));
  angle=-.5*h*A*a[k];
  turn(a,i,j,Math.cos(angle),Math.sin(angle));
  return 0;
}
