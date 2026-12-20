"use strict";
const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1080,360]){
   const page=await browser.newPage({viewport:{width,height:960},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/samma-rytm.html")).href);
   const fit=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
       !/undefined|NaN/.test(document.querySelector(".pair").innerHTML)));
   await fit();
   for(const k of [0,1]){
    await page.selectOption("#rule",{index:k});
    await page.click("#step");
    assert.equal(await page.textContent("#count"),"1 / 52");
    const traces=await page.evaluate(()=>runs.map(r=>r.map(f=>f.s)));
    for(const trace of traces){
     assert.equal(trace.length,53);
     for(let i=1;i<trace.length;i++){
      const before=trace[i-1],after=trace[i];
      let d=0;
      for(let j=0;j<16;j++)d+=("01X2".indexOf(before[j])^"01X2".indexOf(after[j])).toString(2).split("1").length-1;
      assert.equal(d,1);
     }
     assert(trace[48].includes("2112")&&trace[52].includes("1221"));
    }
    await page.locator("#slider").press("End");
    assert.match(await page.textContent("#status"),/5–8.*13–16/);await fit();
    if(k&&process.env.PREVIEW)await page.screenshot({path:path.join(process.env.PREVIEW,"unified"+width+".png")});
    await page.click("#play");await page.waitForFunction(()=>pos>0&&pos<52);await page.click("#reset");
    assert.equal(await page.evaluate(()=>pos),0);
   }
   await page.selectOption("#rule",{index:2});
   assert(await page.isDisabled("#play"));await fit();
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
