const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  const doc=name=>path.resolve(__dirname,"../../docs",name);
  for(const width of [1030,360]){
   const page=await browser.newPage({viewport:{width,height:820},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(doc('rytm.html')).href);
   if(width===1030)await page.screenshot({path:doc("rytm.png"),fullPage:true});
   for(const k of ['pause-0-4','pause-2-8','base-0-0','split-0-3']){
    await page.click('[data-key="'+k+'"]');
    assert.equal(await page.locator('[aria-pressed=true]').getAttribute("data-key"),k);
    assert(!await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth));
   }
   assert.equal(await page.evaluate(()=>{
    let n=0;
    for(const k of Object.keys(data)){
     choose(k);
     if([kind.value,s.value,p.value].join('-')!==k||!$('h2').textContent||/NaN|undefined/.test($('svg').innerHTML))throw Error(k);
     n++;
    }
    return n;
   }),829);
   await page.selectOption('#kind','pause');await page.selectOption('#s','0');await page.selectOption('#p','4');
   assert.match(await page.textContent('#info'),/5, 10, 19/);
   await page.click("summary");assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
