# 25A · Hur lite information krävs för att en rörelse ska hålla sig kvar?

17 december 2026 · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/9b06234baf7f2d065b5c9a288d29b04be0fccf36/docs/25a-protocol.md) · [Grundhypotes H1](foundation.md) · [Kod och data](../experiments/bits/) · [Interaktiv fil att ladda ned](https://github.com/izaxon/dot-product-checks/blob/research/wave-flow/docs/tre-pulser.html)

**Tre pulser på en tom kedja kan skriva två spår som håller kvar en puls för alltid.** Två pulser räcker aldrig i den här regeln. Det lokala tillståndet ryms i tre bitar. Det är också ett minimum om två oberoende pulser och ett lokalt minne måste få plats i samma cell vid ankomst. Vi visar exakt var det sista villkoret används.

![Två rumtidsdiagram med samma tre pulser. Till vänster ger två kollisioner en upprepad rörelse. Till höger passerar pulserna spåren när avläsningen stängs av.](tre-pulser.svg)

## Vad försöket ändrar

I [24D](spontaneous.md) frågade vi hur koncentrationer i en kontinuerlig våg påverkar varandra. Den planerade jämförelsen 24E får vila. H1 står kvar med samma krav. Här undersöker vi en separat fråga som gäller informationskostnaden i H1s. Det finns ingen härledning från den gamla vågekvationen till den nya regeln.

Vi ger modellen en oändlig kedja, samtidig uppdatering och två möjliga rörelseriktningar. Varje plats har en bit för vänsterrörelse, en för högerrörelse och en för ett spår. Allt börjar tomt utom de pulser vi placerar ut. Varje steg flyttar de rörliga bitarna till nästa plats i sin riktning. Därefter gäller samma regel överallt.

| Ankomst | Lokalt spår | Rörelse efter mötet |
|---|---|---|
| Ingen puls | Ligger kvar | Ingen |
| En puls | Ligger kvar | Fortsätter om spåret är 0, vänder om det är 1 |
| Två pulser | Växlar mellan 0 och 1 | En fortsätter åt vardera hållet |

Ingen särskild plats har valts ut som vägg. Ingen räknare anger när en rörelse ska upprepas. Däremot har vi byggt in förmågan att lagra ett spår och vända en signal. Vi har också byggt in själva pulserna. Det som uppstår är deras avgränsade, periodiska rörelse.

## Två olika minimifrågor

### Hur många bitar behöver en plats?

**Först en begränsning med en bit.** En binär regel som läser vänster granne, den egna biten och höger granne har åtta möjliga indata och därmed 256 möjliga sanningstabeller. Av dem är 36 injektiva på ringen med tre platser. Bara sex klarar även fyra platser. De sex är 15, 51, 85, 170, 204 och 240 i Wolframs numrering. Var och en kopierar en av de tre bitarna, eventuellt inverterad. Kopiering med förskjutning och eventuell invertering kan alltid göras baklänges. Därmed är klassificeringen fullständig. En kollision på en ändlig ring ger även två skilda periodiska indata med samma utdata på den oändliga kedjan. Kräver vi ett tomt vilotillstånd återstår 170, 204 och 240.

**Två bitar för dubbelriktad passage.** Anta nu ett godtyckligt lokalt alfabet, radie ett och en reversibel regel. En isolerad puls på en plats ska efter ett steg ha flyttat exakt en plats utan rester. Till vänster om en tom mittplats kan vi välja en högergående puls eller tomt. Till höger kan vi oberoende välja en vänstergående puls eller tomt. Bara mittplatsen ser båda. Efter steget har alla andra platser samma tomma utdata i samtliga fyra fall, eftersom de högst ser en isolerad puls. De fyra förhistorierna måste därför ge fyra olika resultat i mitten. Två fria motriktade bitströmmar når gränsen.

**Tre bitar när platsen också ska minnas.** Tillåt två möjliga vilolägen i mitten. Kräv att alla åtta kombinationer med de två inkommande pulserna är tillåtna och att omgivningens tillstånd omedelbart efter ankomsten är detsamma i alla åtta fall. Injektivitet kräver då minst åtta mittillstånd. Vår regel når gränsen. Detta är ett kapacitetsargument. Det tredje kravet ger uttryckligen platsen ett oberoende minne. Det bevisar inte att en stabil struktur behöver en särskild minnesbit. Ett utbrett mönster, långsammare signaler, större grannskap eller en annan tidsordning ändrar problemet.

**Övrig kostnad.** En ring med N platser har 3N dynamiska bitar om alla tillstånd är tillåtna. Med exakt k pulser på olika startplatser och tomt minne finns bara 2^k · C(N,k) val. Fyra pulser på 24 platser kan därför indexeras med 18 bitar, givet N, k och en överenskommen kodning. Det är en kostnad för starten, inte för hela modellen. Kedjan, kopplingen mellan riktning och granne, transportsteget och den gemensamma klockan ingår i definitionen. En tabell över den lokala logiken tar 8 × 3 bitar om den skrivs rakt av. Något universellt kortaste program har vi inte sökt.

### Hur enkel kan logiken vara?

Skriv l och r för ankommande bitar och m för spåret. XOR betecknar addition modulo två och AND betecknar produkten av bitar. Alla högersidor använder de gamla värdena.

```text
b  = m AND (l XOR r)
l′ = l XOR b
r′ = r XOR b
m′ = m XOR (l AND r)
```

Varje möte kan köras baklänges genom samma lokala operation. Ett helt steg inverteras genom att först ångra mötet och sedan transportera bitarna bakåt. Modellen bevarar antalet rörliga ettor exakt. Med en obegränsad kedja avses här ett ändligt antal pulser.

För denna funktion behövs **exakt två tvåingångars AND** om XOR, kopiering och konstanter är fria i en kombinatorisk krets. Formeln ger en övre gräns. Med bara en AND skulle alla utgångar, bortsett från linjära uttryck och konstanter, vara noll eller samma produkt. Här finns två linjärt oberoende icke-linjära delar, ml XOR mr och lr. De kan inte skapas med en sådan produkt. Argumentet räknar logik och säger inget om kostnaden för ledningar, fördröjning eller fysisk energi.

Vi gick igenom samtliga 40 320 permutationer av de åtta lokala tillstånden. [Hela sållningen](../experiments/bits/bounds.json) visar 96 med bevarat pulsantal, 48 med dessutom ostört viloläge, 16 med spegelsymmetri och 4 med fri passage i tomt minne. Kravet att en ensam puls låter minnet vara kvar lämnar samma fyra. Läsbarhet lämnar två och skrivning vid dubbelt möte en. De sista kraven specificerar mycket av funktionen. Resultatet visar en unik tabell under dessa val, inte att naturen föredrar den.

## Hur många pulser behövs?

Med stabil rörelse menar vi här att en ändlig region fortsätter att innehålla rörliga bitar och att dess hela tillstånd upprepas med minsta period minst två. Vi kräver ingen stabilitet mot nya störningar. På den oändliga kedjan kan andra pulser fortsätta bort. Den globala utvecklingen behöver alltså inte vara periodisk.

### Ett bevis med tre pulser

En puls kan aldrig sätta ett spår. Två kan högst mötas en gång på en tom kedja. De fortsätter då utåt utan att nå det nyss skrivna spåret igen.

Välj nu tre olika heltalsplatser a < b < c med samma paritet. Låt de två första pulserna gå åt höger och den tredje åt vänster.

1. Vid tiden (c − b)/2 möts det högra paret på (b + c)/2 och sätter det första spåret.
2. Vid tiden (c − a)/2 möts den vänstergående pulsen och den återstående högergående pulsen på (a + c)/2. Där sätts det andra spåret.
3. En puls går nu åt höger mellan spåren. De två andra försvinner utåt. En ensam puls kan bara läsa spåren, så de består. Avståndet är (b − a)/2 och perioden är b − a.

I figuren är a = 2, b = 10, c = 18. Spåren hamnar på 14 och 10. En hel tur tar åtta steg. Spegling ger det andra möjliga fallet med period c − b.

Detta är också en fullständig klassificering för tre ensamma starter. Om någon av de yttersta går utåt kan den aldrig komma tillbaka. Med högst två återstående pulser går det inte att fånga någon. Varje pulsbana byter platsparitet i varje steg, även när den vänder. Pulser från olika paritetsklasser kan därför aldrig mötas på en plats. Är bara två i samma klass kan de sätta ett enda spår och sedan färdas utåt. Den tredje kan högst vända en gång. Det krävs alltså tre från samma paritetsklass och två ytterpulser som går inåt.

För jämnt N ger detta 4 · C(N/2,3) lyckade starter av 8 · C(N,3). Andelen går mot 1/8 för stora N. Vid N = 24 blir det 880 av 16 192. Trepulssatsen och kontrollen av den kom efter förhandsprotokollet.

## Fyra pulser utan förvalda mötesplatser

Detta är den i förväg bestämda mätningen. Vi gick igenom alla val av fyra olika startplatser i intervallet och samtliga 16 riktningar per val. N anger bredden på startområdet. Inga reflekterande ytterväggar används.

| N | Starter | Periodisk rörelse | Andel | Längsta period |
|---:|---:|---:|---:|---:|
| 8 | 1 120 | 161 | 14,38 % | 8 |
| 12 | 7 920 | 1 390 | 17,55 % | 62 |
| 16 | 29 120 | 5 495 | 18,87 % | 142 |
| 20 | 77 520 | 15 180 | 19,58 % | 254 |
| 24 | 170 016 | 34 045 | 20,02 % | 398 |

Med skrivning eller avläsning avstängd blev resultatet **noll i samtliga storlekar**. Ingen körning nådde tidsgränsen. Vid N = 24 hade ytterligare 341 starter kvar två rörliga bitar med exakt samma lokala tillstånd varje steg. Sådana stationära strömmar har period ett och räknades enligt protokollet bort. Vi gör ingen extrapolering av fyrpulsandelarna.

En puls som lämnar intervallet färdas utåt på en tom kedja. En senare utgående puls kan aldrig hinna upp den. Den kan därför utelämnas utan att ändra det inre. Vi lagrar alla tre bitfälten och kräver en exakt återkomst inklusive alla spår. Då bestämmer den lokala regeln hela fortsättningen. En andra implementation följde även de utgående pulserna på obegränsade heltalspositioner och fick samma fördelning av perioder och antal kvarvarande pulser för alla fem storlekar.

### Varifrån kommer perioden 398?

Det här är en efteranalys. Placera högergående pulser på 0 och 18 och vänstergående på 2 och 22. Vid steg 1 och 2 bildas de yttre spåren på 1 och 20. Två pulser går utåt. Vid steg 11 möts de andra på plats 11 och sätter ett tredje spår. Därmed finns två fack med längderna 10 och 9.

De inre pulserna återkommer var tjugonde respektive var artonde tick till det gemensamma spåret. Första samtidiga återkomst sker efter 180 steg. De släcker då det gemensamma spåret. Efter ytterligare 19 steg möts de på plats 10. Facken har bytt längd. Samma process en gång till ger exakt **2 × (180 + 19) = 398**.

Mer allmänt, låt de två avstånden till de fasta ytterspåren vara a och b när två inre pulser just har tänt det enda spåret mellan dem. Fram till en samtidig återkomst vänder varje puls så fort den når mittspåret. Återkomsttiden är 2 · lcm(a,b), där lcm är minsta gemensamma multipel. Med mittspåret släckt går de till var sin yttergräns och tillbaka mot varandra. De möts efter a + b på den speglade platsen. Den markerade dubbelankomsten kan inte återkomma tidigare, eftersom den kräver båda pulserna på samma plats och ett tänt spår där. Därför är minsta perioden

```text
T = (2 lcm(a,b) + a + b) × (1 om a = b, annars 2).
```

Vi kontrollerade alla 1 024 par med 1 ≤ a,b ≤ 32. För jämna N ≥ 10 kan man också starta utan spår med högerpulser på 0 och N − 6 och vänsterpulser på 2 och N − 2. Ytterspåren ligger på 1 och N − 4. De inre pulserna möts på (N − 2)/2. Avstånden är (N − 4)/2 och (N − 6)/2, två på varandra följande heltal. Formeln ger T = (N − 4)² − 2. Alla 61 jämna storlekar till och med 130 kontrollerades. Vi har inte visat att familjen maximerar perioden för varje N.

## Vad kostar ett spår?

Här finns ett hinder för en fysisk tolkning. Anta att en bevarad energi är en summa av samma lokala funktion med ändlig räckvidd på en i övrigt tom kedja. Sätt tom bakgrunds energi till noll. Låt två pulser komma långt ifrån varandra, skriva ett enda spår och fortsätta tills de ligger långt från både spåret och varandra.

Före och efter har vi precis samma två isolerade riktade pulser. När alla avstånd överstiger energins växelverkansräckvidd summeras de separata bidragen. Energibevarande kräver därför att **det ensamma spåret har noll extra energi**. Ingen sådan energi kan samtidigt ge varje isolerat spår en strikt positiv kostnad. Bevarat antal pulser räcker alltså inte för att visa den energibokföring man kanske vill ha i en fysisk modell.

## Vad vi har lärt oss om H1

- I 24A–D kom lokalisering ur en förberedd kontinuerlig våg. Här kommer en lokal period ur möten mellan redan givna signaler. Den ena modellen har ännu inte härletts ur den andra.
- Modellen skiljer global reversibilitet från läsbart lokalt minne. Utan skrivning är dynamiken fortfarande reversibel, men ingen av de prövade fyrpulsstarterna ger en lokal periodisk rörelse.
- Samma plats kan vara genomsläpplig eller reflekterande beroende på tidigare möten. Kedjans grannskap, uppdateringsklockan och rummet är fortfarande givna. Vi har inte visat interferens, virveltransport, trög massa eller överensstämmelse med universums minsta beståndsdelar.

**Förslag 25B.** Kan rörelsen själv bära minnet? Tillåt först ett spår som sträcker sig över flera platser. Ta bort den vilande biten och behåll två rörliga kanaler. Testa om en första signal kan lämna två lokalt urskiljbara förlopp som en senare, identisk sond kan läsa av efter att den första pulsen försvunnit. Den enklaste tvåkanalsvarianten med en ren lokal permutation, tomt viloläge, fri enkelpassage och bevarat antal är redan avgjord. Tre av fyra ingångar är då fixerade och därmed också den fjärde. För att få ny dynamik måste vi ändra något, till exempel tillåta beroende av grannarnas tillstånd vid mötet. Den extra räckvidden ska räknas.

## Relation till tidigare arbete

- [Seck-Tuoh-Mora m.fl., Invertible behavior in elementary cellular automata with memory](https://www.comunidad.escom.ipn.mx/genaro/Papers/Papers_on_CA_files/Seck_IS2012.pdf) redovisar de sex reversibla elementära reglerna. Vår sållning är en reproduktion av detta kända resultat.
- [Morita och Imai, 2001](https://www.numdam.org/item/ITA_2001__35_3_239_0/) studerar reversibla, talbevarande cellulära automater med tredelade lokala tillstånd. Vi använder en besläktad uppdelning och räknar här bara de rörliga bitarna i den bevarade storheten.
- [Kumar och Mishra, 2019](https://arxiv.org/abs/1902.01037) studerar passage, reflektion och fångst i en endimensionell gittergas med en partikel och spridare. I vårt test växlar ett spår vid dubbel ankomst och alla spår är från början noll.

Detta är närliggande arbeten. Vi gör inget anspråk på att regeln eller periodformeln saknar tidigare motsvarigheter.

## Reproduktion

[Antal och kontroller](../experiments/bits/counts.csv) · [Periodfördelning](../experiments/bits/periods.csv) · [Oberoende kontroll](../experiments/bits/audit.csv) · [Lokal tabell](../experiments/bits/bounds.json)

Från projektroten med Python 3.11 eller senare. Beräkningen använder bara standardbiblioteket och heltal. bounds.py granskar även alla 299 520 tillstånd på ringar av längd 3–6. traps.py räknar de förhandsbestämda fallen. audit.py gör en andra beräkning och kontrollerar trepulssatsen. period.py testar periodformeln. illustrate.py ritar förloppet ur den beräknade dynamiken. Sista kommandot för den fristående HTML-filen kräver Node, Playwright och Chromium.

```text
python experiments/bits/bounds.py
python experiments/bits/traps.py
python experiments/bits/audit.py
python experiments/bits/period.py
python experiments/bits/illustrate.py
node experiments/bits/check-report.cjs
```

För att köra interaktivt, välj **Download raw file** på [tre-pulser.html](https://github.com/izaxon/dot-product-checks/blob/research/wave-flow/docs/tre-pulser.html) och öppna filen i en webbläsare. Figuren ovan går att läsa direkt i rapporten.
