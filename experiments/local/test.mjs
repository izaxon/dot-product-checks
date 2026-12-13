import assert from 'node:assert/strict';
import fs from 'node:fs';
import {encode,simulate,intervals,byRow} from './flow.mjs';
import {optimize} from './search.mjs';
const data=JSON.parse(fs.readFileSync(new URL('../rotation/results.json',import.meta.url))).flows;

// Independent verifier: enumerate sublattices by generators and test every
// query directly in the quotient, without the forbidden difference set.
function verify(modes,strict,max){
  const n=modes.length,slots=new Int16Array(max),labels=new Int32Array(n);
  const x=modes.map(m=>m[0]),y=modes.map(m=>m[1]);
  const out=[];
  let tested=0;
  for(let size=n;size<=max;size++)for(let a=1;a<=size;a++){
    if(size%a)continue;
    const d=size/a;
    candidate:for(let b=0;b<a;b++){
      tested++;
      slots.fill(-1);
      const index=(u,v)=>{
        while(v>=d){u-=b;v-=d;}
        return (u%a+a)%a+v*a;
      };
      for(let i=0;i<n;i++){
        const key=index(x[i],y[i]);
        if(slots[key]!==-1)continue candidate;
        slots[key]=i;labels[i]=key;
      }
      if(strict)for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
        if(x[i]*y[j]===y[i]*x[j])continue;
        const k=slots[index(labels[i]%a+labels[j]%a,Math.floor(labels[i]/a)+Math.floor(labels[j]/a))];
        if(k!==-1&&(x[i]+x[j]!==x[k]||y[i]+y[j]!==y[k]))continue candidate;
      }
      assert.equal(size,max);
      out.push({a,b,d});
    }
  }
  return {out,tested};
}

function check(modes,domain){
  const expected=[],actual=[];
  for(const [i,[x,y]] of modes.entries())for(let j=i+1;j<modes.length;j++){
    const [u,v]=modes[j],k=modes.findIndex(([r,s])=>r===x+u&&s===y+v);
    if(k>=0&&x*v!==u*y)expected.push([i,j,k]);
  }
  simulate(domain,false,0,.005).inspect((...args)=>actual.push(args));
  assert.deepEqual(actual,expected);
  return actual.length;
}
for(const {modes,gateCount} of data.slice(0,3)){
  for(const strict of [true,false]){
    const {size,winners,rejected}=optimize(modes,strict);
    const {out,tested}=verify(modes,strict,size);
    assert.deepEqual(out,winners.toSorted((w,z)=>w.a-z.a));
    assert.equal(tested,rejected+winners.length);
    assert.equal(check(modes,encode(modes,strict)),gateCount);
    console.log({n:modes.length,strict,size,winners,tested});
  }
  assert.equal(check(modes.toSorted(byRow),intervals(modes)),gateCount);
}
assert.throws(()=>intervals([[2,1],[4,1]]));
assert.throws(()=>encode([[1,0],[1,0]],true));
for(const [x,count] of [[2,1],[-2,0]]){
  const modes=[[1,0],[1,2],[x,2]];
  assert.equal(check(modes,encode(modes,true)),count);
}
// Test the row algorithm on varied shapes, including missing rows.
let seed=151;
function draw(n){seed=(1664525*seed+1013904223)>>>0;return seed%n;}
for(let t=0;t<150;t++){
  const modes=[[1,0]];
  for(let y=1;y<=8;y++){
    const x0=draw(13)-6,n=draw(9);
    for(let i=0;i<n;i++)modes.push([x0+i,y]);
  }
  check(modes,intervals(modes));
}
console.log('All checks passed');

