const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  const doc=name=>path.resolve(__dirname,"../../docs",name);
  for(const width of [1030,360]){
   const page=await browser.newPage({viewport:{width,height:820},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(doc('tva-pulser.html')).href);
   if(width===1030)await page.screenshot({path:doc("tva-pulser.png"),fullPage:true});
   for(const t of [2,4,8,16]){
    await page.getByRole("button",{name:String(t),exact:true}).click();
    assert.equal(await page.locator('[aria-pressed=true]').textContent(),String(t));
    assert.deepEqual(await page.locator('strong').allTextContents(),['A vänder','A korsar nätet']);
    assert.equal(await page.locator('svg circle[stroke="#ff9ed6"]').count(),3);
    assert.deepEqual(await page.locator('svg').evaluateAll(s=>s.map(e=>e.querySelectorAll('circle[fill="#c6dcda"]').length)),[4*t+2,4*t]);
    assert(!await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth||document.body.innerHTML.includes("NaN")));
    await page.uncheck("input");assert.equal(await page.locator('[stroke-dasharray]').count(),0);
    await page.check("input");assert.equal(await page.locator('[stroke-dasharray]').count(),2);
   }
   await page.click("summary");assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
