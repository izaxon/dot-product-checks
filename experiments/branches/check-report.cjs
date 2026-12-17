"use strict";
// Script-level checks with minimal control stubs. No graphical browser needed.
function test(html){
 const ids=Object.fromEntries([...html.matchAll(/ id="(\w+)"/g)].map(m=>[m[1],{}]));
 const document={getElementById:id=>ids[id]};
 const init=html.split("<script>")[1].split("</script>")[0];
 let tick=null;
 ids.bit.value=0;ids.hold.value=40;ids.seed.value=1;
 const run=new Function("document","clearInterval","setInterval",init+"\nreturn ()=>frames;");
 const frames=run(document,()=>{tick=null},fn=>{tick=fn;return 1});
 function check(v){if(!v)throw Error("interactive output")}
 let total=0;
 for(const bit of [0,1])for(const delay of [40,80,240])for(const seed of [0,1]){
  ids.bit.value=bit;ids.seed.value=seed;ids.hold.value=delay;ids.bit.onchange();
  const data=frames();
  check(data[80].inner===(seed?(bit?"B1+ B2+":"A1+ A2+"):""));
  check(data.at(-1).out===(seed?"AB"[bit]:""));
  check(data.at(-1).inner===(seed?"C1+ C2+":""));
  ids.restart.onclick();ids.play.onclick();
  for(let i=1;i<=delay+80;i++){
   tick();total++;
   check(ids.time.value===i&&!/NaN|undefined/.test(ids.map.innerHTML));
  }
  check(!tick);ids.write.onclick();check(ids.time.value===56);
  ids.read.onclick();check(ids.time.value===56+delay);
  ids.prev.onclick();ids.next.onclick();ids.end.onclick();check(ids.time.value===80+delay);
 }
 return total;
}
if(require.main===module){
 const html=require("node:fs").readFileSync(require("node:path").resolve(__dirname,"../../docs/vagval.html"),"utf8");
 console.log(test(html),"frames");
}
module.exports={test};
