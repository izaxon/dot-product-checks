const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1080,360]){
   const page=await browser.newPage({viewport:{width,height:960},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/utan-motfas.html")).href);
   const fit=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
       !/undefined|NaN/.test(document.querySelector("main").innerHTML)));
   await fit();
   assert.equal(await page.locator("td.pass").count(),3);
   assert.match(await page.textContent("#limit"),/46,32/);
   if(process.env.PREVIEW)await page.screenshot({path:path.join(process.env.PREVIEW,"unpaired"+width+".png"),fullPage:true});
   for(let j=1;j<=7;j++){await page.selectOption("#compare",String(j));await fit()}
   await page.locator("#time").press("End");assert.equal(await page.textContent("#clock"),"400");
   await page.locator("#spread").press("End");assert.match(await page.textContent("#limit"),/100 %/);
   await page.locator("#spread").press("Home");assert.match(await page.textContent("#limit"),/21,88/);
   await fit();assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
