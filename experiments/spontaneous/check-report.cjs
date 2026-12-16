const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN || undefined});
 try{
  const page=await browser.newPage({viewport:{width:1030,height:960},deviceScaleFactor:1.2});
  const errors=[];
  page.on('pageerror',err=>errors.push(String(err)));
  await page.goto(pathToFileURL(path.resolve('docs/spontana-par.html')).href);
  assert.equal(await page.locator('option').count(),48);
  assert.match(await page.locator('#info').textContent(),/11,75/);
  await page.locator('#overview').screenshot({path:'docs/spontana-par.png'});
  await page.click('#flip');
  assert.match(await page.locator('#info').textContent(),/12,00/);
  await page.click('#play');
  await page.waitForFunction(()=>Number(document.getElementById('frame').value)>2);
  await page.click('#play');
  for(const width of [1030,360]){
   await page.setViewportSize({width,height:890});
   await page.evaluate(()=>{
    for(const option of $('seed').options)for(let k of [0,1]){
     $('seed').value=option.value;rev=k;pick();
     for(let i of [0,+$('time').max]){
      $('time').value=i;plot();
      if(/NaN|undefined|Infinity/.test($('chart').innerHTML+$('values').textContent))throw Error(i);
      if($('chart').querySelectorAll('circle').length!==3)throw Error('circles');
     }
    }
   });
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  }
  assert.deepEqual(errors,[]);
  console.log('48 pairs, 96 directions, desktop + mobile widths OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
