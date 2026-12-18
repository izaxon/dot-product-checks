const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1030,360]){
   const page=await browser.newPage({viewport:{width,height:920},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/pulsstart.html")).href);
   const images=()=>page.locator("svg").evaluateAll(ns=>ns.map(n=>n.innerHTML));
   const initial=await images();assert(initial[0]&&initial[0]===initial[1]);
   await page.click('#six');
   assert.deepEqual(await page.locator("svg").evaluateAll(ns=>ns.map(n=>n.getAttribute('aria-label'))),
    ["8 ringnoder, 4 sidogrenar.","8 ringnoder, 3 sidogrenar."]);
   for(let j=0;j<7;j++)await page.click('#next');
   assert.deepEqual(await page.locator("#bars div").allTextContents(),["7","14","28","56","112","224"]);
   assert(await page.isDisabled('#next'));
   await page.click('#cycle');const c=(await images())[1];
   for(let j=0;j<3;j++)await page.click('#one');
   assert.equal((await images())[1],c);
   await page.selectOption('#compare','1');await page.click('#restart');
   assert.deepEqual(await images(),initial);
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&
    data.every(x=>x.frames.every(([m,arms,pulses])=>pulses.every(([t,h])=>t>=0&&h>=0&&
      ((t+1)%m===h||(h+1)%m===t))))));
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
