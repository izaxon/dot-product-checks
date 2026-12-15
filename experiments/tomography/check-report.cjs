const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync('docs/dold-geometri.html','utf8');
const el={},document={getElementById:id=>{assert.ok(el[id]);return el[id]}};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))el[id]={value:0,innerHTML:'',textContent:'',clientWidth:820,setAttribute(k,v){this[k]=v}};
el.type.value='adaptive';
new Function('document','window',src.split('<script>')[1].split('</script>')[0])(document,{});
assert.equal(el.error.textContent,'0,00781');
for(const width of [320,820])for(let i=0;i<96;i++){
 el.plot.clientWidth=width;el.map.value=i;el.map.oninput();
 assert(!/NaN|undefined|Infinity/.test(el.plot.innerHTML+el.error.textContent+el.largest.textContent));
 assert.equal(el.plot.innerHTML.match(/polyline/g).length,2);
}
el.worst.onclick();assert.equal(el.map.value,93);
for(const method of ['adaptive','fixed']){
 el.type.value=method;
 let max=0;
 for(let i=0;i<480;i++){
  el.pair.value=i;el.pair.oninput();
  assert.equal(el.left.textContent,480);
  let k=0;
  while(!el.next.disabled){
   assert(++k<=8);el.next.onclick();
   assert(!/NaN|undefined|Infinity/.test(el.mask.innerHTML+el.result.textContent));
  }
  assert.equal(el.left.textContent,1);
  assert.equal(el.result.textContent.match(/Plats/g).length,2);
  max=Math.max(k,max);
 }
 assert.equal(max,method==='adaptive'?7:8);
}
console.log('PASS 192 charts and 960 complete measurement paths');
