# 27A–P · Mätningar, jämförelser och negativa resultat

[Sammanfattning](27-result.md) · [Matematik](27-math.md) · [Reproduktion](27-reproduce.md) · [Alla tabeller](../experiments/elastic/)

En start är en graf och ett fält från separata slumpströmmar. Varianter med samma start är parade. Storlekar, alternativa fält, tidsprov och halverade steg ger inte automatiskt oberoende upprepningar. Här redovisas medianer över starter om inget annat anges. Kodens bokstav U i den linjära körningen betecknar D0. I övrigt är U den olinjära R med byte i båda riktningar. Alla siffror avser maxsteg 0,0025 utom där annat anges.

## A–C · Grannskapet går att förändra utan att förlänga avstånden

[A–B](27-protocol.md) och [C](27-probes.md) skiljer på vilka noder som nås och hur långt signalen färdas. På 256 noder börjar medelavståndet vid 6,136 hopp. Med U är det 6,123 i det sista fönstret och med S 6,126. Endast 1,11 respektive 1,17 procent av startlänkarna finns kvar i genomsnitt över det sena fönstret, räknat som median över körningar. Med U och både slumpamplitud och slumpfas blir medelavståndet 6,135. Ingen av dessa tre grupper får någon träff vid vare sig 128 eller 256 noder på det samtidiga kravet om 10 procent längre medelavstånd och 10 procent färre noder inom tre hopp.

Två olika fasstarter på samma graf ger över hälften olika slutlänkar i 16/16 för både U och S vid både 64 och 128 noder. Vid 128 är medianen 97,66 procent för U. Sondfördelningarna på de två frysta slutgraferna har medelavstånd 0,667 i total variation vid tid 2, återigen median över starter. Sondens genomsnittliga antal hopp från källan ändras samtidigt från 3,57 på startgrafen till 3,58 på den första slutgrafen. Träff på ändrad respons mellan specifika noder, miss på större rumslig skala. För en ändlig sond minskar felet mot den linjära gränsen från 0,0678 vid amplitud 0,1 till under 7 × 10⁻⁸ vid amplitud 0,0001.

[U och R](../experiments/elastic/regular.csv) · [S](../experiments/elastic/directional.csv) · [Sonder](../experiments/elastic/probes.csv) · [Ändlig amplitud](../experiments/elastic/finite.csv)

## D–E · En förklaring med trianglar

I [D](27-local.md) förbjuder T förlust av trianglar. Regeln I kräver alltid en ökning. T klarar båda lokala avståndsvillkoren i 16/16 vid 128 och 256, men förändringen i lutning mellan storlekarna är −0,065 mot kravet +0,10. I ger 0/16 vid båda storlekarna och behåller vid 256 ungefär 99 procent av startlänkarna. Den vågfria jämförelsen väljer tillåtna byten med samma triangelkrav och samma antal per mätintervall. Den når alltid rätt antal för T. För I fastnar den i två fall vid 32 och ett vid 128. T når i 0/16 vid båda större storlekarna kravet på 10 procent längre medelavstånd än sin kontroll.

[E](27-scale.md) ger varje storlek tid n. På åtta nya starter per storlek klarar T båda avståndsvillkoren i samtliga fall. Här är medelavstånd över de fyra sista tidpunkterna samt median av antal trianglar och par av trianglar med gemensam länk i samma fönster.

| Noder | Start | T | Grafkontroll | Trianglar i T | Par i T |
|---:|---:|---:|---:|---:|---:|
| 64 | 4,173 | 5,416 | 5,559 | 21 | 7 |
| 128 | 5,111 | 6,952 | 6,718 | 41,5 | 17 |
| 256 | 6,152 | 8,129 | 8,353 | 75,5 | 25,5 |
| 512 | 7,115 | 9,981 | 9,894 | 157 | 56,5 |

Lutningsökningen, beräknad som skillnaden mellan log₂ av medianernas kvoter, är +0,0864 mellan de två största storlekarna. Det missar +0,10. Ingen av de 16 körningarna vid dessa storlekar överträffar sin grafkontroll med 10 procent. Vid 512 noder och sondens tid 8 ändras returen till källan från 0,0042 till 0,0822 i T och 0,0840 i kontrollen. Den enklaste förklaringen till effekten är triangelkravet.

[Lokala regler](../experiments/elastic/local.csv) · [Grafkontroll](../experiments/elastic/null.csv) · [Skalprov](../experiments/elastic/scale.csv)

## F–H · Lokala svängningar och koncentration

[Plan](27-followup.md) · [Aktiv kontroll](27-active.md) · [Bevis och täta byten i F](27-modes.md)

På 32 noder prövar vi under 400 tidsenheter hur mycket intensitet som ryms på sju noder nära ett gemensamt centrum. Centrum får ändras varje gång. Vid lika avstånd väljer vi de starkaste noderna först. Gränsen är 50 procent under 161 på varandra följande mätningar med intervall 0,5. Även en träff skulle kräva att vi sedan följer identiteten på koncentrationen.

- G ger 0/64 för R, U, S och T tillsammans, 16 starter per regel. Längsta följden vid något av de två stegen är 16. Inget fall avbröts.
- T skapar möjliga lägen för exakt tvånodsstöd. Antalet intilliggande par med identiska yttre grannar ökar från 1 till 407 över 64 grafer. Det största spontana bidraget i något pars antisymmetriska mod är 17,03 procent. Ingen når hälften.
- På 16 frysta T-grafer med 64 noder har svaga linjära pulser i sådana par median 0,271 i tidsmedelretur mot 0,054 på övriga noder, efter medelvärde inom respektive graf. Vid en stark insatt puls i R, T eller U behåller inget av de valda paren ens 25 procent vid samtliga avläsningar, för något av stegen. Samma sak gäller kontrollparen.

[Paket](../experiments/elastic/packets.csv) · [Passiv avläsning](../experiments/elastic/passive.csv) · [Svag sond](../experiments/elastic/return.csv) · [Stark sond](../experiments/elastic/active.csv)

## I–J och L · Den lokala förändringstakten delar upp spektrumet

[I](27-speed.md) jämför K−, K+ och U. Det normaliserade måttet på avvikelsen från gemensam rotation är $1-|\langle z,i\dot z\rangle|^2/(M K)$. Noll betyder att hela förändringen är en gemensam fasrotation just då. Vid 256 noder blir det sena måttet 0,0331 för K−, 0,4458 för K+ och 0,2456 för U. K− halverar måttet i 16/16 vid såväl 128 som 256 noder. Alla tre ger 0/16 på avståndsvillkoren vid bägge storlekarna. Paketprovet från G ger 0/48 med dessa tre regler. Längsta följd är 50. Alla banor slutfördes.

[J](27-confirm.md) bekräftar resultaten på nya starter med längre löptid. [L](27-dot.md) prövar den förenklade lagen D på exakt samma starter. Vid **varje** storlek i tabellen nedan är följande tre separata utfall 12/12 för respektive familj.

1. Minustecknet halverar måttet mot U under både 18–24 och 90–96.
2. Plustecknet minst halverar avståndet mellan grafens största egenvärde och sex jämfört med både startgrafen och U vid tid 96.
3. Plustecknet ger minst 15 procent av intensiteten över frekvens 5,7 och där minst dubbelt så mycket som U.

| n | Över 5,7 i U | K+ | D+ | Under 0,3 i D+ | Exakt tvådelade K+ | Exakt tvådelade D+ |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 2,4 % | 39,7 % | 44,9 % | 45,5 % | 6 | 5 |
| 128 | 2,7 % | 40,8 % | 44,6 % | 45,0 % | 8 | 2 |
| 256 | 2,1 % | 42,0 % | 43,5 % | 44,4 % | 5 | 0 |
| 512 | 2,6 % | 43,2 % | 44,6 % | 43,5 % | 1 | 0 |
| 1024 | 2,7 % | 43,9 % | 44,2 % | 44,3 % | 0 | 0 |

I J är de slumpmässiga lagliga bytena utan våg lika många som i K+. Även mot denna kontroll halverar K+ avståndet till sex i 12/12 på varje storlek. Vid 1024 har K+ median 2 125,5 byten under de första åtta tidsenheterna och 65,5 under de sista åtta. U har 33 710,5 respektive 33 205. Den oviktade frekvensens standardavvikelse är 0,336 i K−, 1,737 i U och 2,841 i K+. För D+ bär det högsta egenrummet ensamt 41,5 procent av intensiteten och dess deltagandeandel är 97,2 procent. Det är en utbredd svängning. Frekvenserna i alla jämförelser gäller den momentana **oviktade** grafen, även när R används för vågen.

[Första jämförelsen](../experiments/elastic/speed.csv) · [Paket](../experiments/elastic/focus.csv) · [Bekräftelse](../experiments/elastic/confirm.csv) · [D](../experiments/elastic/linear.csv)

## K och L · Två vågbilder utan grannlista

[K](27-blind.md) bildar $d=z(t+0.5)-z(t)$, väljer axeln $\alpha=\arg\sum_i d_i^2/2$ i betydelsen halva argumentet för summan, och delar efter tecknet på $\operatorname{Re}(e^{-i\alpha}d_i)$. Avläsaren ser alla noder men inga länkar. Den är en global efteranalys. Den tvingar fram två grupper, så det intressanta är hur väl indelningen stämmer med kopplingarna. Den som bara känner gruppernas storlekar k och n−k får förväntad andel $2k(n-k)/(n(n-1))$ vid slumpmässig placering.

I K+ körs samma graf med två oberoende uppsättningar faser A och B samt med varierad amplitud och fas C. Här visas antalet körningar av tolv med minst 95 procent av länkarna mellan grupperna. Den första avläsningen använder 96 och 96,5. Samma färger används på grafen vid 192.

| n | Vid 96,5 A/B/C | Vid 192 A/B/C | Andel vid 192 för B med A:s färger, median |
|---:|:---:|:---:|---:|
| 128 | 12 / 12 / 12 | 0 / 2 / 5 | 51,0 % |
| 256 | 12 / 12 / 12 | 7 / 10 / 6 | 50,5 % |
| 512 | 12 / 12 / 12 | 10 / 7 / 12 | 50,1 % |
| 1024 | 11 / 12 / 12 | 9 / 7 / 8 | 50,4 % |

K missar prognoskravet på minst tio i varje grupp. Den aktuella grafen klarar tröskeln i 143 av 144 körningar på 48 olika startgrafer. Att byta fält men behålla startgrafen gör färgerna från den första körningen nästan oanvändbara för den andra.

Det separata provet av D+ i L ger följande utfall. De sista kolumnerna avser samma gamla indelning. En ny länk vid 192 är en länk som saknades vid 96,5. Den kan ha funnits tidigare.

| n | Nu ≥95 % | Sedan ≥95 % | Median nu | Median sedan | Slumpmedel, median | Mellan grupper bland nya |
|---:|---:|---:|---:|---:|---:|---:|
| 128 | 15/16 | 4/16 | 98,44 % | 93,75 % | 50,39 % | 137/309 |
| 512 | 16/16 | 7/16 | 99,48 % | 94,21 % | 50,10 % | 903/1646 |

[K](../experiments/elastic/blind.csv) · [L, nya starter](../experiments/elastic/outside.csv)

## M · Från grupptillhörighet till enskilda grannar

[Plan](27-long.md). För 512 och 1024 noder klarar **0/12** vid vardera storlek båda avståndskraven vid tid 2048. Medelavstånden ökar från 7,115 till 7,760 respektive 8,091 till 8,729. Lutningsändringen blir −0,0156. Under de sista 512 tidsenheterna görs fortfarande 163 respektive 241 byten i median. Vid 1024 finns vid slutet 48,1 procent av intensiteten i höga bandet och 45,6 procent i låga bandet. Att de båda banden dominerar är förenligt med en liten ändring av de globala avstånden.

Rangordna alla nodpar efter hur nära den ena nodens våg är den andras ett halvt tidssteg senare, summerat i båda riktningarna. Lågt värde först. AUC mäter hur ofta en verklig länk får bättre rang än ett olänkat par med halv poäng för lika värde. Precision räknar verkliga länkar bland de 3n/2 högst rankade paren. Det kräver kännedom om antal länkar för valet av gräns. Här är medianerna vid lästid 96.

| n | AUC utan tidsskift | AUC med tidsskift | Precision | Slump | AUC enbart nya | AUC nya på avstånd två |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 0,439 | 0,949 | 44,8 % | 4,76 % | 0,739 | 0,944 |
| 128 | 0,422 | 0,957 | 33,9 % | 2,36 % | 0,717 | 0,804 |
| 256 | 0,413 | 0,959 | 22,7 % | 1,18 % | 0,635 | 0,567 |
| 512 | 0,422 | 0,962 | 16,1 % | 0,59 % | 0,695 | 0,657 |
| 1024 | 0,397 | 0,959 | 9,9 % | 0,29 % | 0,670 | 0,569 |

För aktuell graf klaras båda kraven i 12/12 vid båda större storlekarna. AUC minst 0,7 för nya länkar klaras i 6/12 och 2/12. Par som var grannar vid lästiden ingår inte i den senare jämförelsen. Saknade utfall utesluts från medianen när en jämförelse saknar båda klasser. Vid 1024 är medianen för aktuell AUC redan 0,807 vid start och 0,948 vid 1536. Precisionen faller till 6,6 procent vid den senare avläsningen.

**Efteranalys.** [Gränsen för tidsskift](27-math.md) kontrollerades vid tre tider i 60 körningar. Vid 1024 faller medianen av V från 6,022 vid start till 0,853 vid 96. På första bildens länkar faller den summerade tidsförskjutna avvikelsen i det levande fältet från 1,338 till 0,145. På samma banor beräknades en övre gräns för sjunodsprovet vid alla 4 097 avläsningar, genom att tillåta de sju starkaste noderna var de än ligger. Vid 128–1024 når ingen mätning 50 procent. Vid 64 blir den längsta följden tolv avläsningar. Så inte heller D+ ger stöd för de långlivade koncentrationerna i detta urval.

[Långtidsdata](../experiments/elastic/long.csv) · [Rangordning](../experiments/elastic/predict.csv) · [Tidsskift](../experiments/elastic/lagcheck.csv) · [Starkaste sju](../experiments/elastic/seven.csv)

## N och P · Vad händer vid olika antal grannar?

[N](27-degree.md) ger varje nod två, tre eller fyra grannar. I den milda avvikelsen har en åttondel två och en åttondel fyra. I den stora avvikelsen har hälften två och hälften fyra. Samma graf och startfält används inom varje par. D+ får en jämförelse med normaliserad D+ där varje länkenergi beräknas på $y_i=z_i\sqrt{3/d_i}$. Båda använder fältet z för avläsning. Se [identiteten för normaliserad spridning](27-math.md).

| n | Avvikelse | D+ ≥95 % | Normaliserad ≥95 % | Median D+ | Median normaliserad |
|---:|---|---:|---:|---:|---:|
| 128 | Mild | 3/16 | 16/16 | 91,93 % | 98,70 % |
| 128 | Stor | 0/16 | 16/16 | 90,63 % | 98,96 % |
| 512 | Mild | 0/16 | 16/16 | 91,86 % | 99,35 % |
| 512 | Stor | 0/16 | 16/16 | 91,80 % | 99,09 % |

Den regelbundna referensen klarar 15/16 och 16/16. Vid 512 och mild avvikelse går deltagandeandelen för högsta moden från 7,9 till 93,7 procent. Vid stor avvikelse går den från 44,8 till 86,6 procent. Utan normalisering har inget av dessa 64 oregelbundna nät exakt tvådelning vid mätningen. Med normalisering har nio det. På de fyra första fröna per grupp med halverat maxsteg blir motsvarande antal över 95 procent 0/16 respektive 16/16.

[P](27-transfer.md) upprepar på andra storlekar och nya frön med slumpade amplituder och faser. Här används bara två eller fyra grannar. Samma avläsare körs på nytt vid 192 och 192,5. Prognosen använder däremot den gamla indelningen för grafen vid 192.

| n | Median D+ vid 96,5 | Normaliserad vid 96,5 | Normaliserad vid 192,5 | Prognos ≥95 %, normaliserad | Nya länkar mellan gamla grupper |
|---:|---:|---:|---:|---:|---:|
| 256 | 91,41 % | 98,96 % | 99,22 % | 4/12 | 189/471 |
| 1024 | 91,99 % | 98,89 % | 99,48 % | 2/12 | 785/1863 |
| 2048 | 91,86 % | 99,15 % | 99,41 % | 1/12 | 1534/3768 |

Den normaliserade varianten är bättre i varje par och klarar 95 procent i 36/36 vid båda aktuella avläsningarna. Vanlig D+ ger 0/36 vid båda. De nio paren med halverat steg ger samma utfall. Den tidigare indelningen ger 7/36 prognoser över gränsen med normalisering, 0/36 utan. Jämförelsen gäller olika dynamiska lagar. Deras energiuttryck och startenergier är olika.

[N](../experiments/elastic/mixed.csv) · [P](../experiments/elastic/transfer.csv) · [Efteranalys av nya länkar och ett isolerat byte](28-result.md)

## O · Litet ingrepp med samma norm, summa och energi

[Plan](27-influence.md). Vi speglar skillnaden på en vald länk och jämför med en ostörd kopia. Om båda tvingas följa samma grafhistoria är normkvoten för skillnaden exakt ett genom linjäritet och unitaritet. När båda får byta själva kräver vi att skillnaden fördubblas och minst 10 procent av länkarna blir olika efter 96 tidsenheter. Alla fall hade ett par i det sökta storleksintervallet.

| n | Ingrepp vid | Klarar båda | Median av normkvot | Olika länkar | Klarar vid halvt steg |
|---:|---:|---:|---:|---:|---:|
| 128 | 0 | 12/12 | 46,0 | 94,8 % | 12/12 |
| 512 | 0 | 12/12 | 86,5 | 95,4 % | 12/12 |
| 1024 | 0 | 12/12 | 151,2 | 95,2 % | 12/12 |
| 128 | 96 | 7/12 | 17,8 | 13,8 % | 7/12 |
| 512 | 96 | 11/12 | 56,4 | 18,0 % | 11/12 |
| 1024 | 96 | 12/12 | 70,9 | 17,5 % | 12/12 |

Ingreppets norm ligger mellan 0,25 och 0,5 delat med $\sqrt n$. Större kvot i större nät säger därför inte ensam att en fysisk förstärkning växer med storleken. Båda kopiornas totala intensitet förblir ett. Vid n = 1024 och tidig störning är medianen av totala variationsavståndet för intensitet 0,526 och vid sen störning 0,343.

**Numerisk efterkontroll.** Efter huvudprovet utökades halvstegskontrollen till alla starter och samma ostörda indata kördes även med omvänd ordning på inlästa länkar. Vi söker en mättid då båda upplösningarna visar fördubbling samtidigt som ändrad summeringsordning och ändrat tidssteg för ostörd respektive störd kopia ger skillnader på högst en tiondel av ingreppets ursprungsnorm. Det sker i 36/36 tidiga och 34/36 sena ingrepp. Vid slutet är motsvarande antal bara 8/36 och 18/36. Vid 1024 och tidig start ger enbart steghalvering median 83,7 gånger ingreppets norm vid slutet. Även ostörd omstart vid 96 kan ge en annan slutgraf efter omsortering och återställning av tidsräknaren. Vi litar mer på den tidiga känsligheten och utfallen över flera starter än på en lång enskild bana.

[Intervention](../experiments/elastic/impact.csv) · [Steg och ordningskontroll](../experiments/elastic/shadow.csv)
