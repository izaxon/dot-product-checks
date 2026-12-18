"use strict";
const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1080,360]){
   const page=await browser.newPage({viewport:{width,height:940},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/sluten-vag.html")).href);
   await page.click('#cold');assert.equal(await page.locator("svg circle").count(),2);
   await page.click('#cold');await page.click('[data-i="4"]');
   assert.equal(await page.locator("svg circle").count(),20);
   await page.click('#one');assert.equal(await page.locator("svg circle").count(),22);
   if(process.env.PREVIEW)await page.screenshot({path:path.join(process.env.PREVIEW,"loop"+width+".png")});
   await page.click('#back');await page.click('[data-i="8"]');
   await page.click('[data-i="11"]');await page.click('#one');
   assert(await page.isDisabled('#cold'));
   for(let j=0;j<7;j++)await page.click('#next');
   assert.deepEqual(await page.locator("tbody tr td:last-child").allTextContents(),["–","7","14","28","56","112","224"]);
   assert(await page.isDisabled('#next'));
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
     !/undefined|NaN/.test(document.querySelector('svg').innerHTML)));
   await page.click('[data-i="0"]');assert(await page.isDisabled('#back'));
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
