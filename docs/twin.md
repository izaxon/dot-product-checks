# 25I · Två pulser i samma växande nät

18 december 2026 · [Grundhypotes](foundation.md) · [25G](single.md) · [25H](reader.md) · [Låst protokoll](https://github.com/izaxon/dot-product-checks/blob/461ebc2e9118f9b55123eb14367cbec2d8eff32e/docs/25i-protocol.md) · [Bevis](25i-math.md)

**Två pulser kan få varandra att vända genom att ändra nätet, trots att de färdas i helt skilda delar av det.** I ett spegelsymmetriskt exempel skulle vardera pulsen ensam fortsätta utan en enda vändning. Tillsammans vänder de på steg **2, 4, 8, 16, 32, …**. Varje gång avgör den andra pulsens senaste delning vägvalet.

![Steg 4. Med båda pulserna vänder A. Utan den sista delningen på andra sidan följer A länken nedåt.](tva-pulser.png)

[Ladda ned tva-pulser.html](tva-pulser.html) via GitHubs **Download raw file** och öppna filen i en webbläsare. Jämför stegen 2, 4, 8 och 16 utan nätanslutning.

## Vad vi lade in

I [25H](reader.md) läste en ny puls en tidigare puls historia. Nu ändrar båda nätet samtidigt. Varje nod har tre grannar. En puls är en tänd riktning på en länk. Båda använder samma [lokala vägval som i 25G](25i-math.md). Alla väljer på den gamla grafen. Varje mottagare ersätts sedan av en triangel en enda gång, även vid flera ankomster. Pulserna går ut längs de ärvda länkarna.

Regeln frågar aldrig var den andra pulsen är. Den kan se om närliggande noder ingår i trianglar. En delning kan därför påverka nästa beslut hos en annan puls. Gemensamma tidssteg, startgraf, startpulser, delning och vägval är givna. Koordinater och färger används bara i bilden.

## Förhandsbestämt test

Vi provade samtliga 306 ordnade par av olika riktningar på ett triangulärt prisma samt 1 430 starter där A först fick 1, 4, 12, 28 eller 60 egna steg. Vid insättningen av B sparade vi grafen och körde därifrån tre versioner i 128 steg med A och B tillsammans, A ensam respektive B ensam.

En effekt för A betyder att A vid minst ett steg **vänder i ena körningen och fortsätter i den andra**. Samma definition gäller B. Två olika vägar framåt kan alltså ge noll utslag. Senare avvikelser kan bero på en tidigare. Vi räknar fall, inte oberoende händelser.

- **Kontaktfria** par har fyra skilda ändnoder vid alla 129 mättillfällen.
- **Skilda områden** kräver dessutom att varje nod vid insättningen, tillsammans med alla sina framtida barn, besöks av högst en av pulserna under hela mätningen. Vi räknar båda ändarna av varje tänd länk. Områdena kan vara grannar.

| Starter och urval | Antal | Båda ändras | Bara A ändras | Bara B ändras | Ingendera |
|---|---:|---:|---:|---:|---:|
| Samtidiga, alla | 306 | 240 | 24 | 24 | 18 |
| Samtidiga, kontaktfria | 84 | 48 | 12 | 12 | 12 |
| Samtidiga, skilda områden | 36 | 36 | 0 | 0 | 0 |
| Försprång, alla | 1 430 | 668 | 3 | 38 | 721 |
| Försprång, kontaktfria | 1 063 | 331 | 3 | 25 | 704 |
| Försprång, skilda områden | 741 | 69 | 0 | 24 | 648 |
| Alla starter | 1 736 | 908 | 27 | 62 | 739 |
| Alla kontaktfria | 1 147 | 379 | 15 | 37 | 716 |
| **Alla med skilda områden** | **777** | **105** | **0** | **24** | **648** |

Urvalen ligger inuti varandra. Flera starter är speglingar eller omkastningar. Talen är exakta antal i detta urval och ger inga sannolikheter för allmänna grafer. Vid första steget stämde alla val med ensamkontrollerna.

### Ömsesidig påverkan vid steg 2

Prismat har trianglarna (0, 1, 3) och (4, 5, 6), förbundna med länkarna 0–4, 1–5 och 3–6. Starta A på 0→1 och B på 4→5. A delar 1 och fortsätter mot 3. B delar 5 och fortsätter mot 6.

Vid 3 skulle A ensam se två grannar i trianglar, nämligen det nya hörnet bakom sig och nod 6. Då skulle A gå till 6. När B delar 5 förlorar 6 sin triangel. Bara grannen bakom A ligger nu i en triangel och A vänder. Samma resonemang med rollerna ombytta ger B:s vändning. A använder bara områdena 0, 1 och 3. B använder bara 4, 5 och 6. Vid vändningen är mottagarna grannar.

### Ensidig påverkan vid steg 2

Låt A gå fyra steg från 5→1. Lägg till B på 7→0 när A ligger på 18→15. Båda vänder i första gemensamma steget. Vid nästa steg kommer B till 7. Dess grannar är 8, ett nytt hörn från 0 och nod 13. Nod 8 saknar triangel och det nya hörnet har en.

Utan A ligger 13 kvar i triangeln (13, 14, 15). B skulle då gå till 13. Men A delade just 15. Därför förlorar 13 sin triangel och B vänder. B skiljer sig i 122 av 128 val. A vänder varje gång med eller utan B. Deras områden är {15, 18} respektive {0, 7}. Ensidigheten gäller det uppmätta beslutet under dessa 128 steg. [Lokala val i de tre körningarna](../experiments/twin/delayed.csv).

### Gammalt spår och nya delningar

För 170 av de 1 430 fördröjda starterna låg B på en ärvd riktning från ursprungsprismat. För dessa kunde vi även starta B ensam på den ursprungliga riktningen där A aldrig hade färdats. I 120 fall ändrade den tidigare historien B:s följd av vändningar. I 67 fall ändrade A:s fortsatta närvaro följden jämfört med enbart spåret. I 130 fall skilde sig den gemensamma körningen från ursprungsprismat. Dessa jämförelser överlappar.

I 13 fall gav den gamla historien ensam inget utslag men nya delningar gjorde det. Åtta av dessa hade skilda områden. De återstående 1 260 fördröjda starterna saknar ursprunglig riktning att jämföra med. [Sammanställning](../experiments/twin/baseline.csv).

## Efterprov

**Varför fördubbling?** Direkt efter en vändning består varje sida av en kedja av m triangelblock. Pulsen lämnar ett block bakom sig och passerar de övriga m−1. Varje passerat block tar två steg och blir två block. Nästa gång återstår därför dubbelt så många block att passera. Den speglade pulsen bryter upp precis den triangel som annars hade öppnat vägen över till andra sidan. [Induktionsbeviset](25i-math.md) gäller för alla steg från denna start.

Vi följde paret i 16 384 steg till 65 542 noder och kontrollerade varje beslut. Vid alla 14 vändtider förgrenade vi körningen från tillståndet två steg tidigare. Vi lät bara A uppdatera en gång och läste sedan A:s nästa val. Vi gjorde också det omvända. I samtliga 28 kontroller gick den kvarvarande pulsen vidare över länken. [Mätserie](../experiments/twin/doubling.csv).

**Hur nära var pulserna?** Vi tog det minsta grafavståndet mellan någon av A:s och någon av B:s ändnoder över alla 129 tillstånd i de 777 fallen med skilda områden.

| Minsta avstånd | Fall | Ömsesidig | Ensidig | Ingen uppmätt effekt |
|---|---:|---:|---:|---:|
| 1 länk | 97 | 97 | 0 | 0 |
| 2 länkar | 38 | 8 | 24 | 6 |
| Minst 3 länkar | 642 | 0 | 0 | 642 |

Med fyra stegs försprång från 0→1, A på 17→9 och B på 4→0, avviker båda först i steg 3. A skiljer sig i fem val och B i 120. Deras ändnoder är aldrig grannar. Det är fortfarande lokal påverkan genom överlappande grannskap. Tabellen ger ingen allmän räckviddssats. [Avstånd per fall](../experiments/twin/distance.csv).

## Kontroll och tolkning

På åtta små grafer prövade vi dessutom alla 1 752 oordnade par. Av dessa var 657 kontaktfria. Bland 429 med skilda områden fick vi 313 ömsesidiga, 72 ensidiga och 44 utan uppmätt effekt. Katalogen innehåller också prismat.

Alla 3 488 parförsök och långkörningen gick att återställa efter omnumrering och byte av pulsordning. En separat framåtberäkning stämde för alla 4 096 beläggningar av K₄ i ett steg samt 153 prismapar i åtta steg. Testerna täcker också motsatta riktningar och gemensamma mottagare. [Beviset för bevarat pulsantal och invers på bildmängden](25i-math.md) gäller valfritt antal pulser.

För [H1](foundation.md) har vi visat en mekanism för ömsesidig påverkan via förändrade relationer. Pulserna är insatta bitar. Bevarat antal ger ännu ingen fysikalisk energilag. Försöket visar varken spontant bildade partiklar, tröghet, gravitation, interferens eller virvelbildning. Den gemensamma takten finns från början. En öppen fråga är om pulser som hamnar ur fas kan hitta tillbaka till gemensamma vändningar.

## Reproduktion

Kör från rotmappen på grenen research/wave-flow med Node.js och Python 3.11 eller senare. Beräkningarna använder standardbibliotek. Sista kommandot för skärmbild och gränssnittstest kräver även Playwright och Chromium. CHROME_BIN kan ange sökväg till webbläsaren.

```sh
node experiments/twin/run.cjs
node experiments/twin/audit.cjs
node experiments/twin/doubling.cjs
node experiments/twin/distance.cjs
python experiments/twin/score.py
python experiments/twin/build.py
node experiments/twin/check.cjs
```

[Huvuddata](../experiments/twin/prism.csv) · [Katalog](../experiments/twin/catalog.csv) · [Alla grupper](../experiments/twin/summary.csv) · [Källkod](../experiments/twin/)

I rådata anger firstA och firstB första avvikande steg, dA och dB antal avvikelser. Tomt första steg betyder ingen avvikelse. firstContact, sameTarget, opposite och overlap är tillståndstider från 0 till 128. Tomt overlap anger skilda områden. old identifierar en ärvd riktning. dOld jämför ensam med gammalt spår mot ensam på ursprungsprismat och dTotal jämför gemensam körning mot det ursprunget. Tomma antal saknar motsvarande kontroll.
