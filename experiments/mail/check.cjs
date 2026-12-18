const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1030,360]){
   const page=await browser.newPage({viewport:{width,height:820},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/grannpost.html")).href);
   assert.deepEqual(errors,[]);
   assert.match(await page.textContent('#all'),/avvikelse vid delning 4 · 13 leveranser/);
   assert.match(await page.textContent('#all'),/6225 leveranser/);
   await page.click('#prev');
   assert.match(await page.textContent("output"),/12 av 13/);
   await page.click('#next');
   for(const name of ["oldest","newest","random","old90","new90"]){
    await page.selectOption('#order',name);
    if(await page.isVisible('#again'))await page.click('#again');
    const before=await page.textContent('#all');
    await page.uncheck('#bit');
    assert.equal(before,await page.textContent('#all'));
    await page.check('#bit');
    assert(!await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth||document.body.innerHTML.includes('NaN')));
   }
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
