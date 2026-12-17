const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN||undefined});
 try{
  const page=await browser.newPage({viewport:{width:1160,height:950}});
  const errors=[];
  page.on('pageerror',err=>errors.push(String(err)));
  await page.setContent('<body style="margin:0">'+fs.readFileSync('docs/rorligt-minne.svg','utf8')+'</body>');
  assert(await page.locator('svg path').count()>100);
  if(process.env.PREVIEW)await page.locator('svg').screenshot({path:'experiments/moving-memory/preview.png'});
  await page.goto(pathToFileURL(path.resolve('docs/rorligt-minne.html')).href);
  await page.click('#restart');
  await page.click('#play');
  await page.waitForFunction(()=>Number(document.getElementById('time').value)>0);
  await page.click('#play');
  const csv=fs.readFileSync('experiments/moving-memory/examples.csv','utf8').trim().split(/\r?\n/).slice(1).map(s=>s.split(','));
  for(const width of [1160,360]){
   await page.setViewportSize({width,height:900});
   for(const rule of ['2','1','0'])for(const stage of ['read','right','write']){
    await page.selectOption('#rule',rule);await page.selectOption('#stage',stage);
    const out=await page.evaluate(()=>{
     const fmt=x=>x.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(([p,d])=>p+(d>0?'R':'L')).join(' ');
     const end=tracks.map(({states,base})=>{
      const last=states.at(-1),ref=base.at(-1);
      const signal=last.filter(([p,d])=>p*d>=16&&!ref.some(([q,v])=>p==q&&d==v));
      return [fmt(signal),fmt(last.filter(([p])=>Math.abs(p)<16))];
     });
     for(let i=0;i<=$('time').max;i++){
      set(i);
      if(/NaN|undefined/.test($('tracks').innerHTML))throw Error(i);
     }
     return end;
    });
    if(stage!='write'){
     const free=stage=='read'?'40R':'-40L';
     assert.deepEqual(out[0],[free,'']);
     for(let j=1;j<=2;j++){
      const row=csv.find(r=>r[0]==rule&&r[3]==63+j&&r[4]==(stage=='read'?'L':'R'));
      assert.deepEqual(out[j],rule=='0'?[free,'']:row.slice(6,8));
     }
    }
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   }
  }
  assert.deepEqual(errors,[]);
  console.log('SVG, 9 scenarios, all 8 archived probes, desktop + mobile widths OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
