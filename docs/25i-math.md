# 25I · Inversen och de fördubblade vändtiderna

[Resultat](twin.md) · [Förhandsprotokoll](25i-protocol.md) · [Kod](../experiments/twin/law.cjs)

## 1. Ett steg med valfritt antal pulser

Låt $G$ vara en ändlig enkel sammanhängande trevalent graf. Markera en delmängd av dess riktade kanter med ettor. Två motsatta riktningar får vara tända samtidigt. En puls är här en tänd riktning. Skriv T för egenskapen att ingå i minst en triangel.

Använd [25G:s permutation](../experiments/single/law.cjs) $P_v$ av de tre grannarna till varje mottagare $v$. Alla läser samma gamla graf.

- Om $v$ tillhör exakt en triangel, kalla de övriga hörnen $a,b$. Markera vart och ett av dessa två om dess granne utanför triangeln är T. Vid två markeringar byts portarna till $a,b$. Vid en markering byts den markerade porten med porten ut ur triangeln vid $v$. Vid noll markeringar sker inget byte.
- I alla andra fall byts de två portarna till T-grannar om det finns exakt två sådana. Annars sker inget byte.

Varje byte lämnar tredje porten fast. Alltså är $P_v$ en involution bestämd inom tre kantsteg. För ankomsten $u\to v$ väljs $w=P_v(u)$. En vändning betyder $w=u$.

Låt $S$ vara mängden mottagare. Ersätt varje $v\in S$ en gång med en triangel vars hörn svarar mot de gamla grannarna. Sätt $h(v,w)$ till hörnet för $w$ om $v$ delats och till $v$ annars. Varje gammal kant $vw$ får då exakt en efterföljare med ändar $h(v,w)$ och $h(w,v)$. Tänd för varje ankomst riktningen

$$ h(v,w)\longrightarrow h(w,v). $$

Detta täcker även två delade ändar. De nya inre kanterna är släckta. Grafen förblir enkel, sammanhängande och trevalent. Olika ankomster vid samma nod får olika utgångar genom permutationen. Skilda mottagare har skilda nya källor. **Antalet tända riktningar bevaras.** Antalet noder ökar med $2|S|$, antalet kanter med $3|S|$. För två pulser och $c_t$ steg med gemensam mottagare bland de första $t$ stegen gäller

$$ N_t=N_0+4t-2c_t. $$

## 2. Sats om återställning

**På bildmängden bestämmer grafen och mängden tända riktningar entydigt föregångaren upp till omnumrering.** Det gäller även noll pulser.

Varje ny källa ligger i sin nya triangel och har bara en granne utanför den. De tre hörnens yttre grannar är olika eftersom de kommer från tre skilda gamla noder. Det gäller även när någon av dessa också delats. En annan triangel genom en ny källa skulle kräva att två hörn delade yttre granne. Varje källa pekar därmed entydigt ut sin nya triangel. Varje delning lämnar minst en sådan källa.

Samla trianglarna vid alla källor, ta bort dubbletter och dra ihop alla samtidigt. Den tända kanten ovan projiceras på $v\to w$. Först nu beräknas $P_v$ på den återställda grafen. Eftersom $P_v(w)=u$ återfås ankomsten $u\to v$. Tom mängd ger identiteten. Inga historiska namn, pulsidentiteter eller stegtal används. Omnumrering bevarar alla tester, och ingen del av konstruktionen beror på ordningen mellan pulserna.

Avbildningen är injektiv upp till isomorfi. Den är inte surjektiv på hela tillståndsrummet. Exempelvis kan $K_4$ med en tänd riktning inte vara resultatet av en delning från en mindre enkel trevalent graf.

## 3. Sats om en speglad prismastart

Prismat består av trianglarna $(0,1,3)$ och $(4,5,6)$ samt länkarna $0–4$, $1–5$, $3–6$. Starta samtidigt på $0\to1$ och $4\to5$.

**Pulserna stannar för alltid på var sin sida. De vänder exakt vid $t=2^j$ för heltal $j\geq1$.** Om en puls utelämnas enbart från och med steget före en sådan vändning, väljer den andra i stället att gå över till motsatt sida vid $t$. Ensamma från start fortsätter båda utan vändningar enligt [25G, avsnitt 3](25g-math.md).

### Basfall

Båda byter inre port vid första steget. Noderna 1 och 5 delas och mottagarna blir 3 och 6. Nu är 3 utanför en triangel. Av dess grannar är det nya hörnet från 1 en T-nod. Varken 0 eller 6 är T. Därför vänder pulsen. Samma sak gäller den andra sidan genom spegling. Om endast 1 hade delats skulle 6 fortfarande vara T och pulsen från den nya triangeln vid 1 skulle gå till 6.

Efter steg 2 finns på varje sida en kedja av två triangelblock. De har ersatt 1 och 3 respektive 5 och 6. I varje block är två hörn längs kedjan förenade med varandra och med ett inre hörn. Det inre hörnet är anslutet till en förälder utanför trianglarna, till en början 0 eller 4. De båda kedjornas motsvarande ändhörn är parvis förbundna över till andra sidan. Länken 0–4 är kvar. Varje puls är på väg från det nybildade ändblocket mot nästa block.

### Induktion mellan vändningar

Anta denna struktur med $m\geq2$ block per sida direkt efter en vändning. Pulsen lämnar ett intakt ändblock bakom sig och möter $m-1$ block på vägen mot andra änden. Speglingen bevaras av den samtidiga regeln.

1. Vid första kedjehörnet i ett intakt block ligger det inre hörnets yttre granne utanför trianglarna. Andra kedjehörnets yttre granne är T. Det är antingen ett hörn i nästa block eller det speglade ändhörnet, vars block är intakt när valet läses. Regeln byter därför ingången med porten till andra kedjehörnet.
2. Efter delningen ligger andra kedjehörnet utanför trianglarna. Dess granne bakåt är T och det gamla inre hörnet är utanför trianglarna. Framåt finns normalt en T-granne i nästa block. Pulsen fortsätter då dit.
3. I sista blocket har även spegelpulsen just delat sitt första kedjehörn. Grannen över till andra sidan har därmed förlorat T. Bara ingången kommer från en T-nod och pulsen vänder. Utan just den senaste spegeldelningen hade grannen varit T och länken över hade valts. Inget tidigare steg under passagen ger en vändning.
4. De två delningarna i varje passerat block skapar två nya sammanlänkade block. Det gamla inre hörnet blir förälder till de båda nya inre hörnen. Dessa är varken förbundna med varandra eller med den gamla föräldern. Den nya föräldern är alltså utanför trianglarna. Äldre noder utanför trianglarna kan inte få en ny triangel genom delning av en granne. Därmed återkommer hela strukturen med omvänd färdriktning.

Det överhoppade blocket finns kvar. Nästa antal block per sida och nästa vändtid blir

$$ m'=1+2(m-1),\qquad t'=t+2(m-1). $$

Vid $m=2$ är $t=2$. Sambandet $t=2(m-1)$ bevaras, så $t'=2t$. Ingen puls korsar en förbindelse mellan sidorna i den gemensamma körningen. Detta sluter induktionen.

**Avgränsning.** Det är antalet steg längs den valda banan mellan vändningarna som fördubblas. Det säger i sig inget om kortaste grafavstånd, fysisk tid, allmän synkronisering eller stabilitet vid störningar. Regeln har en gemensam uppdateringstakt och startläget har exakt spegelsymmetri. Fördubblingssatsen tillkom efter huvudkörningen.
