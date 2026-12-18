# 25M · Från slumpmässiga länkar till gemensam rytm

[Grundhypotes](foundation.md) · [25L](mail.md) · [Låst förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/4cf96306b1ed6d84e56dba66264355b3ad7b7dfb/docs/25m-protocol.md) · [Matematisk härledning](25m-math.md)

**24 av 192 slumpmässiga startnät gav minst ett pulspar som höll rytmen från 25L.** Vi valde varken en ring, två startpunkter eller riktningar i förväg. I de övriga 168 näten fanns inget par som klarade hela testet. Det starkaste förenklingsresultatet kom i ett efterprov. Slutna transportvägar kunde bildas direkt på samtliga 192 startnät utan trianglar.

Öppna [sjalvorganisation.html](sjalvorganisation.html) via **Download raw file** på GitHub. Sidan räknar om det valda nätet i webbläsaren. Första vyn visar en träff i nät 30 med 48 noder. Byt nät eller välj startnät, med minne, utan minne och aktiv ring. Positionerna används bara i bilden.

## Vad fick uppstå?

Varje nät börjar med likadana noder, tre slumpmässiga grannar per nod, inga trianglar, inga koordinater, inga pulser och inga givna roller. Vi kräver att nätet är enkelt och sammanhängande. För varje storlek används 64 olika startnät. Varje nät körs med och utan minne.

| Led | Det vi gav modellen | Det vi mätte |
|---|---|---|
| Omkoppling | Slumpmässiga lokala länkbyten. I ena varianten skyddas nya trianglar om deras yttre grannar är olika. | Vilka trianglar som uppstår och vilka som blir kvar. |
| Transport | Oberoende startbitar på länkar mellan grupper. En grupp med udda antal tända länkar växlar en av dem slumpmässigt. | Om slutna vägar uppstår, vilka hörn som bär trafik och vilket hörn som får inre roll. |
| Pulspar | Varje aktivt block får 1/8 chans att starta en enda puls i en slumpmässig riktning. Enbitsregeln med kvittens från 25L används vid två starter. | Hur ofta par uppkommer och om deras vändningar följer en gemensam lag. |

Det är tre faser med skilda regler. Testaren byter fas och väljer bland möjliga lokala händelser. Vi har ännu inte härlett hela förloppet ur en enda självstartande regel.

## Huvudserien

### Trianglarna uppstod i båda varianterna

Alla 192 startnät bildade trianglar under omkopplingen i båda varianterna. Utan minne registrerade vi 66 336 bildanden, men efter sista bytet kunde bara 301 grupper behållas. Samma triangel kan återbildas. Med minne registrerades 6 792 bildanden och 6 757 grupper behölls. Det motsvarar 94,3 procent av de ursprungliga noderna, jämfört med 4,2 procent i kontrollen.

Minnet gynnar uttryckligen trianglar och ändrar vilka omkopplingar som är möjliga. Varje bevarad triangel behandlas som en enhet med tre ytterportar. Den ursprungliga grafen finns kvar. Inga nya fysiska noder skapas i detta led.

### Ringar och rytm

| Noder vid start | Nät | Nät med ring | Ringar | Ringar med exakt två starter | Godkända ringar | Nät med träff |
|---|---:|---:|---:|---:|---:|---:|
| 48 | 64 | 62 | 84 | 12 | 7 | 7 |
| 96 | 64 | 64 | 101 | 23 | 9 | 9 |
| 192 | 64 | 64 | 131 | 20 | 9 | 8 |
| **Med minne** | **192** | **190** | **316** | **55** | **25** | **24** |
| Utan minne | 192 | 0 | 0 | 0 | 0 | 0 |

Efter justering har varje grupp noll eller två tända länkar. Därför blir de aktiva komponenterna ringar. Alla körningar nådde jämn paritet inom stegtaket. Av 21 504 ursprungliga noder ingick 11 895 i aktiva triangelblock. Ringarna hade 3–43 block. Vi följde de fysiska portarna ett helt varv åt vartdera hållet på varje ring. Helt släckta länkar från start förblev släckta.

I kontrollen utan minne fanns inga cykler alls bland de **grupperade trianglarna** vid mättillfället. Ursprungsnätet innehåller många längre cykler. Skillnaden är viktig för tolkningen.

### Vad hände med alla pulsstarterna?

Vi drog 481 starter över de 316 ringarna. Av ringarna fick 93 ingen puls, 97 en puls, 55 exakt två och 71 minst tre. Endast ringarna med två starter prövades mot tvåpulskravet. De andra ingår i nämnaren. En individuell ring testas utan trafik på stödlänkarna eftersom 25L:s inre hörn aldrig skickar där.

- **25 motriktade par.** Alla klarade sex vändpar med exakt fördubblade mellanrum. Samma avslutningstal krävdes med äldsta kanal först, nyaste först och likformigt slumpval. Det gav 75 godkända körningar.
- **30 medriktade par.** Inget klarade kravet. Bland de 90 körningarna nådde 57 leveransgränsen, 31 försökte lägga en puls där det redan fanns en och två nådde en odefinierad lokal övergång. Vi räknar dem som missar. 25L:s regel är alltså ofullständig för vissa samtidiga belastningar.

Den nya [formeln](25m-math.md) bestämmer vändparen från antalet block i hela ringen och längden på den första mötesbågen. I exemplet med 12 block och en första båge på 10 block avslutades paren vid **20, 60, 140, 300, 620 och 1 260** delningar. Placeringarna är utfall av körningen. Fördubblingen av mellanrummen kan förklaras av hur en passage förändrar ringen.

## Efterprov och tolkning

**Behövs trianglar för transport?** Vi körde samma justering av länkbitar direkt på de ursprungliga graferna. I alla 192 uppstod en eller flera aktiva ringar. De omfattade 16 080 av 21 504 noder. För slutna vägar räcker jämn paritet och högst tre grannar. Dessa ringar har inget givet tredje hörn för 25L:s kvittensregel. Vi har inte visat samma rytm på dem.

**Sitter trianglarna på särskilt gynnsamma platser?** Vi fördelade om grupptillhörigheten 16 gånger per slutgraf av enheter med samma antal grupper. Av 3 072 sådana fördelningar gav 3 045 aktiva ringar, 99,1 procent mot huvudseriens 99,0 procent. Per uppsättning med 192 nät blev det i genomsnitt 3 947,6 aktiva block mot 3 965 i huvudserien. Det ger inget tydligt stöd för att minnet hittar ovanligt bra platser. Den stora effekten tycks vara att tillräckligt många grupper bevaras. Detta är en kontroll av grafen av enheter, ingen ny fysisk tillväxtkörning.

**Söker sig pulserna till varandra?** Oberoende starter med sannolikheten 1/8 ger, givet de uppmätta ringlängderna, ett väntevärde på 29,23 ringar och 28,13 nät med minst ett motriktat par. Vi fick 25 respektive 24. Ingen särskild tendens till parbildning behöver antas för att förklara antalen. Det intressanta är vad som följer när ett sådant par väl finns.

För [H1](foundation.md) är framsteget att startgeometrin, rollernas placering och det exakta pulsantalet kan lämnas öppna. Vi tillför fortfarande slump, en regel som bevarar trianglar, en regel som ger jämn paritet, en startchans och 25L:s meddelandeprotokoll. Inga påståenden om fysikalisk tid, spontana partiklar eller energibevarande följer härav.

**Nästa test.** Kan en nod med två aktiva länkar och en ledig själv hantera möte och kvittens? Då kan vi börja på de ursprungliga ringarna och ta bort hela fasen med skyddade trianglar. Viktigast blir att förklara om och hur en fördubbling kan ske när ett triangelblock inte längre finns att dela.

## Reproduktion

Kör från rotmappen på research/wave-flow. Beräkningarna använder Node.js och Python 3.11 eller senare utan externa paket. Gränssnittstestet använder Playwright och Chromium. CHROME_BIN kan ange sökväg till webbläsaren.

```sh
node experiments/self/run.cjs
node experiments/self/audit.cjs
node experiments/self/extra.cjs
python experiments/self/score.py
python experiments/self/build.py
node experiments/self/check.cjs
```

[Sammanställning](../experiments/self/summary.csv) · [Näten](../experiments/self/networks.csv) · [Ringarna](../experiments/self/cycles.csv) · [Leveransordningarna](../experiments/self/pairs.csv) · [Efterproven](../experiments/self/controls.csv) · [Källkod](../experiments/self/)

I rådata anger n och seed ursprungsnätet. arm skiljer memory från control. index numrerar ringarna från noll. m är antalet block, k den första mötesbågens längd för motriktade par. ends ger antalet delningar vid varje avslutat par. D räknar leveranser och S delningar. Grafgranskningen rekonstruerar alla fysiska länkar och kontrollerar grad, enkelhet, sammanhang och trianglar. Omvänd numrering av startnoderna med samma slumpval återgav samtliga rader. Två hela körningar gav identiska CSV-filer. Webbläsartestet jämförde alla 384 nätrader med Node.js och provade även smal skärm offline.
