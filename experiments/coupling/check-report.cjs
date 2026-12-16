const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN || undefined});
 try{
  const page=await browser.newPage({viewport:{width:1030,height:960},deviceScaleFactor:1.35});
  const errors=[];
  page.on('pageerror',err=>errors.push(String(err)));
  await page.goto(pathToFileURL(path.resolve('docs/tva-paket.html')).href);
  assert.equal(await page.locator('option').count(),6);
  assert.match(await page.locator('#values').textContent(),/0,05533/);
  assert.match(await page.locator('#values').textContent(),/0,00913/);
  await page.locator('#overview').screenshot({path:'docs/tva-paket.png'});
  await page.evaluate(()=>{
    for(const key of Object.keys(d)){
      if(d[key].length!==32*81*3)throw Error(key);
      for(let j=0;j<=80;j++){
        if(Math.max(...series(key,j,1).delta.map(Math.abs))>1.e-9)throw Error('replay');
      }
    }
  });
  for(const width of [1030,360]){
   await page.setViewportSize({width,height:890});
   await page.click('#res');
   await page.evaluate(()=>{
     for(const key of Object.keys(d)){
       $('setup').value=key;
       for(let i=0;i<=32;i++)for(let j of [0,40,80]){
         $('time').value=j;$('phase').value=i;draw();
         if(/NaN|undefined|Infinity/.test($('plot').innerHTML+$('values').textContent))throw Error(i);
         if($('plot').querySelectorAll('circle').length!==3)throw Error('circles');
       }
     }
   });
   await page.click('#reset');
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  }
  assert.deepEqual(errors,[]);
  console.log('OK: 6 settings, replay at 81 times, 360 and 1030 px');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
