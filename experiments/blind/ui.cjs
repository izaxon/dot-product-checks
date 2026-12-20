"use strict";
const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1080,360]){
   const page=await browser.newPage({viewport:{width,height:960},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/fyra-utfall.html")).href);
   const fit=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
       !/undefined|NaN/.test(document.querySelector("svg").innerHTML)));
   await fit();
   if(process.env.PREVIEW)await page.screenshot({path:path.join(process.env.PREVIEW,"blind"+width+".png")});
   for(const k of [0,1,2,3]){
    await page.locator("#examples button").nth(k).click();
    await page.click("#step");
    const result=await page.evaluate(()=>{
     const {s}=frames.at(-1);
     return single.has(s)?single.get(s):s==="0".repeat(16)?2:3;
    });
    assert.equal(result,k);
    await page.locator("#slider").press("End");await fit();
    assert(await page.isDisabled("#step"));
    await page.click("#play");await page.waitForFunction(()=>pos>0&&pos<10);
    await page.click("#reset");assert.equal(await page.evaluate(()=>pos),0);
   }
   await page.click("#random");await page.waitForFunction(()=>pos>0&&mode===-1);await fit();
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
