# 25H · Kan en andra puls läsa den förstas spår?

17 december 2026 · [H1](foundation.md) · [25G](single.md) · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/c5f98d1f26adc0bc4555e73d9c620c348a11b17e/docs/25h-protocol.md) · [Bevis](25h-math.md) · [Kod och data](../experiments/reader/)

**Ja. Den första pulsens startval går att läsa lokalt efter att den försvunnit.** Med bara två besked om den nya pulsen vände eller fortsatte fick vi 91,66 % rätt på det största hela varvet. Med en separat avläsning av hur länkarna sitter ihop inom tre steg kan vi avgöra starttypen exakt från varje plats och vid alla skrivtider från steg två. Den senare regeln hittade vi i ett efterprov.

Den viktigaste skillnaden är mellan att röra sig och att minnas. En puls som bara läses av en gång tjänar i genomsnitt ingenting på att först färdas länge. Kan den däremot spara den första observationen i en bit och jämföra med nästa, kan den skilja näten bättre åt.

![Två lokala vyer av verkliga läsbanor. Inom tre steg syns en extra fyrkant i det högra nätet.](lasa-rummet.png)

**Prova i [lasa-rummet.html](lasa-rummet.html).** Hämta filen med *Download raw file* på GitHub och öppna lokalt. Välj **2 steg** och **Flytta pulsen** några gånger. Gå sedan till **3 steg**. Bilderna visar hur samma två lokala vyer kan upprepas för alltid trots att näten är olika. Tabellen under bilderna visar alla startkanter, inklusive de som är lätta att skilja åt.

## Försöket

I [25G](single.md) började vi med samma sex noder och en enda tänd riktning. Start längs en triangelsida (S) gav en växande ring med förgreningar inåt. Start mellan trianglarna (M) gav en växande stege. I 25H lät vi den första pulsen skriva lika många steg på båda näten. Sedan tog vi bort den, frös länkarna och satte in en ny puls. Den följde exakt samma lokala vägval som i 25G, med tillväxten avstängd.

Den andra pulsen vet varken skrivtid, startkarta, nodnamn eller vilket nät den befinner sig i. Varje mätning gäller en enskild puls. Vi provade alla riktade startkanter med lika vikt. De två möjliga skrivstarterna väger 50 % vardera. Uppgiften är att skilja dessa **två klasser** åt. Vilken av prismats 18 namngivna riktningar som valdes kan inte återskapas ur den omärkta formen.

Vi skiljer mellan tre frågor.

- **T, triangel.** Står pulsen vid en nod som ingår i en triangel?
- **F, färd.** Fortsätter den till en annan granne än den kom från?
- **Q, fyrkant.** Finns en sluten väg med fyra olika noder i den del av grafen som syns inom två steg?

För T och F svarar läsaren S om svaret någon gång är ja under mätningen. För Q svarar den M om den ser en fyrkant. F registrerar bara vägvalet. Själva portbytet kan behöva se tre steg bort. T, F och Q är mätningar som görs av vår läsare. Det finns ingen inbyggd klassificerare i den ursprungliga biten.

## Förhandsprövning

Vid det tolfte varvet hade den första pulsen skrivit 16 380 steg. Vartdera nätet hade 32 766 noder och 98 298 riktade startkanter. Tabellen skiljer andelen rätt i vardera klass från deras medelvärde.

| Läsmetod | Rätt i S | Rätt i M | Balanserad träffandel |
|---|---:|---:|---:|
| Triangel vid start | 75,00 % | 99,98 % | 87,49 % |
| Triangel vid någon av två ankomster | 83,34 % | 99,98 % | **91,66 %** |
| Triangel vid någon av 64 ankomster | 83,34 % | 99,98 % | 91,66 % |
| Fortsätter vid första vägvalet | 58,34 % | 99,99 % | 79,16 % |
| Fortsätter vid något av två vägval | 83,34 % | 99,98 % | **91,66 %** |
| Fortsätter vid något av 64 vägval | 83,34 % | 99,98 % | 91,66 % |
| Fyrkant inom två steg, en avläsning | 100 % | 100 % | **100 %** |

Träffandelarna är exakta frekvenser över de möjliga startkanterna, avrundade först efter beräkningen. De är inte skattningar från oberoende universum.

| Helt varv | Noder per nät | T en gång | T två gånger | Vinst i procentenheter | F två gånger |
|---|---:|---:|---:|---:|---:|
| 9 | 4 094 | 87,45 % | 91,60 % | +4,15 | 91,62 % |
| 10 | 8 190 | 87,47 % | 91,63 % | +4,16 | 91,64 % |
| 11 | 16 382 | 87,49 % | 91,65 % | +4,16 | 91,66 % |
| 12 | 32 766 | 87,49 % | 91,66 % | +4,16 | 91,66 % |

**Samtliga förhandskrav höll.** T vid två ankomster skulle nå minst 85 % och vinna minst två procentenheter på vart och ett av dessa fyra varv. F vid två ankomster skulle nå minst 75 % och Q skulle ge exakt svar på samtliga tolv hela varv. Den lägsta träffandelen för F vid två ankomster bland de tolv varven var 78,57 %.

Vid skrivsteg 0 och 1 fick vi väntade 50 %. Graferna är då likadana efter att skrivpulsen tagits bort. Förbättringen är inte universell vid korta tider. Vid skrivsteg 2 sjönk T från 65,00 till 63,33 % med vår fasta beslutsregel.

## Hur mycket tillför färden?

På ett fryst nät permuterar portbytet de riktade kanterna. Om startplatsen är likformigt vald kommer därför även platsen efter en miljon steg att vara likformig. Vi kan använda samma sensor vid den senare tidpunkten och får då samma träffandel som från början. Detta är ett bevis för varje bestämd väntetid.

För att använda **två** svar räcker en minnesbit för det första svaret plus den aktuella observationen. T kräver att pulsen går ett steg mellan observationerna. F registrerar två vägval. Om pulsen vänder två gånger i följd är den fångad på en och samma kant på den frysta grafen. Ett tredje försök får den inte att ta en annan väg.

Vid hela varv går båda tvåobservationstesten mot **11/12 ≈ 91,67 %** när nätet växer. Om man sparar hela ordningsföljden kan det ibland gå lite bättre. Vid varv 12 når den bästa tänkbara tolkningen av 64 kombinerade T- och F-svar 91,6692 %. Samma tak nås redan med fyra kombinerade observationer. [Härledningen](25h-math.md) beskriver exakt vilka följder som överlappar och varför ännu längre historik inte kan lösa alla fall.

## Efterprov · räckvidd kan vara viktigare än minne

Fyrkantstestet Q blev perfekt på alla hela varv. Vid udda skrivsteg skapas däremot en tillfällig fyrkant i S. Vid steg 5 fick Q därför bara 84,375 % rätt. På just den grafen hittade vi en kant där läspulsen studsar i exakt samma lokala omgivningar som i M. Den ser samma information vid båda ändarna, steg efter steg. Detta är ett motexempel för **alla** läsare som följer samma bana och bara får se den inducerade grafen inom två steg, oavsett minnesstorlek.

Vi prövade därför en ny, lokal fråga.

> Finns det minst två olika fyrkanter helt inom tre kantsteg från mig?

**Ja betyder M. Nej betyder S.** I S finns totalt högst en fyrkant från skrivsteg 2. I M ser varje nod minst två inom tre steg. Detta går att [bevisa för alla senare skrivtider](25h-math.md). Den nya frågan gav noll fel på 1 861 236 riktade starter fördelade över 156 skrivtider från steg 2, inklusive mellanlägen och udda steg.

Därmed är radie tre både tillräcklig och nödvändig för helt säker avläsning från varje plats vid okänd skrivtid från steg 2, givet just dessa två nätfamiljer, dessa lokala vyer och det fasta vägvalet. Räckvidden avser vad sensorn kan se i ett enda ögonblick. Att bara färdas tre steg ger inte samma information.

## Granskning och data

Huvudserien innehåller 57 skrivtider, inklusive de två negativa kontrollerna och mellanlägen med upp till 49 150 noder. Totalt 1 769 556 kombinationer av klass, tid och riktad start. Efterprovet återanvänder många av dessa. Antalen ska inte summeras som oberoende försök.

- [Sammanställning](../experiments/reader/summary.csv) · [Alla klassvisa antal och beräknade tak](../experiments/reader/scores.csv) · [Observationsföljder](../experiments/reader/words.csv)
- [Omnumrering och oberoende kontroll](../experiments/reader/checks.csv) · [Efterprov av räckvidd](../experiments/reader/radius.csv)

I huvudserien kontrollerades att grafen förblev oförändrad och att varje riktad kant hade exakt en föregångare. En oberoende implementation med grannmatriser kontrollerade vägval och sensorer för 21 492 riktade starter på 306 frysta grafer, med alla 18 skrivriktningar i prismat och omnumrerade noder. Alla stämde. En andra körning gav samma fem CSV-filer byte för byte.

## Vad detta betyder för H1

En tidigare puls kan påverka en senare puls via kvarvarande förändringar i nätet. Vi visade detta i två åtskilda faser med en fryst graf. Vi har ännu inte undersökt två samtidiga pulser som ändrar nätet under varandras färd. Avläsning bevisar varken en fysisk kraft eller någon energilag. Den enkla lokala skillnaden mellan graferna följer av 25G:s valda tillväxtregel.

**Förslag 25I.** Ta bort frysningen. Starta en ny puls i ett nät där den första fortfarande färdas. Jämför samma start med och utan den första pulsen, och med en kontroll där enbart nätets tidigare spår finns kvar. Räkna först ut hur två delningar och två samtidiga ankomster ska hanteras utan extra kopior eller förlorad information. Mät sedan om ett nytt vägval går att tillskriva en förändring som skrivits efter den andra pulsens start.

## Reproduktion

Kör från repots rot med Node.js och Python 3.11 eller senare. Beräkningen använder standardbiblioteken och kod från 25D och 25G.

```sh
node experiments/reader/run.cjs
node experiments/reader/audit.cjs
node experiments/reader/radius.cjs
python experiments/reader/score.py
python experiments/reader/build.py
```

Med Playwright och Chromium tillgängliga återskapar `node experiments/reader/check.cjs` bilden och testar de två räckvidderna, uppspelning och 55 valbara skrivtider i två skärmbredder. Variabeln `CHROME_BIN` kan ange webbläsarens sökväg.
