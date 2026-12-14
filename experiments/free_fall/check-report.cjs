const assert=require("node:assert/strict"),src=require("node:fs").readFileSync("docs/fritt-fall.html","utf8");
const elm={},document={getElementById(id){assert(elm[id],id);return elm[id]}};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))elm[id]={value:0,innerHTML:'',textContent:'',clientWidth:820,setAttribute(k,v){this[k]=v}};
elm.type.value=1;elm.field.value='live';elm.time.max=elm.time.value=30;let cb=null;
new Function("document","window","setInterval","clearInterval",src.split("<script>")[1].split("</script>")[0])(document,{},fn=>{cb=fn;return 3},()=>{cb=null});
assert.equal(elm.a.textContent,'0,0587');assert.equal(elm.b.textContent,'0,0917');
let n=0;
for(const width of [320,820]){
 elm.chart.clientWidth=width;
 for(const mode of [1,3])for(const field of ['live','held']){
  elm.type.value=mode;elm.field.value=field;
  elm.type.onchange();elm.reset.onclick();elm.play.onclick();
  for(let j=0;j<=elm.time.max;j++){
   if(j)cb();
   assert.equal(+elm.time.value,j);
   assert(!/NaN|undefined|Infinity/.test(elm.chart.innerHTML+elm.a.textContent+elm.b.textContent));
   n++;
  }
  assert.equal(elm.a.textContent.startsWith('−'),mode===3);
  assert.equal(cb,null);
 }
}
console.log('PASS',n,'chart states');
