import {midpoint,lossAngle,drain} from '../rotation/turn.mjs';
import {projectedRule} from '../rotation/flow.mjs';
import {address,optimize} from './search.mjs';

// Setup only. Keep neither the forbidden differences nor any triads.
// The example supports all have a cyclic optimum with d=1.
export function encode(modes,strict){
  const best=optimize(modes,strict), form=best.winners.find(w=>w.d===1);
  if(!form || best.size>65535)throw Error('Runtime requires cyclic x-generator and <=65535 slots');
  const n=modes.length, x=new Int8Array(n), y=new Int8Array(n);
  const slot=new Uint8Array(best.size).fill(255);
  const id=best.size<=256?new Uint8Array(n):new Uint16Array(n);
  for(const [i,[u,v]] of modes.entries()){
    x[i]=u;y[i]=v;
    id[i]=address(u,v,form);slot[id[i]]=i;
  }
  return {x,y,id,slot,strict,bytes:x.byteLength+y.byteLength+id.byteLength+slot.byteLength};
}

// One reusable scratch record, stable sorting network matches makeGate.
function gate(t,i,j,k,u,v,w,cross){
  const f=cross/Math.sqrt(u*v*w);
  let b=f*(v-w),a=f*(w-u),c=f*(u-v),tmp;
  if(Math.abs(b)<Math.abs(a)){tmp=b;b=a;a=tmp;tmp=i;i=j;j=tmp;}
  if(Math.abs(a)<Math.abs(c)){tmp=a;a=c;c=tmp;tmp=j;j=k;k=tmp;}
  if(Math.abs(b)<Math.abs(a)){tmp=b;b=a;a=tmp;tmp=i;i=j;j=tmp;}
  t.i=j;t.j=i;t.k=k;t.A=a;t.B=b;t.C=c;
  t.scale=Math.sqrt(-b/a);t.omega=b/t.scale;
}

export function simulate(domain,complex,nu,h){
  const {x,y,id,slot,strict}=domain, n=domain.n??x.length;
  const weights=[];
  if(domain.rows){
    for(let v=0;v<domain.lo.length;v++)
      for(let u=domain.lo[v];u<=domain.hi[v];u++)weights.push(u*u+v*v);
  } else for(let i=0;i<n;i++)weights.push(x[i]**2+y[i]**2);
  if(complex)weights.push(...weights);
  if(nu<0)throw RangeError('Negative viscosity');
  const loss=nu?weights.map(v=>lossAngle(nu*v*h/2)):null;
  const ledger={heat:0,enstrophyLoss:0,maxIterations:0};
  const t={i:0,j:0,k:0,A:0,B:0,C:0,scale:0,omega:0};
  const local={...t,i:0,j:1,k:2}, g={i:0,j:0,k:0,n,local,c:0,si:0,sj:0,sk:0};
  const projected=projectedRule();
  function halfLoss(a){
    if(!loss)return;
    for(let i=0;i<weights.length;i++){
      const [c,s]=loss[i],q=drain(a,i,weights.length,c,s);
      ledger.heat+=q;ledger.enstrophyLoss+=weights[i]*q;
    }
  }
  function visit(a,dir,inspect){
    let it=ledger.maxIterations;
    function apply(i,j,k,cross){
        if(inspect){inspect(i,j,k);return;}
        gate(t,i,j,k,weights[i],weights[j],weights[k],cross);
        if(!complex){it=Math.max(it,midpoint(a,t,h/2));return;}
        local.A=t.A*4/3;local.B=t.B*4/3;local.C=t.C*4/3;
        local.scale=t.scale;local.omega=t.omega*4/3;
        g.i=t.i;g.j=t.j;g.k=t.k;
        for(let l=dir===1?0:2;l>=0&&l<=2;l+=dir){
          const v=(l===0?0:l===1?1:-1)*Math.sqrt(3)/2;
          g.c=l===0?1:-.5;g.si=t.i===k?-v:v;g.sj=t.j===k?-v:v;g.sk=t.k===k?-v:v;
          it=Math.max(it,projected(a,g,h/2));
        }
    }
    if(domain.rows) sweepRows(domain,dir,apply);
    else for(let i=dir===1?0:n-2;i>=0&&i<n-1;i+=dir){
      for(let j=dir===1?i+1:n-1;j>i&&j<n;j+=dir){
        const cross=x[i]*y[j]-x[j]*y[i];
        if(!cross)continue;
        const s=id[i]+id[j],k=slot[s>=slot.length?s-slot.length:s];
        if(k===255||(!strict&&(x[i]+x[j]!==x[k]||y[i]+y[j]!==y[k])))continue;
        apply(i,j,k,cross);
      }
    }
    ledger.maxIterations=it;
  }
  function step(a){halfLoss(a);visit(a,1);visit(a,-1);halfLoss(a);}
  return {step,ledger,weights,inspect:fn=>visit(null,1,fn)};
}


// Orders the state by (y,x). Contains no mode list and no index permutation.
// A missing row is encoded by lo>hi. Interior holes are rejected.
export const byRow=([x,y],[u,v])=>y-v||x-u;
export function intervals(modes){
  const n=modes.length;
  if(!n||n>255)throw RangeError('1..255 modes');
  const sorted=modes.toSorted(byRow);
  for(const [x,y] of sorted)if(!Number.isInteger(x)||!Number.isInteger(y)||
     Math.abs(x)>127||y<0||y>127||(!y&&x<=0))throw Error('Invalid mode');
  const m=1+sorted.at(-1)[1];
  const lo=new Int8Array(m).fill(1),hi=new Int8Array(m),start=new Uint8Array(m);
  for(const [i,[x,y]] of sorted.entries()){
    if(lo[y]>hi[y]){start[y]=i;lo[y]=x;}
    else if(x!==hi[y]+1)throw Error('Hole or duplicate inside row');
    hi[y]=x;
  }
  return {rows:true,n,lo,hi,start,bytes:3*m};
}
function sweepRows({lo,hi,start},dir,apply){
  const m=lo.length;
  // q_y >= p_y and p_y + q_y < m. Intersect the x intervals of
  // the source row q and the target row translated back by p.
  for(let y=dir===1?0:m-1;y>=0&&y<m;y+=dir){
    for(let x=dir===1?lo[y]:hi[y];x>=lo[y]&&x<=hi[y];x+=dir){
      const i=start[y]+x-lo[y];
      for(let v=dir===1?y:m-1-y;v>=y&&v<m-y;v+=dir){
        const w=y+v;
        const low=Math.max(v===y?x+1:lo[v],lo[w]-x),high=Math.min(hi[v],hi[w]-x);
        const j0=start[v]-lo[v],k0=start[w]-lo[w]+x;
        for(let u=dir===1?low:high;u>=low&&u<=high;u+=dir){
          const cross=x*v-y*u;
          if(cross)apply(i,j0+u,k0+u,cross);
        }
      }
    }
  }
}
