# 25E · Kan ordning i pulserna bli ordning i rummet?

17 december 2026 · [H1](foundation.md) · [25D](rewire.md) · [Huvudprotokoll](https://github.com/izaxon/dot-product-checks/blob/ee91e982ef44fd266a25529b4a44e71c9e027fa1/docs/25e-protocol.md) · [Efterprotokoll](https://github.com/izaxon/dot-product-checks/blob/5413427e8a059a9761117ee9fcab8cdc2a1257f7/docs/25e-memory-protocol.md) · [Kod och data](../experiments/order/)

**Nätet minns en del av signalernas vägval. Vi såg ingen ny gemensam rumslig skala.** I 1 024 noder gav samordnade pulser drygt fyra gånger så många lokala byten som fria pulser. Trots det nådde inget av de 24 näten våra två gränser för geometrisk förändring tillsammans. En separat kontroll på nya nät visade att vi kunde gissa en tidigare ingång med nära 54 procents träffsäkerhet om vi kände till startkartan.

[Öppna natets-minne.html](natets-minne.html) via *Download raw file* och öppna filen i webbläsaren. Välj mellan fyra nätstorlekar, mättider och enskilda nät i efterprovet. Sidan visar sparade data och fungerar utan nätanslutning.

![Avläsning av samband, träffandel på nya nät och geometrimått vid 1024 noder](natets-minne.png)

## En regel, fyra starter

Vi körde [25D:s motor](../experiments/rewire/engine.cjs) oförändrad. Varje nät har tre grannar per nod. Varje förbindelse bär en bit åt varje håll. Vi parade slumpmässigt ihop halvkanter och avvisade osammanhängande nät, öglor och dubbla kanter. Varje enkel trevalent namngiven graf kan realiseras av samma antal parningar, eftersom de tre halvkanterna vid varje nod kan fördelas på grannarna på sex sätt. Vid ideal slump får vi alltså likformiga sammanhängande grafer.

På varje nät valde vi N/32 separata vägar med sex noder a–b–c–d–e–f. På varje väg kan vi få två lokala par av pulser att mötas, ett vid ab och ett vid ef. Varje ände har två möjliga ingångar utifrån. Vi upprepade samma typ av samband på många platser i starten. Ingen puls matades in senare. Varken vägarna eller deras namn används av dynamiken.

| Fall | Hur pulserna placerades | Fria bitar vid 1 024 noder | Minskning från A |
|---|---|---:|---:|
| A | Välj 128 av de 3 072 riktade kanterna fritt | 762,84 | 0 |
| B | Lokala par med oberoende ingångar | 128 | 634,84 |
| C | b får en puls från c precis när e får en från d | 96 | 666,84 |
| D | Exakt en av b och e får sin puls från c respektive d | 96 | 666,84 |

Antalet fria bitar är log₂ av antalet möjliga mönster **givet startgrafen och de valda vägarna**. I A är värdet log₂ binom(3N,N/8). Varje väg har fyra fria val i B och tre i C och D. Urvalet av vägarna kräver egen information som inte ingår i tabellen. Beräkningen gäller idealiserade fördelningar, inte längden på ett slumptalsfrö. C och D ger samma sannolikhet för varje enskild ingång.

24 nät per storlek och fyra storlekar gav 96 nät, 384 körningar och inga bortfall. Alla vägval hittades i första försöket på varje godkänd graf. Alla körningar gick att invertera exakt. Den låsta referensen för geometrin är grafen vid steg noll.

## Huvudtest 1 · Kan vi läsa sambandet mellan valen?

Vi tittar enbart på om de två gamla kanterna bc och de har samma status. Antingen är båda kvar eller så saknas båda. Vid steg 1 behåller varje berörd nod just den av sina två yttre grannar som skickade en puls. Den andra byts ut. Därför får C alltid lika status och D alltid olika. Det är en följd av regeln. Vid start finns båda kanterna alltid kvar, så en hög andel i en enskild grupp säger inget på egen hand.

| Noder | C vid steg 1 | D vid steg 1 | C sent | D sent | Gap i procentenheter | Nät där C > D |
|---|---:|---:|---:|---:|---:|---:|
| 128 | 100 % | 0 % | 69,08 % | 66,34 % | +2,73 | 14/24 |
| 256 | 100 % | 0 % | 69,04 % | 69,82 % | −0,78 | 11/24 |
| 512 | 100 % | 0 % | 66,85 % | 68,31 % | −1,46 | 12/24 |
| 1 024 | 100 % | 0 % | 72,47 % | 69,33 % | +3,14 | 17/24 |

Sent avser medelvärdet över de sista 16 stegen fram till 2N. Gapet beräknas före avrundning. Vi krävde minst 25 procentenheter och minst 20 positiva nät av 24 vid båda de största storlekarna. **Kravet föll.** Det gäller den här läsaren vid dessa tider. Andra spår kan finnas kvar.

## Huvudtest 2 · Ändras den storskaliga geometrin?

Vi tog först tidsmedel per nät i samma slutperiod. Avstånd är medianen över nät av medelavståndet mellan olika nodpar. Bollar är medelantalet noder inom fyra kanter inklusive centrum. De sista kolumnerna visar genomsnittlig relativ ändring per parat nät.

| Noder | Avstånd A | Avstånd C | Bollar A | Bollar C | Avstånd C mot A | Bollar C mot A |
|---|---:|---:|---:|---:|---:|---:|
| 128 | 5,164 | 5,169 | 40,34 | 40,30 | +0,010 % | −0,088 % |
| 256 | 6,106 | 6,116 | 43,30 | 43,22 | +0,084 % | −0,166 % |
| 512 | 7,095 | 7,094 | 44,65 | 44,64 | +0,007 % | −0,020 % |
| 1 024 | 8,101 | 8,097 | 45,27 | 45,26 | −0,002 % | −0,032 % |

Vi krävde minst 5 % längre medelavstånd och minst 5 % mindre bollar i samma minst 20 av 24 nät. **Inget nät nådde båda gränserna vid någon storlek.** Lutningen log₂ av kvoten mellan medianavstånden vid 1 024 och 512 blev 0,19090 för C och 0,19121 för A. Skillnaden −0,00031 understeg kravet +0,10. Vi har inget stöd här för en ny dimension.

Vid 1 024 noder gjordes i medeltal 48 830 byten i C, 49 512 i B och 11 380 i A. Det mesta av ökningen syns alltså redan när vi skapar lokala par. Vid slutet fanns i genomsnitt 78,7 % av ursprungskanterna kvar i C och 98,4 % i A. Många enskilda länkar kan ändras medan nätets medelavstånd knappt ändras.

[Alla fyra starter och båda bollradierna](../experiments/order/summary.csv) · [Parade jämförelser](../experiments/order/comparison.csv) · [Per nät](../experiments/order/paired.csv) · [Per tidsfas](../experiments/order/phase.csv)

## Efterprov · Minns nätet enstaka ingångar?

I B kan vi med startkartan och kännedom om mittkanterna undersöka **var och en** av de tidigare ingångarna. Om exakt en möjlig ursprunglig ingång ligger kvar väljer vi den. Vid två eller noll avstår vi. Ingen puls behöver observeras. Alla 5 760 ingångsval i B lästes rätt vid både steg 1 och 2 i ursprungsserien. Vid sista steget för 1 024 noder fick vi oväntat 852 rätt mot 646 fel och 1 574 avståenden. Den läsaren valdes efter att huvudförsöket körts.

Vi sparade därför ett separat protokoll före en ny körning med 48 nya nät per storlek. Rätt gav +1, fel −1, avstående 0. En slantsingling vid avstående ger i förväntan träffandelen (1 + medelpoäng)/2. Vi bedömde hela nät över sista 16 stegen. Varje nät gav ett tecken.

| Noder | Rätt | Fel | Avstår | Förväntad träffandel | Nät med positiv poäng |
|---|---:|---:|---:|---:|---:|
| 512 | 29,65 % | 22,17 % | 48,18 % | **53,74 %** | **43/48** |
| 1 024 | 27,89 % | 19,95 % | 52,16 % | **53,97 %** | **46/48** |

Båda storlekarna klarade kravet på positiv medelpoäng och minst 34 positiva nät. Medelpoängen var positiv i alla åtta tidsfaser vid båda storlekarna. Under idealantagandet att ingångsbitarna fortfarande är oberoende rättvisa bitar givet kartan och de observerade graferna, är ett positivt tecken högst lika sannolikt som ett negativt. För oberoende nät blir de övre binomialsvansarna högst 6,84 × 10⁻⁹ respektive 4,18 × 10⁻¹². De beskriver den idealiserade nollmodellen. Simuleringen använder deterministiska slumptalsströmmar.

Effekten är liten. Resultatet visar avläsbarhet med kända platser och startgrannar. Det visar varken ett permanent minne eller att en puls inne i nätet själv kan läsa det. Huvudtesterna står kvar som negativa.

[Utforskande avläsning](../experiments/order/decode.csv) · [96 nya nät](../experiments/order/memory.csv) · [Resultat och tidsfaser](../experiments/order/recall.csv)

## En matematisk gräns och nästa fråga

[Se hela räknebeviset](25e-bound.md). För en likformigt vald namngiven trevalent startgraf och en reversibel regel med högst konstant antal interna bitar per nod blir det i stora nät ytterst osannolikt att ens det bästa möjliga valet av pulser kan få en fast andel av noderna att ingå i korta slingor av begränsad längd vid en bestämd tid. Skälet är att grafklassen vi söker är för liten för att rymma alla de olika ursprung som en exakt invers måste kunna skilja åt.

Gränsen gäller bland annat ett regelbundet sexkantsnät som tänkt mål. Den utesluter inte andra sorters effektiv geometri och förutsäger ingen bestämd siffra vid 1 024 noder. Den gäller asymptotiskt under den idealiserade startfördelningen.

**Förslag 25F.** Börja med ett litet frö och låt nätet växa genom lokala regler. Jämför samma tillväxt med och utan pulsstyrning. Bokför var nya noder och bitar kommer ifrån och kontrollera om regeln själv tvingar fram de slingor vi hoppas se. Mät bolltillväxt och signalvägar utan att ge nätet koordinater. Det är en ändring av modellens antaganden som behöver en egen prövning.

## Reproduktion

Kör från repots rot med Node.js och Python 3.11 eller senare. Beräkningen använder standardbiblioteken, grafkoden i 25C och motorn och måtten i 25D.

```sh
node experiments/order/run.cjs
python experiments/order/score.py
node experiments/order/audit.cjs
node experiments/order/memory.cjs
python experiments/order/memory.py
python experiments/order/build.py
```

[Granskningen](../experiments/order/audit.cjs) kontrollerar grafvillkor, mönster, avläsning och ett urval av avstånd mot en separat bredden-först-sökning. Alla 480 körningar återställdes exakt. En andra full körning gav samma elva CSV-filer byte för byte. Med Playwright och Chromium tillgängliga återskapar `node experiments/order/check.cjs` bilden och testar visningen i två bredder. `CHROME_BIN` kan ange webbläsarens sökväg.
