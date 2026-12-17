const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN || undefined});
 try{
  const page=await browser.newPage({viewport:{width:1030,height:920}});
  const errors=[];
  page.on('pageerror',err=>errors.push(String(err)));
  const url=file=>pathToFileURL(path.resolve('docs/'+file)).href;
  await page.setContent('<body style="margin:0">'+require('node:fs').readFileSync('docs/tre-pulser.svg','utf8')+'</body>');
  assert.equal(await page.locator('circle').count(),4);
  if(process.env.PREVIEW)await page.locator('svg').screenshot({path:'experiments/bits/preview.png',timeout:4500});
  await page.goto(url('tre-pulser.html'));
  await page.click('#restart');
  await page.click('#play');
  await page.waitForFunction(()=>Number(document.getElementById('t').value)>0);
  await page.click('#play');
  for(const width of [1030,360]){
   await page.setViewportSize({width,height:900});
   for(let j=0;j<4;j++)for(let mode=0;mode<3;mode++){
    await page.selectOption('#example',{index:j});
    await page.selectOption('#mode',{index:mode});
    const p=await page.evaluate(()=>period);
    if(p){
      const state=()=>page.evaluate(()=>frames[+$('t').value]);
      const old=await state();
      await page.click('#jump');
      assert.deepEqual(await state(),old);
    }
    const last=await page.evaluate(()=>frames.at(-1));
    if(mode||j==1||j==2)assert.equal(last[0]|last[1],0);
    if(mode==1)assert.equal(last[2],0);
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    assert(!/NaN|undefined/.test(await page.locator('#map').innerHTML()));
   }
  }
  assert.deepEqual(errors,[]);
  console.log('SVG and all 12 cases at both widths OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
