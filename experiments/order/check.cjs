"use strict";
const {chromium}=require("playwright");
const {pathToFileURL}=require("node:url");
const assert=require("node:assert/strict");
const path=require("node:path");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN||undefined});
 try{
  const page=await browser.newPage({viewport:{width:980,height:1300}});
  const errors=[];page.on("pageerror",err=>errors.push(String(err)));
  await page.goto(pathToFileURL(path.resolve("docs/natets-minne.html")).href);
  await page.locator("main").screenshot({path:"docs/natets-minne.png"});
  for(const width of [980,360]){
   await page.setViewportSize({width,height:890});
   for(const n of [128,256,512,1024]){
    await page.selectOption("#size",String(n));
    assert.equal(await page.locator("#results tr").count(),4);
    assert.equal(await page.locator("#dots button").count(),n>=512?48:0);
    assert.match(await page.locator("#detail").innerText(),/100,0/);
    await page.locator("#chart button").last().click();
    assert((await page.locator("#detail").innerText()).includes(String(2*n)));
    if(n>=512){
     await page.locator("#dots button").last().click();
     assert((await page.locator("#seed").innerText()).includes("250647"));
     assert.equal(await page.locator("#pos").innerText(),(n===512?"43":"46")+" av 48");
    }
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&!/NaN|undefined/.test(document.body.innerText)));
   }
  }
  assert.deepEqual(errors,[]);console.log("reader OK");
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
