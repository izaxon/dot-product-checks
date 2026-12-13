const $=id=>document.getElementById(id), scenario=$('scenario'),kick=$('kick'),slider=$('scrub'),canvas=$('trail');
const tips={
 dynamic:'Börja vid t = 0. Alla platser är lika ljusa. Små fasskillnader växer och efter t = 124,5 finns alltid minst hälften inom sju platser i detta utvalda fall.',
 static:'Samma start som i försök 01. Varje kant behåller sin ursprungliga vikt. Här förblir vågen nästan jämnt utspridd.',
 long:'Samma körning under längre tid. Koncentrationen består vid båda testade tidsstegen. Den exakta banan efter ungefär t = 400 är osäker.',
 live:'Här börjar vi mitt i försök 01. Följ det ljusa spåret. Under 100 tidsenheter rör sig paketet drygt ett halvt varv.',
 frozen:'Alla förbindelser låses i det läge som vågen skapat vid t = 300. Det ljusa spåret blir nästan vågrätt.',
 flat:'Vågen får behålla sitt tillstånd vid t = 300. Nätet återgår till jämna vikter och låses. Koncentrationen sjunker snabbt.',
 restart:'Nätets deformation och rörelse nollställs vid t = 300. Därefter får nätet reagera på vågen igen.',
 plus:'Vid t = 300 ökas fasen med ett varv längs ringen. Jämför riktningen med försök 04.',
 minus:'Vid t = 300 minskas fasen med ett varv längs ringen. Jämför hastigheten med försök 04.',
 two:'På ett större nät uppstår två tydligt åtskilda koncentrationer från t = 250. Ingen styrning används här. Frö 211 är det längsta av tre lyckade fall.',
 meet:'Vid t = 300 ändras fasen i försök 10. Med k = 3 syns en gemensam topp kring t = 327,5. Välj k = 0 för att se samma start utan styrning.'
};
let frame,n,start,timer=null;
const percent=v=>(100*v).toFixed(1).replace('.',',')+' %';
const palette=[[9,24,46],[19,116,134],[83,227,194],[255,220,117],[255,255,231]];
function color(x){
 let a=Math.sqrt(Math.min(1,x/.30))*4,i=Math.min(3,Math.floor(a));
 return palette[i].map((v,j)=>Math.round(v+(a-i)*(palette[i+1][j]-v)));
}
function paint(){
 const W=frame.P.length;canvas.width=W;canvas.height=n;
 let ctx=canvas.getContext('2d'),img=ctx.createImageData(W,n);
 frame.P.forEach((p,i)=>p.forEach((x,j)=>img.data.set([...color(x),255],4*(W*j+i))));
 ctx.putImageData(img,0,0);
}
function display(){
 const i=+slider.value,p=frame.P[i],q=frame.rungs?.[i];
 let m=0,ring='',best=0;
 for(let j=0;j<n;j++){
   let total=0;
   for(let h=-3;h<=3;h++)total+=p[(j+h+n)%n];
   if(total>m){m=total;best=j}
   const angle=j*360/n,c='rgb('+color(p[j]).join(',')+')';
   ring+='<g transform="rotate('+angle+')"><line y1="-93" y2="-117" stroke="'+(q?'#ffcd79':'#537288')+'" stroke-opacity="'+(q?Math.min(1,Math.max(.15,1.3-q[j])):1)+'" stroke-width="'+(q?Math.max(.7,3+6*(1-q[j])):1.6)+'"/>';
   for(let r of [94,117])ring+='<circle cy="-'+r+'" r="'+(n===32?7.2:4.15)+'" fill="'+c+'" stroke="#7394a6" stroke-width=".6"/>';
   ring+='</g>';
 }
 let html='<g fill="none" stroke="#486678" stroke-width="2"><circle r="94"/><circle r="117"/></g>'+ring;
 html+='<g text-anchor="middle" fill="#c1d9e3" font-size="13"><text y="-134">0</text><text x="137" y="5">'+n/4+'</text><text y="143">'+n/2+'</text><text x="-137" y="5">'+3*n/4+'</text><text y="-24">Starkaste sju</text><text y="11" font-size="30" font-weight="700" fill="#fbf8de">'+percent(m)+'</text><text y="36">av '+n+' platser</text></g>';
 $('ring').innerHTML=html;
 $('time').textContent='t = '+String(start+i/2).replace('.',',');
 $('needle').style.left=(100*(i+.5)/frame.P.length)+'%';
 $('mass').textContent=percent(m);
 $('label').textContent=frame.pair?'Svagare av två, B':q?'Svagaste tvärförbindelse':'Starkaste plats';
 $('metric').textContent=frame.pair?percent(frame.pair[i]):q?Math.min(...q).toFixed(3).replace('.',','):percent(Math.max(...p));
}
function pause(){
 if(timer!==null)clearInterval(timer);
 timer=null;$('play').textContent='Spela';
}
function select(initial,at){
 pause();
 const k=scenario.value;
 kick.hidden=k!=='meet';
 frame=k==='meet'?d.meet[+kick.value]:d[k];
 n=frame.P[0].length;
 start=frame.P.length<=261?300:0;
 $('tip').textContent=tips[k]+(frame.rungs?' Gula tvärstreck blir kraftigare där kopplingen försvagas.':'');
 $('left').textContent='t = '+start;
 $('top').textContent='Plats 0–'+(n-1)+' ↓';
 slider.max=frame.P.length-1;
 $('right').textContent='t = '+(start+slider.max/2);
 slider.value=at??(initial?680:0);
 paint();display();
}
scenario.onchange=()=>select(false);
kick.onchange=()=>select(false,+slider.value);
slider.oninput=()=>{pause();display()};
$('rewind').onclick=()=>{pause();slider.value=0;display()};
$('stage').onclick=e=>{
 let rect=canvas.getBoundingClientRect();
 pause();slider.value=Math.max(0,Math.min(+slider.max,Math.round((e.clientX-rect.left)/rect.width*slider.max)));display();
};
$('play').onclick=()=>{
 if(timer!==null){pause();return}
 if(+slider.value>=+slider.max)slider.value=0;
 $('play').textContent='Pausa';
 timer=setInterval(()=>{
   slider.value=Math.min(+slider.max,+slider.value+(+slider.max>1000?4:+slider.max>400?2:1));
   display();if(+slider.value===+slider.max)pause();
 },35)
};
select(true);