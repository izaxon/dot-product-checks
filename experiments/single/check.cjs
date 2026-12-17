"use strict";
const {chromium}=require("playwright");
const {pathToFileURL}=require("node:url");
const assert=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN||undefined});
 try{
  const page=await browser.newPage({viewport:{width:1070,height:1200}});
  const errors=[];page.on("pageerror",err=>errors.push(String(err)));
  await page.goto(pathToFileURL(path.resolve("docs/en-puls.html")).href);
  await page.locator("main").screenshot({path:"docs/en-puls.png"});
  const data=["long","bridge"].flatMap(f=>fs.readFileSync(path.join(__dirname,f+".csv"),"utf8").trim().split("\n").slice(1).map(l=>l.split(",")).filter(a=>["C","bridge"].includes(a[0])&&+a[2]<=28));
  await page.evaluate(rows=>{
   for(const a of rows){
    const {g}=simulation(+a[2],a[0]==="C");
    requireThat(Math.abs(measure(g)[0]-Number(a.at(-1)))<1e-8);
   }
   for(let t=0;t<=60;t++){
    draw(t);
    for(const id of ["left","right"]){
     const root=$(id);
     requireThat(root.querySelectorAll("line").length===9+t*3);
     requireThat(root.querySelectorAll("circle").length===6+t*2);
     requireThat(root.querySelectorAll("path").length===1);
     requireThat(!/undefined|NaN/.test(root.innerHTML));
     requireThat(+$(id==="left"?"ls":"rs").lastChild.lastChild.textContent===2+(id==="left"?Math.floor(t/2):0));
     const s=simulation(t,id==="left");requireThat(s.turns===(id==="left"?0:t));
     requireThat([...s.pos].every(([i,[x,y]])=>s.g.has(i)&&x>=0&&x<400&&y>=0&&y<320));
    }
   }
  },data);
  for(const width of [1070,360]){
   await page.setViewportSize({width,height:890});
   await page.click("#reset");await page.click("#play");
   await page.waitForFunction(()=>+document.getElementById("time").value>=1);
   await page.click("#play");await page.click("#next");await page.click("#back");
   for(const n of [4,12,28,60]){
    await page.click('[data-step="'+n+'"]');
    assert.equal(await page.locator("#time").inputValue(),String(n));
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   }
  }
  assert.deepEqual(errors,[]);console.log("122 states, distances, 2 widths, playback OK");
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
