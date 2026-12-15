const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync('docs/svag-puls.html','utf8');
const el={},document={getElementById:id=>{assert.ok(el[id]);return el[id]}};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))el[id]={value:0,innerHTML:'',textContent:'',clientWidth:820,setAttribute(k,v){this[k]=v}};
el.ring.value='32';el.scheme.value='echo';el.noise.value=1;el.level.value=11;
new Function('document','window',src.split('<script>')[1].split('</script>')[0])(document,{});
assert.equal(el.prob.textContent,'99,948 %');
assert.equal(el.shift.textContent,'0,8649 %');
let n=0;
for(const width of [320,820])for(const ring of ['32','30'])for(const scheme of ['bare','undo','echo','fit','local'])for(let k=0;k<4;k++){
 el.ring.value=ring;el.scheme.value=scheme;el.noise.value=k;el.plot.clientWidth=width;
 for(let i=0;i<18;i++){
  el.level.value=i;el.level.oninput();
  assert(!/NaN|undefined|Infinity/.test(el.plot.innerHTML+el.prob.textContent+el.shift.textContent+el.peak.textContent+el.res.textContent));
  assert.equal(el.plot.innerHTML.match(/polyline/g).length,2);
  n++;
 }
 el.off.onclick();assert.equal(el.prob.textContent,'50,000 %');assert.equal(el.shift.textContent,'0,0000 %');
 el.first.onclick();assert.ok(el.level.value>0);
 if(ring==='32'&&scheme==='echo'&&k===1)assert.equal(el.level.value,11);
}
console.log('PASS',n,'interactive states');
