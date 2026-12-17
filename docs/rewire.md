# 25D · Kan informationen skapa det rum som den färdas genom?

17 december 2026 · [Grundhypotes H1](foundation.md) · [Försök 25C](branches.md) · [Protokoll låst före körning](https://github.com/izaxon/dot-product-checks/blob/d2bdba06e4dc468e6ebcaf2d9755ef481da562a1/docs/25d-protocol.md)

**Två pulser kan bygga en väg som en tredje puls sedan använder.** I tre fall återställdes alla förbindelser efter två varv medan den tredje pulsen hamnade på motsatt sida jämfört med kontrollen. Den bär därmed ett mätbart spår av en väg som har försvunnit.

Vi gav systemet noder, grannskap, en gemensam klocka och en regel för när grannar får bytas. Pulserna bestämde vilka byten som skedde. De tre sorternas startnät behöll mycket olika avståndsskalor. Försöket visar hur signaler kan omforma ett befintligt rum. Frågan om en gemensam rumsgeometri kan uppstå är öppen.

![Vid steg åtta har den gula sonden följt en ny förbindelse till den inre sidan. I kontrollen är den kvar på utsidan.](vagen-som-skrivs.png)

**Prova själv.** Hämta [vagen-som-skrivs.html](vagen-som-skrivs.html) med *Download raw file* på GitHub och öppna filen lokalt. Välj **15** och **Två varv**. Växla sedan till **16** och **Två varv**. Sidan spelar upp sparade mätningar och fungerar utan nätanslutning. Cirklarna, färgerna och nodernas positioner används bara för att visa resultatet.

## Regeln i tre steg

Varje förbindelse har två bitar, en i varje riktning. En etta är en puls. Alla noder har högst tre grannar. Ett steg i [koden](../experiments/rewire/engine.cjs) består av följande operationer.

1. **Flytta.** Varje puls går till sin granne. En nod med minst en ankomst är aktiv.
2. **Byt grannar.** Två angränsande trevägsnoder u och v måste vara varandras enda aktiva grannar och få exakt en puls var utifrån. Var och en har då en ledig gren, till x respektive y. Om x och y är olika och korsförbindelserna saknas byts ux och vy mot uy och vx. Alla val görs samtidigt.
3. **Välj väg.** Använd regeln från 25C på det uppdaterade nätet. För varje granne räknas hur många fyrkanter kanten ingår i. Grannen får också en markering om den är aktiv och ingen aktiv nod finns på exakt avstånd två från noden som väljer väg. Om precis två grannar har samma antal och markering byts deras ankomstbitar med varandra. Övriga bitar ligger kvar på sina portar. Bitarna anger nu utgående riktningar.

Kontrollen hoppar över steg 2. Ingen koordinat, pulsidentitet eller lista över tidigare byten används. Att nätet är föränderligt är en uttrycklig del av regeln. Det kostar minne att hålla reda på vilka som är grannar.

## A · Blir en ändring kvar när pulserna lämnar platsen?

Två förgreningspunkter sitter ihop. Den ena bär armarna A och B med längderna 96 och 112, den andra C och D med längderna 128 och 152. Två pulser rör sig inåt. Vi varierade armpar och ankomstskillnad från −4 till +4 steg.

- Vid samtidig ankomst skedde ett byte i **4 av 4** fall på steg 12. Det fanns kvar vid försökets slut på steg 72. De 32 förskjutna fallen och samtliga 36 låsta kontroller gav noll byten.
- När pulserna kom från A och C hamnade A och D på samma sida. Avståndet A–D sjönk från 249 till 248 och A–B ökade från 208 till 209. Längderna identifierar armarna även om alla namn tas bort. Därmed ändrades själva trädformen. Med fyra lika långa armar försvann den skillnaden vid omnumrering.
- I exemplet lämnade pulserna mitten via B och D även i kontrollen. Utgångarna ensamma avgör alltså inte vilken väg som skapades. Samtidighetskravet följer direkt av konstruktionen. Vi har bara mätt spårets varaktighet fram till steg 72.

[Alla 144 trädfall inklusive kontroller](../experiments/rewire/arms.csv)

## B · Kan någon annan läsa vägen?

I en sluten stege startade två pulser bredvid varandra. En ensam sond följde sex tvärpar bakom. Vi provade 15, 16, 31, 32, 63 och 64 tvärpar. Sonden kan urskiljas genom att den är ensam på sitt tvärpar. Alla pulser följer samma regel.

**I alla sex fallen** följde sonden den första nya länken på steg 8. Både en ensam sond och en sond med två framförvarande pulser på låst nät stannade på ursprungssidan. Utan sond blev varje förbindelse och varje skrivpuls densamma som i körningen med sond under hela mätningen. Därmed går det att isolera effekten av att läsa den nya vägen.

Ett enda byte på stegen med 128 noder ändrade kortaste avståndet för **2 048 av 8 128** nodpar. Av dem fick 1 056 kortare väg och 992 längre. Diametern sjönk från 33 till 32. Nätet gick från att kunna färgas med två färger så att grannar alltid har olika färg till att kräva fler. Den skillnaden finns kvar även om man tar bort alla nodnamn. De nya avstånden beräknas på hela grafen av en utomstående observatör. Ingen puls skickade ett meddelande till alla dessa par på ett steg.

### Varför skiljer sig udda och jämna stegar?

Efter första varvet var alla längsgående länkpar korsade. Efter andra varvet var alla återställda. Sonden hann använda exakt L korsade länkpar under steg 8 till L + 7. Varje korsning byter sida. Vid udda L blev sonden därför kvar på motsatt sida när grafen återställdes. Vid jämna L kom den tillbaka till ursprungssidan.

Man kan byta namn på de två noderna i ett tvärpar. Det växlar korsningen på båda sidor om paret. Därmed kan två korsningar flyttas ihop och tas bort genom omnumrering. Endast jämn eller udda paritet återstår för grafens form. En tvåfärgning växlar färg längs varje vanlig längslänk och behåller den relativa färgen vid en korsning. Den går ihop runt varvet precis när L + t är jämnt. På steg 8 är formen alltså åter densamma som vid start, trots att sonden nu använder en ändrad väg mellan bestämda noder.

[Samtliga 448 ögonblicksbilder från stegförsöket](../experiments/rewire/ladder.csv)

## C · Väljer olika nät samma skala?

Vi tände varje riktad bit med sannolikhet 1/4 utan särskilt placerade skrivpulser. Tre nätfamiljer, fyra storlekar och 16 frön gav **192 startfall**, vart och ett med en låst kontroll. Alla noder hade tre grannar. Slumpparningen utgår från en ring och lägger till en perfekt parning utan dubbelkanter. Den drar därmed från ett särskilt urval av grafer.

För varje graf beräknades medelvärdet D av de kortaste avstånden över alla olika nodpar. Tabellen visar medianen över frön efter 2N steg.

| Startnät | 64 noder | 128 | 256 | 512 | Lutning 256–512 |
|---|---:|---:|---:|---:|---:|
| Sluten stege | 8,501 | 16,128 | 31,184 | 60,608 | 0,959 |
| Periodiskt sexkantsnät | 4,698 | 6,362 | 9,349 | 12,681 | 0,440 |
| Ring med slumpparning | 4,150 | 5,159 | 6,144 | 7,100 | 0,209 |

**Båda förhandskraven föll.** Kvoten mellan största och minsta median fick vara högst 1,10. Vi fick 5,075 vid 256 noder och 8,536 vid 512. Skillnaden mellan största och minsta lutningen log₂(D₅₁₂/D₂₅₆) fick vara högst 0,10. Vi fick 0,750. Två storlekar räcker inte för att bestämma dimension. Även sexkantsnätets sidförhållande ändras mellan storlekarna.

### Närmare granskning vid 512 noder

| Startnät | D låst | D föränderligt, min–max | Antal byten | Startkanter kvar | Noder inom 4 / 8 steg | Fri passage 16 steg |
|---|---:|---:|---:|---:|---:|---:|
| Stege | 64,626 | 58,71–62,27 | 3 508,5 | 68,62 % | 17,07 / 34,28 | 56,38 % |
| Sexkantsnät | 12,681 | 12,66–12,68 | 1 451 | 100 % | 31 / 109 | 0 % |
| Slumpparning | 7,100 | 7,05–7,14 | 1 664 | 100 % | 44,64 / 400,93 | 1,04 % |

Förutom intervallet visas medianer. Byten räknas över hela körningen. En återställd kant räknas som kvar. Bollarna inkluderar mittnoden och medelvärdesbildas över alla mittnoder. Fri passage är andelen riktade startkanter där en ensam sond klarar 16 vägval utan omedelbar vändning på den frysta slutgrafen. Det är en egen mätning av transport. Ett kort grafavstånd garanterar inte att en puls hittar dit.

**Efterkontroll av mättider.** Protokollet mätte bara vid jämna tidpunkter. Vi körde därför om storlekarna 256 och 512 och sparade de sista 16 stegen var för sig. Vid 512 noder blev medianerna för jämna respektive udda tidpunkter 60,307 / 60,345, 12,647 / 12,630 och 7,100 / 7,101. För slumpparningen avvek kanterna från start i 79 av 128 jämna och 120 av 128 udda observationer. Tidpunkten spelar roll för hur många byten vi ser spår av. Separationen mellan nätfamiljerna kvarstår. Upprepade mättider i samma körning ger inga nya oberoende försök.

[Sammanställning](../experiments/rewire/summary.csv) · [Parade körningar](../experiments/rewire/scale.csv) · [Efterkontroll](../experiments/rewire/window.csv)

## Vad kan vi bevisa?

### Regeln är reversibel

De aktiva noderna i ett valt par har inga andra aktiva grannar. Varje flyttad kant har därför en aktiv och en inaktiv ände. Paren har skilda aktiva ändar och kan dela en inaktiv nod utan att konkurrera om samma kant. Kravet att korskanterna saknas förhindrar dubbelkanter. Varje nod behåller sin grad. Den gamla kanten ux kan ersättas av vägen u–v–x och motsvarande gäller för vy. Sammanhanget bevaras.

Ingen flyttad kant bär en ankomst vid någon ände. Alla ankomster och hela grafen av aktiva grannar är därmed oförändrade av bytet. Samma par väljs en gång till, med ombytta lediga grenar. Ett tidigare underkänt kandidatpar behåller sina kanter eftersom det inte delar aktiva ändar med ett valt par. Att köra bytet igen återställer grafen.

Vägvalet permuterar bitar inom varje nod och bevarar antalet ankomster där. Samma markeringar och fyrkanter används om det upprepas direkt. Transporten vänder de riktade bitarnas perspektiv över varje kant och är också sin egen invers. Kör därför vägval, byte och transport i omvänd ordning för att få tillbaka hela tillståndet. Regeln bevarar pulsantalet och är oberoende av numrering. Alla beslut använder begränsade grannskap.

### En begränsning för geometrin

Varje gammal kant kan ersättas av högst två nya och omvänt. För samma noder a och b följer efter t steg

$$
2^{-t} d_0(a,b) \le d_t(a,b) \le 2^t d_0(a,b).
$$

På ett oändligt nät ligger därmed den nya bollen med radie r mellan de gamla bollarna med radier r/2ᵗ och 2ᵗr. Om tillväxtexponenten för bollvolymen finns, bevaras den för varje fixerat ändligt t när r går mot oändligheten. Gränsen säger mycket lite när t växer med nätet som i C. Den gäller grafavstånd och ger ingen motsvarande garanti för signalernas vägval.

### En begränsning för slumpmässiga starttillstånd

Följande räkneargument tillkom efter försöket. Ta alla sammanhängande enkla grafer på samma namngivna noder med given grad för varje nod, högst tre. Kalla antalet grafer M. Varje graf har lika många kanter E och lika många sätt att placera k pulser på de riktade kanterna, nämligen

$$
C=\binom{2E}{k}.
$$

Hela tillståndsrummet har MC element. Regeln permuterar dem eftersom den har en exakt invers. Om varje tillstånd är lika sannolikt från början är varje tillstånd fortfarande lika sannolikt efter valfritt antal steg. Varje graf har alltså sannolikhet 1/M vid varje bestämd tidpunkt. Samma sak gäller när varje bit tänds oberoende med samma sannolikhet på en likformigt vald graf, genom att summera över k.

**Enskilda nät kan förändras kraftigt samtidigt som hela fördelningen är exakt oförändrad.** Det gäller likformighet över namngivna grafer. Olika former kan ha olika många namngivningar. Startfamiljerna i C uppfyller inte antagandet om likformig graf, så detta bevis ersätter inte mätningen.

**Hur mycket ordning måste tillföras?** Anta nu att vi vid varje graf väljer likformigt bland bara m av de C möjliga pulsmönstren. Ett urval av grafer som utgör andelen q av alla grafer har plats för exakt qMC sluttillstånd. De Mm tillåtna starttillstånden måste alla ha olika slutpunkter vid en given tid. Därför gäller

$$
P(\text{graf i urvalet vid tid }t) \le \min(1,qC/m).
$$

Vill vi få alla körningar till en formklass som omfattar en tusendel av graferna krävs därmed minst log₂(1 000) ≈ 9,97 bitars begränsning av startmönstren, mätt som log₂(C/m). Det är ett nödvändigt villkor. Det säger inget om huruvida just vår regel kan lyckas eller om grafen någon gång under en lång körning besöker klassen.

## Granskning och reproduktion

Alla 192 startfall återställdes exakt, inklusive pulser, både med och utan byten. En alternativ implementation med vägvalet från 25C prövades mot alla 1 024 bittillstånd på det lilla trädet med sex noder, 768 steg i slumpförsök och 32 steg i ett test med sex samtidiga byten. Kontrollerna omfattade även omnumrering och omvänd lagringsordning för grannarna.

En separat fullständig uppräkning på alla 70 namngivna trevalenta enkla grafer med sex noder gav 10 710 tillstånd med två pulser och 57 120 med tre. Efter ett steg förekom varje sluttillstånd exakt en gång, 153 respektive 816 per graf. Med två pulser gick 360 tillstånd från tvåfärgbar graf till icke tvåfärgbar och lika många åt andra hållet. [Kontrollresultat](../experiments/rewire/checks.json)

Kör från repots rot med Node.js och Python 3.11 eller senare. Beräkningen använder standardbiblioteken och [grafkoden från 25C](../experiments/branches/graph.cjs).

```sh
node experiments/rewire/paths.cjs
node experiments/rewire/scale.cjs
node experiments/rewire/window.cjs
node experiments/rewire/audit.cjs
python experiments/rewire/analyse.py
python experiments/rewire/build.py
```

Med Playwright och Chromium tillgängliga kan `node experiments/rewire/check-report.cjs` även återskapa bilden och jämföra de ritade kopplingarna med simuleringen vid alla 448 tidpunkter i två skärmbredder. Variabeln `CHROME_BIN` kan ange sökvägen till Chromium.

## Slutsats för H1 och förslag till 25E

Modellen ger återkoppling mellan transport och geometri. Vi har lagt in relationer och en möjlighet att ändra dem. Vi har bevarat pulsantal, men saknar ännu en fysisk energitolkning, interferens och en härledning av rummets dimension ur samma regel.

Nästa fråga är om **ordningen i pulserna** kan överföras till nätet. Börja från samma slumpnät och håll pulsantalet fast. Jämför fria placeringar med synkroniserade par som väljs enbart genom lokala grannskap. Mät hur många startmönster som utesluts, om nätens avstånd och bollvolymer systematiskt ändras och hur länge en skillnad består. Då kan vi börja räkna på vad det kostar i information att forma ett rum.
