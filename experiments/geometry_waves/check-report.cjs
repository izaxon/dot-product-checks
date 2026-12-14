const assert=require("node:assert/strict"),src=require("node:fs").readFileSync("docs/geometrivagor.html","utf8");
const elm={},document={getElementById(id){assert(elm[id],id);return elm[id]}};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))elm[id]={value:0,innerHTML:'',textContent:'',clientWidth:820,setAttribute(k,v){this[k]=v}};
elm.mode.value='pair';let cb=null;
new Function("document","window","setInterval","clearInterval",src.split("<script>")[1].split("</script>")[0])(document,{},fn=>{cb=fn;return 3},()=>{cb=null});
assert.equal(elm.a.textContent,'10,81 %');
let n=0;
for(const width of [320,820]){
 elm.chart.clientWidth=width;
 for(const mode of ['pair','pulse','static']){
  elm.mode.value=mode;elm.mode.onchange();
  if(mode==='pulse')assert.equal(elm.b.textContent,'3,119');
  if(mode==='static')assert.equal(elm.b.textContent,'0,31253');
  for(let k=0;k<(mode==='static'?2:3);k++){
   elm.setting.value=k;elm.setting.onchange();elm.reset.onclick();elm.play.onclick();
   for(let j=0;j<=elm.time.max;j++){
    if(j)cb();
    assert.equal(+elm.time.value,j);
    assert(!/NaN|undefined|Infinity/.test(elm.chart.innerHTML+elm.a.textContent+elm.b.textContent+elm.tip.textContent));
    n++;
   }
   assert.equal(cb,null);
  }
 }
}
console.log('PASS',n,'chart states');
