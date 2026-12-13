const fs=require('node:fs'),assert=require('node:assert/strict');
const src=fs.readFileSync('outputs/vagpaket.html','utf8');
let el={},document={getElementById(i){assert(el[i],i);return el[i]}};
for(const [,id] of src.matchAll(/ id="(\w+)"/g))el[id]={value:0,style:{},textContent:'',innerHTML:''};
el.scenario.value="dynamic";el.kick.value=3;
let cb=null,total=0;
el.trail.getBoundingClientRect=()=>({left:0,width:500});
el.trail.getContext=()=>({createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4)}),putImageData(img){assert(img.data.every((x,j)=>j%4!==3||x===255))}});
try{
const code=src.split('<script>')[1].split('</script>')[0];
new Function('document','setInterval','clearInterval',code)(document,f=>{cb=f;return 0},()=>{cb=null});
console.log(el.time.textContent,el.mass.textContent);
for(let s of ['dynamic','static','long','live','frozen','flat','restart','plus','minus','two','meet']){
 el.scenario.value=s;el.scenario.onchange();
 assert.equal(el.kick.hidden,s!=='meet');
 for(let k=0;k<(s==='meet'?7:1);k++){
  if(s==='meet'){el.kick.value=k;el.kick.onchange()}
  el.stage.onclick({clientX:250});assert.equal(+el.scrub.value,el.scrub.max/2);
  el.rewind.onclick();assert.equal(el.scrub.value,0);
  el.play.onclick();while(cb){cb()}
  assert.equal(el.scrub.value,el.scrub.max);
  for(let i=0;i<=el.scrub.max;i++){
   el.scrub.value=i;el.scrub.oninput();
   for(let v of ['ring','time','mass','metric','tip']) assert(!/NaN|undefined|Infinity/.test(el[v].innerHTML+el[v].textContent));
   if(s==='meet'&&k===3&&i===55){assert.equal(el.mass.textContent,'67,9 %');assert.equal(el.metric.textContent,'11,2 %')}
   total++;
  }
 }
}
console.log('Pass',total);
}catch(e){console.error(String(e).slice(0,320));process.exitCode=1}