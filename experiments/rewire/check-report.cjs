"use strict";
const {chromium}=require("playwright");
const assert=require("node:assert/strict");
const {pathToFileURL}=require("node:url");
const path=require("node:path");
const {Net}=require("./engine.cjs");
const {ring}=require("../branches/graph.cjs");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN||undefined});
 try{
  const page=await browser.newPage({viewport:{width:1080,height:1100}});
  const errors=[];
  page.on("pageerror",err=>errors.push(String(err)));
  await page.goto(pathToFileURL(path.resolve("docs/vagen-som-skrivs.html")).href);
  await page.locator("#main").screenshot({path:"docs/vagen-som-skrivs.png"});
  await page.click("#reset");await page.click("#play");
  await page.waitForFunction(()=>Number(document.getElementById("t").value)>0);
  await page.click("#play");
  for(const width of [1080,360]){
   await page.setViewportSize({width,height:890});
   for(const n of [15,16,31,32,63,64]){
    await page.selectOption("#size",String(n));
    const net=new Net(ring(n,true),[[0,1],[n,n+1],[n-6,n-5]]);
    const states=[];
    for(let t=0;t<=2*n;t++){
     const swapped=[];
     for(let i=0;i<n;i++)if(net.has(i,n+(i+1)%n))swapped.push(i);
     states.push(swapped);net.step();
    }
    await page.evaluate(({n,states})=>{
     for(let t=0;t<=2*n;t++){
      draw(t);
      const svg=$("live"), lines=svg.querySelectorAll("line");
      if(lines.length!==3*n||svg.querySelectorAll("circle").length!==2*n+3)throw Error(n);
      for(let i=0;i<n;i++)if((lines[3*i+1].getAttribute("stroke")==="#64c6fa")!==states[t].includes(i))throw Error("links");
      if(/NaN|undefined/.test(svg.innerHTML))throw Error(t);
     }
    },{n,states});
    await page.click("#first");await page.click("#cross");
    assert.equal(await page.locator("#t").inputValue(),"8");
    await page.click("#last");
    assert.equal(await page.locator("#t").inputValue(),String(n*2));
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   }
   for(const n of [64,128,256,512]){
    await page.selectOption("#n",String(n));
    assert.equal(await page.locator("#results tr").count(),3);
   }
  }
  assert.deepEqual(errors,[]);
  console.log("448 states at two widths, playback, links and scale choices OK");
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
