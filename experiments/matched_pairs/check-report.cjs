const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync('docs/tva-tal.html','utf8');
const el={},document={getElementById:id=>{assert.ok(el[id]);return el[id]}};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))el[id]={value:0,innerHTML:'',textContent:'',clientWidth:820,setAttribute(k,v){this[k]=v}};
el.mode.value='flat';el.time.value=13;el.time.max=33;
let tick;
new Function('document','window','setInterval','clearInterval',src.split('<script>')[1].split('</script>')[0])(document,{},fn=>{tick=fn;return 3},()=>{tick=null});
assert.equal(el.gap.textContent,'14,337 %');
assert.equal(el.a.textContent,'0,007841');
let n=0;
for(const width of [320,820]){
 el.chart.clientWidth=width;
 for(const mode of ['flat','bent','fixed','qOnly','uOnly','p','v']){
  el.mode.value=mode;el.mode.onchange();
  const reversal=['p','v'].includes(mode);
  assert.equal(el.seed.hidden,!reversal);
  for(let i=0;i<(reversal?30:1);i++){
   el.seed.value=i;el.seed.onchange();el.reset.onclick();el.play.onclick();
   for(let j=0;j<=33;j++){
    if(j)tick();
    assert.equal(+el.time.value,j);
    assert(!/NaN|undefined|Infinity/.test(el.chart.innerHTML+el.start.textContent+el.tip.textContent+el.gap.textContent));
    if(mode==='fixed' && j)assert.equal(el.gap.textContent,'0,000 %');
    if(mode==='flat' && j===33)assert.equal(el.gap.textContent,'19,397 %');
    n++;
   }
   assert.equal(tick,null);
  }
 }
}
console.log('PASS',n,'chart states and playback controls');
