const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync('docs/likformigt-falt.html','utf8');
const r=JSON.parse(fs.readFileSync('experiments/uniform_field/run96.json','utf8'));
const el={},document={getElementById:id=>el[id]};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))el[id]={value:0,innerHTML:'',textContent:'',clientWidth:820,setAttribute(k,v){this[k]=v}};
new Function("document","window",src.split("<script>")[1].split("</script>")[0])(document,{});
assert.equal(el.cv.textContent,'1,48 %');
assert.equal(el.kept.textContent,'30 / 30');
function equal(id,val){assert.ok(Math.abs(+el[id].textContent.replace('−','-').replace(',','.')-val)<.000006)}
let n=0;
for(const width of [320,820]){
 el.chart.clientWidth=width;
 for(let i=0;i<30;i++){
  el.seed.value=i;el.seed.onchange();
  equal('d',r.measured[0][i]);equal('j',r.flow[i]);
  el.zero.onclick();equal('j',0);equal('d',r.zeroResponse[i]);
  el.turn.onclick();equal('j',r.radius[i]);equal('d',0);
  el.reset.onclick();equal('j',r.flow[i]);
  for(let k=0;k<=40;k++){
   el.time.value=k;el.time.oninput();
   if(k===12)assert.equal(el.kept.textContent,'22 / 30');
   if(k===40)assert.equal(el.kept.textContent,'15 / 30');
   assert(!/NaN|undefined|Infinity/.test(el.chart.innerHTML+el.circle.innerHTML+el.cv.textContent));
   n++;
  }
 }
}
console.log('PASS',n,'chart states and phase controls');
