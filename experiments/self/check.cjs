const {chromium}=require("playwright"),assert=require("node:assert/strict");
const path=require("node:path"),fs=require("node:fs"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN});
 try{
  for(const width of [1030,360]){
   const page=await browser.newPage({viewport:{width,height:900},offline:true});
   const errors=[];page.on("pageerror",err=>errors.push(err.message));
   await page.goto(pathToFileURL(path.resolve(__dirname,"../../docs/sjalvorganisation.html")).href);
   assert.deepEqual(errors,[]);
   assert.match(await page.textContent('#times'),/20 · 60 · 140 · 300 · 620 · 1260/);
   await page.click('#next');await page.click('#example');
   await page.selectOption('#id','14');await page.selectOption('#ring','0');
   assert.match(await page.textContent('#answer'),/1 starter/);
   const measurements=await page.evaluate(all=>{
    const out=[];
    for(const size of [48,96,192]){
     n.value=String(size);
     for(const i of all?Array.from({length:64},(_,i)=>i+1):[1,14,30,64]){
      id.value=String(i);reset();
      for(const x of arms)out.push(Object.values(x.row).join(','));
      for(let j=0;j<4;j++){
       buttons[j].click();
       if(document.documentElement.scrollWidth>innerWidth||/NaN|undefined/.test(document.querySelector('svg').innerHTML))throw Error(size+' '+i+' '+j);
      }
     }
    }
    return out;
   },width===1030);
   if(width===1030)assert.deepEqual(measurements,fs.readFileSync(path.join(__dirname,'networks.csv'),'utf8').trim().split(/\r?\n/).slice(1));
   assert.deepEqual(errors,[]);await page.close();
   console.log(width,"offline OK",measurements.length,"rows");
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
