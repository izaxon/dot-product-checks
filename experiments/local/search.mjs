// Kernels of all finite additive encodings of Z^2, in column Hermite form.
// Generators (a,0), (b,d). The returned integer numbers a coset.
export function address(x,y,{a,b,d}) {
  const t=Math.floor(y/d);
  return ((x-b*t)%a+a)%a+a*(y-d*t);
}
export function optimize(modes,strict=true){
  if (!modes.length || modes.length>255) throw RangeError('1..255 modes');
  const seen=new Set();
  for(const [x,y] of modes){
    if(!Number.isInteger(x)||!Number.isInteger(y)||Math.abs(x)>127||y>127||
       !(y>0||(y===0&&x>0))||seen.has(x+','+y))throw Error('Distinct canonical Int8 modes required');
    seen.add(x+','+y);
  }
  // Forbid any nonzero difference reducing to zero. Identify +/- witnesses.
  const bad=new Map();
  function add(x,y){
    if(x<0||(!x&&y<0)){x=-x;y=-y;}
    if(x||y)bad.set(1024*x+y,[x,y]);
  }
  for(const [i,[x,y]] of modes.entries())for(let j=i+1;j<modes.length;j++){
    const [u,v]=modes[j];
    add(x-u,y-v);
    if(strict&&x*v!==y*u) for(const [r,s] of modes)add(x+u-r,y+v-s);
  }
  const diffs=[...bad.values()].sort(([x,y],[u,v])=>x*x+y*y-u*u-v*v);
  let rejected=0;
  for(let size=modes.length;;size++){
    const winners=[];
    for(let d=1;d<=size;d++){
      if(size%d)continue;
      const a=size/d;
      next:for(let b=0;b<a;b++){
        for(let l=0;l<diffs.length;l++){
          const [x,y]=diffs[l];
          if(y%d===0&&(x-b*(y/d))%a===0){rejected++;continue next;}
        }
        winners.push({a,b,d});
      }
    }
    if(winners.length)return {size,winners,rejected,forbidden:diffs.length};
  }
}
