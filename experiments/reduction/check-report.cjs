const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROME_BIN || undefined});
  try {
    const page=await browser.newPage({viewport:{width:1030,height:940},deviceScaleFactor:1.5});
    const errors=[];
    page.on('pageerror',e=>errors.push(String(e)));
    await page.goto(pathToFileURL(path.resolve('docs/utan-kantminne.html')).href);
    assert.equal(await page.locator('circle').count(),64);
    assert.equal(await page.locator('select option').count(),64);
    assert.equal(await page.locator('.panel').count(),4);
    await page.evaluate(()=>{
      for(let i=0;i<64;i++){
        draw(i);
        if(!document.getElementById('result').textContent.includes(String(240100+i)) ||
           /NaN|undefined|Infinity/.test(document.getElementById('charts').innerHTML))throw Error(i);
        for(const m of data) if(m.curves.length!==64*801)throw Error('missing data');
      }
      draw(4);
    });
    await page.locator('#overview').screenshot({path:'docs/utan-kantminne.png'});
    for(const width of [1030,360]){
      await page.setViewportSize({width,height:840});
      for(let k=0;k<4;k++){
        await page.locator('button').nth(k).click();
        assert.equal(await page.evaluate(()=>group(+document.getElementById('seed').value)),k);
      }
      await page.selectOption('#seed','63');
      assert.match(await page.locator('#result').textContent(),/240163/);
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    }
    assert.deepEqual(errors,[]);
    console.log('OK: 64 seeds, four controls, 360 and 1030 px');
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
