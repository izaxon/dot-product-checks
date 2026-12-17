"use strict";
const {chromium}=require("playwright");
const {pathToFileURL}=require("node:url");
const assert=require("node:assert/strict"),path=require("node:path");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN||undefined});
 try{
  const page=await browser.newPage({viewport:{width:1020,height:1200}});
  const errors=[];page.on("pageerror",err=>errors.push(String(err)));
  await page.goto(pathToFileURL(path.resolve("docs/lasa-rummet.html")).href);
  await page.locator("main").screenshot({path:"docs/lasa-rummet.png"});
  for(const width of [1020,360]){
   await page.setViewportSize({width,height:890});
   for(const r of ["two","three"]){
    await page.click("#"+r);
    for(let i=0;i<2;i++){
     await page.click("#next");
     assert.equal(await page.locator("#a line").count()===await page.locator("#b line").count()&&
         await page.locator("#a circle").count()===await page.locator("#b circle").count(),r==="two");
     assert.equal(await page.locator("#bc b").innerText(),r==="two"?"1 fyrkant":"2 fyrkanter");
    }
   }
   await page.click("#play");await page.waitForFunction(()=>t%2===1);await page.click("#play");await page.click("#next");
   assert.equal(await page.locator("option").count(),55);
   await page.evaluate(()=>{
    for(const o of $("time").options){
     $("time").value=o.value;update();
     if(document.documentElement.scrollWidth>innerWidth||/undefined|NaN/.test(document.body.innerText))throw Error("layout");
    }
   });
  }
  assert.deepEqual(errors,[]);console.log("reader playback, radii, 55 times on two widths OK");
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
