"use strict";
const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1080,360]){
   const page=await browser.newPage({viewport:{width,height:960},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/en-bit-i-taget.html")).href);
   const fit=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
       !/undefined|NaN/.test(document.querySelector('svg').innerHTML)));
   await fit();
   if(process.env.PREVIEW)await page.screenshot({path:path.join(process.env.PREVIEW,"relay"+width+".png")});
   for(const k of [0,1]){
    await page.selectOption("#rule",{index:k});
    for(const d of [0,1]){
     await page.selectOption("#start",{index:d});
     const before=await page.textContent("#word");
     await page.click("#step");
     const words=await page.evaluate(n=>{
      const list=[$("word").textContent];
      while(list.length<n){tick();list.push($("word").textContent)}
      return list;
     },k?4:6);
     assert.equal(words.at(-1),d?before.slice(2)+" "+before[0]:before.at(-1)+" "+before.slice(0,-2));
     assert.equal(words.some(w=>w.includes("X")),!!k);
    }
    await page.selectOption("#start",{index:2});
    await page.evaluate(()=>{for(let j=0;j<40;j++)tick()});
    assert(await page.isDisabled("#step"));await fit();
    await page.selectOption("#start",{index:3});if(!k){await page.click("#step");assert.equal(await page.textContent("#word"),Array(16).fill(0).join(" "))}assert(await page.isDisabled("#play"));
    await page.selectOption("#start",{index:0});
    await page.click("#play");await page.waitForFunction(()=>count>0);await page.click("#reset");
    assert.equal(await page.evaluate(()=>count),0);
   }
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
