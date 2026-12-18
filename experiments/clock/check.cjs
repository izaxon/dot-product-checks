const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1030,360]){
   const page=await browser.newPage({viewport:{width,height:820},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/utan-klocka.html")).href);
   assert.deepEqual(errors,[]);
   assert.equal(await page.locator("tbody tr").count(),11);
   assert.deepEqual(await page.locator("tbody tr:last-child td").allTextContents(),["4096","8198","4074","22"]);
   await page.selectOption("#who","fair");
   await page.click("#again");assert.match(await page.textContent("#note"),/2511002/);
   await page.selectOption("#who","A");
   const results=await page.evaluate(()=>{
    let out=[];
    for(const mode of ["free","pair","pass","local","sync"]){
     rule.value=mode;
     for(const name of ["A","B","AB","fair","biased","burst"]){
      who.value=name;offset=0;
      const r=run();out.push([mode,name,r.ok,r.visits,document.documentElement.scrollWidth>innerWidth]);
     }
    }
    return out;
   });
   for(const [m,name,ok,v,overflow] of results){
    assert.equal(ok,m==="pair"?["A","B","AB"].includes(name):m!=="free");
    if(m==="sync")assert.deepEqual(v,[2048,2048]);
    if(m==="local"&&name==="fair")assert.deepEqual(v,[2004,2092]);
    assert(!overflow);
   }
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
