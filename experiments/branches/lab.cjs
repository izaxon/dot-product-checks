"use strict";
// Uses the same transition as the test. Drawings and arm labels are observations.
const {fork,prepare,check}=require("./graph.cjs");
function simulate(bit,hold,seed=true){
 const {g,into,depth,arm,label}=fork(hold+180),{step}=prepare(g);
 let x=seed?[3,6,10].map(d=>into(2,d)):[];
 x.push(into(bit,58),into(2,58+hold));
 const frames=[];
 for(let t=0;t<=hold+80;t++){
  const local=x.filter(([u])=>depth(u)<=8);
  const hits=x.filter(([u,v])=>depth(u)===20&&depth(v)===21);
  const dots=x.filter(([u])=>depth(u)<=4).map(([u,v])=>
    [arm(u||v),depth(u),depth(v)>depth(u)?1:-1]);
  frames.push({t,dots,inner:label(local),out:hits.map(([v])=>"ABC"[arm(v)]).join(""),
               all:label(x)});
  x=step(x);
 }
 return frames;
}
function drawing(dots){
 const xy=(a,d)=>[152+[-31,31,0][a]*d,155+[18,18,-36][a]*d];
 let s='<g stroke="#c3d2d3" stroke-width="3">';
 for(let a=0;a<3;a++){
  const [x,y]=xy(a,4);
  s+='<path d="M152 155 L'+x+' '+y+'"/>';
  for(let d=1;d<=4;d++){
   const [u,v]=xy(a,d);
   s+='<circle cx="'+u+'" cy="'+v+'" r="7" stroke-width="2" fill="#fff"/>';
  }
 }
 s+='</g><circle cx="152" cy="155" r="9" fill="#18384b"/>';
 for(const [a,d,v] of dots){
  const [x,y]=xy(a,d),angle=[150,30,-90][a]+(v===1?0:180);
  s+='<g transform="translate('+x+' '+y+') rotate('+angle+')"><circle r="12" fill="'+(v===1?'#00786e':'#b4531d')+'"/><path d="M-6 0H6M1 -5L6 0L1 5" fill="none" stroke="#fff" stroke-width="2.5"/></g>';
 }
 return s+'<g font-family="Arial,sans-serif" font-size="19" font-weight="bold" fill="#18384b"><text x="12" y="256">A</text><text x="280" y="256">B</text><text x="174" y="19">C</text></g>';
}
function figure(){
 const frames=simulate(0,40);
 let s='<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="551" viewBox="0 0 1080 551" role="img"><title>Tre ögonblick. Rörelsen finns först på C, lagras på A och återgår till C när svaret går ut på A.</title><rect width="1080" height="551" fill="#f3f7f6"/><g font-family="Arial,sans-serif" fill="#18384b">';
 s+='<text x="32" y="36" font-weight="bold" font-size="16" letter-spacing="2" fill="#00786e">25C   /   MINNE I EN FÖRGRENING</text>';
 s+='<text x="32" y="82" font-weight="bold" font-size="35">Vilken gren minns den senaste pulsen?</text>';
 s+='<text x="32" y="114" font-size="18">De gröna pilarna visar två pulser som pendlar. Varje bild visar de fyra närmaste stegen på varje gren.</text>';
 for(let j=0;j<3;j++){
  const f=frames[40*(j+1)];
  check(f.inner===["C1+ C2+","A1+ A2+","C1+ C2+"][j]);
  check(f.out===["","C","A"][j]);
  s+='<g transform="translate('+(30+344*j)+' 141)"><rect width="332" height="360" rx="14" fill="white"/>';
  s+='<text x="18" y="32" font-weight="bold" font-size="19">'+["40   ·   Redo på C","80   ·   Noll lagrad på A","120   ·   Tillbaka på C"][j]+'</text>';
  s+='<g transform="translate(14 53)">'+drawing(f.dots)+'</g>';
  s+='<text x="166" y="340" text-anchor="middle" fill="#00786e" font-size="17" font-weight="bold">'+["Skrivpulsen närmar sig från A","Läspulsen närmar sig från C","Svaret går ut på A"][j]+'</text></g>';
 }
 return s+'<text x="32" y="532" font-size="16">A betyder 0 och B betyder 1 i försöket. Namnen används bara för att skicka och läsa av pulser.</text></g></svg>';
}
function html(){
 const body=`<!doctype html>
<html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>25C · Vilken gren minns?</title>
<style>
*{box-sizing:border-box}body{max-width:780px;margin:auto;padding:20px;background:#f3f7f6;color:#18384b;font:16px/1.5 system-ui,sans-serif}h1{font-size:clamp(28px,5vw,39px);line-height:1.13;margin:12px 0}
header,b{color:#00786e}header{font-weight:bold;letter-spacing:2px;font-size:14px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
select,button{padding:7px 10px;border-radius:7px;border:1px solid #aebfc2;background:white;color:#18384b;font:inherit;cursor:pointer}
#play{background:#00786e;color:white}input{flex:1;min-width:120px;accent-color:#00786e}
article{background:white;border-radius:12px;padding:14px;margin:12px 0}
svg{display:block;width:min(385px,100%);margin:0 auto}
p{margin:10px 0}#counter{font-variant-numeric:tabular-nums}small{color:#476171}#all{overflow-wrap:anywhere}
</style><header>25C · RÖRLIGT MINNE</header><h1>Vilken gren minns?</h1>
<p>Tre pulser på C förbereder minnet. En skrivpuls från A eller B flyttar pendlingen till den grenen. En läspuls från C hämtar svaret.</p>
<div class="row"><select id="bit" aria-label="Skriv"><option value="0">0 från A</option><option value="1">1 från B</option></select>
<select id="hold" aria-label="Tid mellan kommandon"><option value="40">40 steg</option><option value="80">80 steg</option><option value="240">240 steg</option></select>
<select id="seed" aria-label="Start"><option value="1">Med förberedelse</option><option value="0">Utan förberedelse</option></select></div>
<article><div class="row"><b id="counter"></b><input id="time" type="range" min="0" max="120" value="80" aria-label="Tid"></div>
<svg id="map" role="img" aria-label="Fyra steg på varje gren" viewBox="-12 -7 328 277"></svg>
<div class="row"><button id="restart">Start</button><button id="prev">−1</button><button id="play">Spela</button><button id="next">+1</button><button id="write">Skrivning</button><button id="read">Läsning</button><button id="end">Slut</button></div>
<p id="info"></p><small>Orange pilar går inåt, gröna utåt. Bilden visar fyra steg per gren. Vid samtidiga pulser på samma nod kan pilar överlappa. Alla pulser visas även nedan.</small>
<p id="all"></p><small>Platsnamnet följs av avståndet till mitten. Plus betyder utåt och minus inåt. O följt av en bokstav betyder att pulsen går från mitten mot den grenen.</small></article>
<p id="result"></p>
<script>`;
 const ui=`
const $=id=>document.getElementById(id);
let frames,timer;
function draw(t){
 t=Math.max(0,Math.min(frames.length-1,t));$('time').value=t;
 const f=frames[t];
 $('counter').textContent='Steg '+t;
 $('map').innerHTML=drawing(f.dots);
 $('all').textContent='Hela nätet  ·  '+f.all;
 $('info').textContent=f.out?'Utgående signal på avstånd 20 vid '+f.out:'Ingen utgående puls på avstånd 20 just nu.';
}
function stop(){clearInterval(timer);timer=null;$('play').textContent='Spela'}
function reset(){
 stop();frames=simulate(+$('bit').value,+$('hold').value,!!+$('seed').value);
 $('time').max=frames.length-1;
 const r=frames.at(-1);
 $('result').textContent=r.out?'Vid slutet går svaret ut på '+r.out+'. Pendlingen är tillbaka på C.':'Utan förberedelse studsar läspulsen tillbaka på C. Vid slutet är den 22 steg från mitten.';
 draw(80);
}
$('time').oninput=()=>{stop();draw(+$('time').value)};
for(const k of ['bit','hold','seed'])$(k).onchange=reset;
for(const k of ['restart','prev','next','write','read','end'])$(k).onclick=()=>{
 stop();let t=+$('time').value;draw({restart:0,prev:t-1,next:t+1,write:56,read:frames.length-25,end:frames.length-1}[k]);
};
$('play').onclick=()=>{if(timer)return stop();if(+$('time').value===frames.length-1)draw(0);
 $('play').textContent='Pausa';timer=setInterval(()=>{draw(+$('time').value+1);if(+$('time').value>=frames.length-1)stop()},125)};
reset();`;
 const engine=require("node:fs").readFileSync(require("node:path").join(__dirname,"graph.cjs"),"utf8").split("module.exports=")[0];
 return body+engine+"\n"+simulate.toString()+"\n"+drawing.toString()+"\n"+ui+"</script></html>";
}
if(require.main===module){
 const fs=require("node:fs"),path=require("node:path");
 for(const [ext,content] of [["svg",figure()],["html",html()]])
  fs.writeFileSync(path.resolve(__dirname,"../../docs/vagval."+ext),content);
}
module.exports={figure,html,simulate};
