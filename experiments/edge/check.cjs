const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1030,360]){
   const page=await browser.newPage({viewport:{width,height:900},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/en-bit.html")).href);
   assert.deepEqual(errors,[]);
   for(const [index,expected] of [[0,[3,10,24,52,108,220,444]],[1,[1,7,19,43,91,187,379]],[2,[6,18,42,90,186,378,762]]]){
    await page.selectOption('#seed',String(index));
    for(const mode of index===2?['alternate']:['A','B','alternate']){
     if(index!==2)await page.selectOption('#mode',mode);
     assert.deepEqual(await page.evaluate(()=>marks.map(m=>m.S)),expected);
     await page.click('#one');await page.click('#skip');
     assert(!await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth||/NaN|undefined/.test(document.querySelector('svg').innerHTML)));
     assert(await page.evaluate(()=>states.every(({patterns,ring})=>patterns.every(p=>{
      const i=ring.indexOf(p.h),j=ring.indexOf(p.t);
      const d=(j+1)%ring.length===i?1:-1;
      return ring[(i+d+ring.length)%ring.length]===p.f;
     }))));
     await page.click('#restart');
    }
   }
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
