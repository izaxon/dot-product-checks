const assert=require("node:assert/strict"),src=require("node:fs").readFileSync("docs/vaxelverkan.html","utf8");
const elm={},document={getElementById(id){assert(elm[id],id);return elm[id]}};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))elm[id]={value:0,innerHTML:'',textContent:'',clientWidth:820,setAttribute(k,v){this[k]=v}};
elm.d.value=10;elm.setup.value="flat";elm.t.value=80;let cb=null;
new Function("document","window","setInterval","clearInterval",src.split("<script>")[1].split("</script>")[0])(document,{},fn=>{cb=fn;return 3},()=>{cb=null});
assert.equal(elm.gap.textContent,'6,63 platser');
let n=0;
for(let width of [320,820]){
 elm.view.clientWidth=width;
 for(let mode of ['flat','relaxed']){
  elm.setup.value=mode;
  for(let d of [8,10,12,16,24]){
   elm.d.value=d;elm.d.onchange();elm.reset.onclick();
   assert.equal(elm.gap.textContent,d+',00 platser');
   elm.play.onclick();
   for(let j=0;j<=100;j++){
    if(j)cb();
    assert.equal(+elm.t.value,j);
    assert(!/NaN|undefined|Infinity/.test(elm.view.innerHTML+elm.gap.textContent+elm.detail.textContent));
    assert.equal(elm.solo.textContent,d+' platser');
    n++;
   }
   assert.equal(cb,null);
  }
 }
}
console.log('PASS',n,'chart states');
