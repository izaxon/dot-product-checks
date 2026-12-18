"use strict";
const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1080,360]){
   const page=await browser.newPage({viewport:{width,height:940},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/grenbyte.html")).href);
   const fit=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
       !/undefined|NaN/.test(document.querySelector('svg').innerHTML)));
   await fit();
   if(process.env.PREVIEW)await page.screenshot({path:path.join(process.env.PREVIEW,"gradient"+width+".png")});
   for(const kind of ["bit","tip","swap"]){
    await page.selectOption('#rule',kind);
    for(let i=0;i<(kind==="bit"?4:2);i++){await page.click('#guide');await fit()}
    assert.equal(await page.textContent('#title'),"Båda pekar utåt");
    await page.click('#back');assert(await page.isEnabled('#guide'));
   }
   assert.equal(await page.locator('#options button').count(),1);
   await page.click('#mutual');assert.equal(await page.locator('#options button').count(),2);
   await page.getByText(/^Gå från/).click();
   assert.equal(await page.textContent('#title'),"Förloppet avbröts");
   await page.click('#back');await page.click('#guide');
   assert.equal(await page.textContent('#title'),"Båda pekar utåt");
   await page.click('#restart');assert(await page.isDisabled('#back'));
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
