const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync('docs/tva-tal-med-minne.html','utf8');
const el={},document={getElementById:id=>{assert.ok(el[id]);return el[id]}};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))el[id]={value:0,innerHTML:'',textContent:'',clientWidth:820,setAttribute(k,v){this[k]=v}};
el.mode.value='zero';el.t.value=20;el.h.value=2;el.group.value='replica';
new Function('document','window',src.split('<script>')[1].split('</script>')[0])(document,{});
assert.equal(el.gain.textContent,'91,5 %');
assert.equal(el.a.textContent,'0,00016002');
assert.equal(el.b.textContent,'−0,00004861');
let n=0;
for(const group of ['replica','forecast'])for(let k=0;k<3;k++)for(let i=0;i<5;i++)for(let j=0;j<2;j++){
 el.group.value=group;el.noise.value=k;el.h.value=i;el.target.value=j;
 el.h.oninput();
 assert(!/NaN|undefined|Infinity/.test(el.bars.innerHTML+el.gain.textContent+el.length.textContent));
 assert.equal(el.bars.innerHTML.match(/class="bar"/g).length,4);
 if(group==='replica'&&k===0&&i===2&&j===1)assert.equal(el.gain.textContent,'87,4 %');
 n++;
}
for(const width of [320,820])for(const mode of ['zero','main'])for(let i=0;i<=20;i++){
 el.plot.clientWidth=width;el.mode.value=mode;el.t.value=i;el.t.oninput();
 assert(!/NaN|undefined|Infinity/.test(el.plot.innerHTML+el.a.textContent+el.b.textContent));n++;
}
console.log('PASS',n,'interactive states');
