# 25K · En rytm utan gemensam klocka

18 december 2026 · [Grundhypotes](foundation.md) · [25J](phase.md) · [Låst förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/3b31644c1cd3b0f98f8a56a780ea60d66d66f77d/docs/25k-protocol.md) · [Bevis](25k-math.md)

**Två pulser kan få gemensamma vändningar utan att följa en global takt.** Från den speglade prismastarten i 25I räcker lokal samordning. Om vi låter en mottagare i taget agera fritt försvinner det tidigare mönstret. Under två särskilda lokala regler återkommer vändningarna efter totalt **4, 8, 16, 32, …** delningar, oavsett vem som tar initiativ.

[Ladda ned utan-klocka.html](utan-klocka.html) med **Download raw file** på GitHub och öppna filen i webbläsaren. Sidan kör samma grafregler lokalt. Välj gärna **Alltid A** först och byt sedan till **Växelvis A och B**. Jämför pulsbesöken vid samma vändning.

## Vad menar vi med tid?

Vi prövade tre saker som går att skilja åt.

1. **Före och efter.** Vissa händelser ändrar vilka val som är möjliga för andra. Två oberoende delningar kan också ge exakt samma slutläge i båda ordningarna.
2. **Ackumulerad aktivitet.** Varje delning ger två nya noder netto. Om observatören känner startstorleken sex går det att läsa ut antalet delningar som S = (N − 6) / 2. Ingen deltagare använder detta tal.
3. **Gemensamma märken.** Båda pulserna vänder i en och samma lokala uppdatering vid skilda mottagare. Indelningen i händelser är vald av oss. Placeringen av märkena i följden av delningar följer av dynamiken.

Det finns ingen tidsvariabel, frekvens eller kö med tidsstämplar i regeln. Den behöver ännu ett initiativ för att något ska ske och en lokal gemensam läsning där vägvalen krockar. Försöket säger inget om hur lång tid som förflyter mellan initiativen.

## Förhandsbestämt test

Vi använde samma [prisma, tända länkar och portval](25i-math.md) som i 25I. En vilande puls följer sin ärvda länk när nätet ändras. Vid samma mottagare behandlas ankomsterna tillsammans. En uppdatering som skulle dubblera en tänd riktning är blockerad. Ingen körning låste sig.

Vi provade alltid A, alltid B, växelvis AB, växelvis BA, 64 likformiga slumplistor, 32 med 90 procent A och 32 med slumpmässiga serier om 1–16 initiativ från samma sida. Samma listor användes i varje modell. De anger vem som föreslår nästa uppdatering. Modellerna kan förbruka olika många förslag. Alla kördes till 4 096 delningar.

| Regel | Hela följden av gemensamma märken | Bådas egna besöksföljder stämde | Fall med gemensam mottagare |
|---|---:|---:|---:|
| En mottagare i taget | 0/132 | 0/130 | 101/132 |
| Gemensam läsning vid lokal konflikt | 4/132 | 2/130 | 0/132 |
| Lokal konflikt och hel triangelpassage | **132/132** | 2/130 | 0/132 |
| Positiv kontroll med gemensamma steg | 1/1 | 1/1 | 0/1 |

Första måttet kräver alla elva märken vid S = 4, 8, …, 4 096 utan andra vändningar. En rent seriell modell kan per definition inte klara det. Därför testade vi även om var och en vände vid exakt sitt eget besök 2, 4, 8, … utan krav på samtidighet. I varje serie nådde båda minst 128 egna besök i 130 fall. Stresstesten med bara A eller bara B som initiativtagare föll utanför det andra måttet.

Vid **lokal konflikt** läser båda mottagarna samma graf när den enas delning skulle ändra den andras omedelbara utgångsport. Bara de fyra fasta listorna klarade hela följden. Vid **hel passage** får en påbörjad väg genom en triangel också slutföras inom samma händelse. Då klarade även samtliga 128 slumplistor testet. Detta är exakta antal på en startgraf. De är inte skattningar för godtyckliga nät.

### Hur olika kan pulsernas egna räkningar bli?

| Initiativ med hel passage | Besök A | Besök B | Gemensamma vändningar |
|---|---:|---:|---:|
| Alltid A | 4 074 | 22 | 11 |
| Växelvis AB | 2 048 | 2 048 | 11 |
| Lika chans, frö 2511001 | 2 006 | 2 090 | 11 |

De två pulserna behöver alltså inte räkna lika många egna händelser mellan märkena. I extremfallet deltar B bara när reglerna kräver en gemensam uppdatering.

## Efterprov · går det att avbryta en passage?

Ja, med ytterligare en lokal regel. Vid högst fyra länkar mellan mottagarna får en mottagare utanför trianglar företräde framför en i en triangel. Annars gäller initiativet. Gemensam läsning vid konflikt finns kvar. Nu görs ett enda vägval per deltagare och händelse.

**Alla 132 listor gav åter samtliga elva märken.** Ett exempel visar vad förturen gör. Efter åtta delningar får A, B och A agera i den ordningen. Om A nu tar de tre följande initiativen är B mitt i en passage fyra länkar bort. Utan förtur kan A gå in för tidigt och bara A vänder vid S = 15. Med förtur får B slutföra sin passage och båda vänder vid S = 16.

Vid en vändning bildas ett lokalt mönster av två förbundna källtrianglar med var sin tänd riktning utåt. En separat avläsare utan räknare undersökte alla 537 768 deluppdateringar i förtursvarianten. Den kände igen alla 1 452 gemensamma vändningarna utan falska signaler. Resultatet var detsamma vid hel passage. I fri ordning gav samma avläsare 15 falska signaler. Den är specifik för den berörda typen av bana.

## Vad fördubblas?

Pulserna rör sig åt var sitt håll runt en ring av triangelblock. Mellan två gemensamma vändningar öppnar och delar de tillsammans varje kvarvarande block framför sig. Vid nästa vändning finns dubbelt så många block framför dem. Det spelar ingen roll hur de fördelat arbetet mellan sig. [Induktionsbeviset](25k-math.md) gäller varje fortsatt initiativföljd för hel passage och lokal förtur på just denna startgraf.

**Gränsen för resultatet** är att vi har konstruerat en aktivitetsmätare och en återkommande lokal signal. Vi har fortfarande en uppdateringsregel, en riktning för tillväxt, en yttre ordning av initiativ och lokal samtidighet. Intervallen växer. Ingen sekund, jämnt tickande klocka, relativistisk tid eller allmän fysisk tidslag är härledd. Inversen för gemensamma steg i 25I kan inte utan vidare överföras till de nya reglerna.

För [H1](foundation.md) är bidraget en mekanism för samordning genom förändrade relationer. Energi, interferens, virvelbildning och spontana lokaliserade paket återstår att förena i samma modell. En naturlig nästa prövning är att ersätta det gemensamma lokala beslutet med signaler som bara får färdas en länk i taget.

## Reproduktion

Kör från rotmappen på research/wave-flow med Node.js och Python 3.11 eller senare. Beräkningarna använder standardbibliotek. Sista gränssnittstestet använder Playwright och Chromium. CHROME_BIN kan ange sökväg till webbläsaren.

```sh
node experiments/clock/run.cjs
node experiments/clock/probe.cjs
node experiments/clock/audit.cjs
python experiments/clock/score.py
python experiments/clock/build.py
node experiments/clock/check.cjs
```

[Alla huvudfall](../experiments/clock/runs.csv) · [Grupper](../experiments/clock/summary.csv) · [Exempel per vändning](../experiments/clock/marks.csv) · [Efterprov](../experiments/clock/probe.csv) · [Kod](../experiments/clock/)

I rådata anger common det gemensamma testet, eligible och local det individuella testets urval och träff. firstMiss avser första avvikande S och badA respektive badB första avvikande egna besök. Tomma avvikelser betyder att ingen skillnad uppmättes under körningen. marks, turnA och turnB kodar vändningar med snedstreck som avskiljare och bindestreck för slutna intervall. shared räknar uppdateringar vid delad mottagare och pairs uppdateringar med två skilda mottagare. I efterprovet anger falseYes och falseNo falska respektive missade signaler.

Testerna jämför det lokala konfliktbeslutet med en separat delning på hela grafen i 13 624 tillstånd på banor från åtta små grafer. De kontrollerar även två omkastade oberoende delningar, en ordningskänslig start och exemplet med förtur. Python räknar om utfall från vändserierna. Två fullständiga körningar gav identiska CSV-filer.
