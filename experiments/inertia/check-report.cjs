const assert=require("node:assert/strict"),src=require("node:fs").readFileSync("docs/troghet.html","utf8");
const elm={},document={getElementById(id){assert(elm[id],id);return elm[id]}};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))elm[id]={value:0,innerHTML:'',textContent:'',clientWidth:820,setAttribute(k,v){this[k]=v},getBoundingClientRect(){return {left:0,width:this.clientWidth}}};
elm.seed.value=-1;elm.t.value=40;elm.mode.value='gap';
new Function("document","window",src.split("<script>")[1].split("</script>")[0])(document,{});
assert.deepEqual([elm.live,elm.replay,elm.frozen].map(x=>x.textContent),['0,692','−0,173','0,123']);
let n=0;
for(let width of [320,820]){
 elm.chart.clientWidth=width;
 for(let mode of ['ratio','gap']){
  elm.mode.value=mode;
  for(let seed=-1;seed<29;seed++){
   elm.seed.value=seed;
   elm.chart.onclick({clientX:width});
   assert.equal(elm.t.value,80);
   for(let i=0;i<=80;i++){
    elm.t.value=i;elm.t.oninput();
    assert(!/NaN|undefined|Infinity/.test(elm.chart.innerHTML+elm.live.textContent+elm.frozen.textContent+elm.replay.textContent));
    n++;
   }
  }
 }
}
console.log('PASS',n,'chart states');
