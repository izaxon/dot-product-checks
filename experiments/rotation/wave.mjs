import {buildGeometry, createInitialState} from '../../docs/quantum3d-model.js';
import {turn, lossAngle, drain} from './turn.mjs';
import fs from 'node:fs';
import path from 'node:path';

export function lattice(offset,tilt) {
  const options={n:32, mode:'complex', experiment:'double', wavelength:12,
    sourceOffsetZ:offset,phaseTiltZ:tilt,absorbers:true};
  const geom=buildGeometry(options), {n,mask,detectorRate,edgeRate,h}=geom;
  const initial=createInitialState(options,geom), a=new Float64Array(initial.length+1);
  a.set(initial);
  const dt=.06, pairs=[], damped=[];
  for(const stride of [1,n,n*n]) for(const parity of [0,1]){
    const p=[];
    for(let i=0;i<mask.length;i++) {
      const coord=Math.floor(i/stride)%n;
      if(coord<n-1 && coord%2===parity && mask[i] && mask[i+stride]) p.push(4*i);
    }
    const theta=dt/(h*h)*(pairs.length===5?1:.5);
    pairs.push([Int32Array.from(p),4*stride,Math.cos(theta),Math.sin(theta)]);
  }
  pairs.push(...pairs.slice(0,5).reverse());
  for(let i=0;i<mask.length;i++) {
    const gamma=detectorRate[i]+edgeRate[i];
    if(gamma>0) {
      const [c,s]=lossAngle(dt*gamma/2);
      damped.push({j:4*i,c,s,d:detectorRate[i]/gamma,e:edgeRate[i]/gamma});
    }
  }
  function halfLoss() {
    for(let l=0;l<damped.length;l++) {
      const {j,c,s,d,e}=damped[l];
      const q=drain(a,j,initial.length,c,s)+drain(a,j+1,initial.length,c,s);
      a[j+2]+=q*d;
      a[j+3]+=q*e;
    }
  }
  function step(){
    halfLoss();
    for(let l=0;l<pairs.length;l++){
      const [ids,stride,c,s]=pairs[l];
      for(let j=0;j<ids.length;j++){
        const i=ids[j], k=i+stride;
        turn(a,i,k+1,c,s);
        turn(a,k,i+1,c,s);
      }
    }
    halfLoss();
  }
  return {a,step};
}

export function waveAudit(directory) {
  const metadata=JSON.parse(fs.readFileSync(path.join(directory,'metadata.json'),'utf8'));
  if(metadata.dt!==.06||metadata.n!==32)throw new Error('Expected the 32³ dt=0.06 reference');
  return metadata.cases.map(item=>{
    const {a,step}=lattice(item.sourceOffsetZ,item.phaseTiltZ);
    let count=0;
    const checks=item.snapshots.map(row=>{
      while(count<Math.round(row.t/.06)){step();count++;}
      const bytes=fs.readFileSync(path.join(directory,row.file));
      const ref=new Float64Array(bytes.buffer,bytes.byteOffset,bytes.byteLength/8);
      if(ref.length!==a.length-1)throw new Error('Reference length mismatch');
      let mass=0,detected=0,escaped=0,err=0,norm=0,detL1=0,lostL1=0;
      for(let i=0;i<ref.length;i+=4) {
        mass+=a[i]**2+a[i+1]**2; detected+=a[i+2]; escaped+=a[i+3];
        err+=(a[i]-ref[i])**2+(a[i+1]-ref[i+1])**2;
        norm+=ref[i]**2+ref[i+1]**2;
        detL1+=Math.abs(a[i+2]-ref[i+2]); lostL1+=Math.abs(a[i+3]-ref[i+3]);
      }
      return {time:row.t,mass,detected,escaped,balance:Math.abs(mass+detected+escaped-1),
        waveRelativeL2:Math.sqrt(err/norm),detectorAbsoluteL1:detL1,escapeAbsoluteL1:lostL1};
    });
    return {id:item.id,checks};
  });
}
