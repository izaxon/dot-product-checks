const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1150,360,768]){
   const page=await browser.newPage({viewport:{width,height:960},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   page.on('request',req=>{if(!req.url().startsWith('file:'))errors.push(req.url())});
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/vagen-valjer-grannar.html")).href);
   const fit=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
       !/undefined|NaN/.test(document.querySelector("main").innerHTML)));
   await fit();
   assert.equal(await page.locator("#paired tr").count(),3);
   assert.match(await page.textContent("#score"),/189 av 192/);
   assert(await page.evaluate(()=>frames.every(f=>f.edges.length===192&&
     f.ref===f.edges.filter(([i,j])=>data.signs[i]!==data.signs[j]).length)));
   if(process.env.PREVIEW)await page.screenshot({path:path.join(process.env.PREVIEW,"elastic"+width+".png"),fullPage:true});
   await page.click('#circle');await fit();
   await page.click('#end');assert.match(await page.textContent("#score"),/181 av 192/);
   await page.check('#fresh');assert.match(await page.textContent("#score"),/3 av 12/);
   await page.click('#field');assert(await page.isDisabled('#fresh'));await fit();
   await page.click('#matrix');await page.check('#shuffle');
   assert.match(await page.textContent("#score"),/93 av 192/);
   await page.uncheck('#shuffle');
   await page.locator("#time").press("Home");assert.match(await page.textContent("#score"),/95 av 192/);
   await page.click('#play');await page.waitForFunction(()=>+document.getElementById('time').value>0);
   await page.click('#play');await page.click('#read');
   assert.equal(await page.textContent("#clock"),"t = 96,5");
   await page.click("summary");await fit();assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
