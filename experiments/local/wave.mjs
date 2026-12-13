import {buildGeometry, createInitialState} from '../../docs/quantum3d-model.js';
import {turn, lossAngle, drain} from '../rotation/turn.mjs';

// Specialised to the n=32 double slit with default widths. In one layer
// pairs are disjoint, so it is safe to change the order within a layer.
function hole(y,z){
  return z>=11&&z<=20&&((y>=11&&y<=13)||(y>=18&&y<=20));
}
export function layer(a,l,inspect){
  const axis=l>>1,p=l&1, stride=4<<(5*axis);
  const angle=.06/4*(l===5?1:.5),c=Math.cos(angle),s=Math.sin(angle);
  for(let z=axis===2?p:0;z<(axis===2?31:32);z+=axis===2?2:1){
    for(let y=axis===1?p:0;y<(axis===1?31:32);y+=axis===1?2:1){
      const base=128*(y+32*z);
      const open=hole(y,z)&&hole(y+(axis===1),z+(axis===2));
      // A closed wall excludes x=12, or the x-bond starting at 12-parity.
      const skip=axis===0?12-p:12, inc=axis===0?8:4;
      for(let piece=0;piece<(open?1:2);piece++){
        const start=piece?base+4*skip+inc:base+(axis===0?4*p:0);
        const end=base+4*(open||piece?(axis===0?31:32):skip);
        for(let i=start;i<end;i+=inc){
          const k=i+stride;
          if(inspect){inspect(i/4,k/4);continue;}
          turn(a,i,k+1,c,s);turn(a,k,i+1,c,s);
        }
      }
    }
  }
}

export function generated(offset,tilt,propagate=layer){
  const options={n:32,mode:'complex',experiment:'double',wavelength:12,
    sourceOffsetZ:offset,phaseTiltZ:tilt,absorbers:true};
  const geom=buildGeometry(options), {detectorRate,edgeRate}=geom;
  const initial=createInitialState(options,geom),aux=initial.length,a=new Float64Array(aux+1);
  a.set(initial);
  const damped=[];
  for(let i=0;i<detectorRate.length;i++){
    const gamma=detectorRate[i]+edgeRate[i];
    if(gamma>0){
      const [c,s]=lossAngle(.06*gamma/2);
      damped.push({j:4*i,c,s,d:detectorRate[i]/gamma,e:edgeRate[i]/gamma});
    }
  }
  function halfLoss(){
    for(let l=0;l<damped.length;l++){
      const {j,c,s,d,e}=damped[l];
      const q=drain(a,j,aux,c,s)+drain(a,j+1,aux,c,s);
      a[j+2]+=q*d;a[j+3]+=q*e;
    }
  }
  function step(){
    halfLoss();
    for(let l=0;l<11;l++)propagate(a,l<=5?l:10-l);
    halfLoss();
  }
  return {a,step};
}

