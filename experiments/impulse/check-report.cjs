const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN || undefined});
 try{
  const page=await browser.newPage({viewport:{width:1030,height:1000},deviceScaleFactor:1.4});
  const errors=[];
  page.on('pageerror',err=>errors.push(String(err)));
  await page.goto(pathToFileURL(path.resolve('docs/knuff-utan-minne.html')).href);
  assert.equal(await page.locator('option').count(),32);
  assert.deepEqual(await page.evaluate(()=>hits),[28,28,1,1]);
  assert.match(await page.locator('#caption').textContent(),/104 %/);
  await page.locator('#overview').screenshot({path:'docs/knuff-utan-minne.png'});
  for(const width of [1030,360]){
   await page.setViewportSize({width,height:890});
   await page.evaluate(()=>{
     for(let i=-1;i<31;i++){
       $('seed').value=i;
       for(let j of [0,32,72]){
         $('time').value=j;draw();
         if(/NaN|undefined|Infinity/.test($('plot').innerHTML+$('caption').textContent))throw Error(i);
         if($('plot').querySelectorAll('circle').length!==4)throw Error('circles');
       }
     }
   });
   await page.click('#miss');
   assert.match(await page.locator('#caption').textContent(),/240227/);
   await page.click('#k1');
   assert.equal(await page.locator('circle').count(),3);
   await page.click('#reset');
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  }
  assert.deepEqual(errors,[]);
  console.log('OK: 31 seeds, median, 360 and 1030 px');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
