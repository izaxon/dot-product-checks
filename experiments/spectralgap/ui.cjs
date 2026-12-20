"use strict";
const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1080,360]){
   const page=await browser.newPage({viewport:{width,height:960},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/energi-och-rum.html")).href);
   const fit=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
       !/undefined|NaN/.test(document.querySelector("main").innerHTML)));
   await fit();
   const traces=await page.evaluate(()=>runs.map(seq=>seq.map(f=>f.s.map(v=>alpha[v]).join(""))));
   for(const t of [28,76,124])assert((traces[1][t]+traces[1][t]).includes("12021"));
   assert(/X[12]0[12]X/.test(traces[0][124]+traces[0][124]));
   await page.click("#step");await page.click("#play");await page.waitForFunction(()=>pos>=3);
   await page.click("#reset");await page.locator("#slider").press("End");await fit();
   for(const j of [0,1,2]){
    await page.locator("nav button").nth(j).click();
    if(j===1){
     await page.locator("#time").press("End");assert.equal(await page.textContent("#clock"),"t = 100");
     assert.equal(await page.locator("#R circle").count(),64);
    }
    if(j===2){
     await page.selectOption("#case","31");
     assert((await page.textContent("#reading")).includes("all tid"));
    }
    await fit();
    if(process.env.PREVIEW)await page.screenshot({path:path.join(process.env.PREVIEW,"closing"+width+"-"+j+".png")});
   }
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
