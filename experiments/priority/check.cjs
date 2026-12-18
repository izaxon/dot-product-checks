"use strict";
const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1080,360]){
   const page=await browser.newPage({viewport:{width,height:960},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/lokal-ordning.html")).href);
   const fit=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
       !/undefined|NaN/.test(document.querySelector('svg').innerHTML)));
   await fit();
   const stat=()=>page.evaluate(()=>score(0));
   let [p,n]=await stat();assert(Math.abs(1-p)<1e-10&&n===96);
   await page.click('#q');assert(Math.abs((await stat())[0]-.12562954695767187)<1e-10);
   await page.click('#r');await page.click('#random');await page.click('#roll');
   assert.equal(await page.textContent('#title'),"Båda pekar utåt");
   await page.click('#undo');assert(await page.isEnabled('#random'));
   await page.selectOption('#example','1');await fit();
   if(process.env.PREVIEW)await page.screenshot({path:path.join(process.env.PREVIEW,"priority"+width+".png")});
   assert.equal((await stat())[1],24);
   await page.selectOption('#wait','1');assert(Math.abs((await stat())[0]-.75)<1e-10);
   await page.selectOption('#wait','2');await page.click('#reserve');
   assert(Math.abs((await stat())[0]-2/3)<1e-10);
   await page.getByRole('button',{name:'Tänd 10–12'}).click();await page.click('#roll');
   assert.equal(await page.textContent('#title'),"Alla val är blockerade");await fit();
   await page.click('#r');await page.click('#roll');assert.equal(await page.textContent('#title'),"Båda pekar utåt");
   await page.click('#reset');assert(await page.isDisabled('#undo'));
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
