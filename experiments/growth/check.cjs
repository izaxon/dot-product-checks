"use strict";
const {chromium}=require("playwright");
const {pathToFileURL}=require("node:url");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN||undefined});
 try{
  const page=await browser.newPage({viewport:{width:1070,height:1000}});
  const errors=[];page.on("pageerror",err=>errors.push(String(err)));
  await page.goto(pathToFileURL(path.resolve("docs/vaxande-rum.html")).href);
  await page.locator("main").screenshot({path:"docs/vaxande-rum.png"});
  const table=fs.readFileSync(path.join(__dirname,"orbits.csv"),"utf8").trim().split("\n").slice(1).map(l=>l.split(","));
  await page.evaluate(rows=>{
   for(const [m,,,n,k,,u,first,series] of rows){
    const frames=create(+m),f=frames[6];
    if(f.g.n!==+n||f.g.x.reduce((a,b)=>a+b,0)!==+k||frames.map(r=>r.g.n).join("/")!==series)throw Error(m);
    if(predict(+m).join()!==f.ids.filter(i=>i>=0).join())throw Error("predict "+m);
    for(const frame of frames)if(!frame.xy.every(a=>a.every(([x,y])=>x>=0&&x<730&&y>=0&&y<620)))throw Error("bounds");
   }
  },table);
  for(const width of [1070,360]){
   await page.setViewportSize({width,height:890});
   await page.selectOption("#preset","7");await page.click("#reverse");
   assert.equal(await page.locator("#mask").innerText(),"584");
   await page.click("#reset");await page.click("#play");
   await page.waitForFunction(()=>document.getElementById("time").value==="1");
   await page.click("#play");
   for(const m of [7,584,1,129,4095,0]){
    await page.selectOption("#preset",String(m));
    await page.click("#next");await page.click("#back");
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   }
   await page.locator("#bits button").first().click();
   assert.equal(await page.locator("#mask").innerText(),"1");
  }
  assert.deepEqual(errors,[]);console.log(table.length,"classes, two widths, playback, reverse and bit selection OK");
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
