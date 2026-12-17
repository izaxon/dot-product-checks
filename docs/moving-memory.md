# 25B · Kan rörelse bära ett läsbart minne?

17 december 2026 · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/e6c920eef783128eeee88049be6ef4b785f3226d/docs/25b-protocol.md) · [Grundhypotes](foundation.md) · [Kod och data](../experiments/moving-memory/) · [Interaktiv fil för nedladdning](https://github.com/izaxon/dot-product-checks/blob/research/wave-flow/docs/rorligt-minne.html)

**Ja.** Tre inkommande pulser kan lämna två som pendlar. En senare puls kan avslöja den lagrade rörelsen på avstånd. För en av reglerna kan en läsning från vänster antingen bevara eller lösa upp mönstret beroende på när pulsen skickas. I ett kompletterande försök gick det att läsa 128 gånger utan återställning.

![Tre förlopp för regel B2. Från vänster ses fri passage genom ett tomt område, reflektion med bevarat minne samt upplösning av samma minne vid en fördröjning på ett steg.](rorligt-minne.svg)

I [25A](bits.md) gav vi varje plats en egen bit som kunde ligga kvar när alla pulser hade lämnat platsen. Den biten är borttagen. Ett minne i 25B upptar flera platser under en period och kräver två kvarvarande pulser. Tar man bort alla pulser är området tomt. Därmed är trebitsgränsen i 25A fortfarande giltig för dess krav på oberoende lagring i en enda cell.

## Ett exempel som går att följa för hand

Varje nod har två bitar. En går åt vänster, en åt höger. Vid varje tick flyttar vi först båda bitarna i sina riktningar. Sedan kan de byta riktning. **Regel B2** gör det om exakt en av de två närmaste grannplatserna är upptagen och båda platserna två steg bort är tomma. En dubbel ankomst ger alltid en puls åt vardera hållet även om bitarna byts.

Starta tre pulser på −3, 0 och 4. I tabellen står R för höger och L för vänster. Kolumnerna anger tillstånd, utan att ge pulserna några bestående namn.

| Steg | Samtliga pulser | Händelse |
|---:|---|---|
| 0 | −3R, 0R, 4L | Tomt i övrigt |
| 1 | −2R, 1R, 3L | De två främsta pulserna är två steg från varandra |
| 2 | −1R, 2L, 2R | Dubbel ankomst |
| 3 | 0L, 1L, 3R | På plats 0 vänder pulsen. Plats 1 ser också pulsen på 3 och vänder inte. |
| 4 | −1R, 0R, 4R | De två närmaste vänder tillsammans |
| 5 | 0L, 1L, 5R | Mönstret från steg 3 återkommer lokalt |
| 6 | −1R, 0R, 6R | Mönstret från steg 4 återkommer lokalt |

Från steg 4 är avståndet till den utgående pulsen större än två och växer. De två andra är grannar, går åt samma håll och vänder i varje steg. Efter två steg är både platser och riktningar identiska. Det bevisar obegränsad lagring på en ostörd, oändlig kedja. Ett ändligt test under lång tid hade gett ett svagare resultat.

**Varför tre startpulser?** En ensam puls går alltid rakt. En avgränsad rörelse med två kvarvarande pulser och inga utgående skulle innebära att hela tillståndet upprepas. Eftersom lagen är reversibel skulle samma period då ha funnits ända från starten. Två fria, först åtskilda och inkommande pulser har ett obegränsat förflutet med växande avstånd bakåt i tiden. De kan därför inte ensamma skapa en sådan period. Här tar den tredje pulsen med sig information ut ur området.

## Vad sonden faktiskt mäter

För att skriva noll ändrar vi 4L till 4R så att de tre pulserna går åt samma håll. För att skriva ett använder vi tabellen ovan. Vid steg 64 eller 65 lägger vi till en ensam högerpuls på −24. Vi mäter utgående pulser 64 steg senare på eller utanför ±16 och räknar bort signalerna i en ostörd kopia. Läsningen behöver inte inspektera insidan.

| Skrivning | Sondstart | Extra utgående pulser | Lokalt tillstånd efter läsning |
|---|---:|---|---|
| Noll | 64 eller 65 | 40R | Tomt |
| Ett | 64 | −42L | −1R, 0R, exakt som utan sond |
| Ett | 65 | −44L, 40R, 43R | Tomt |

I andra raden återfår rörelsen sin ostörda fas efter växelverkan. I tredje raden sprids informationen utåt. Radering här gäller det lokala minnet. Den globala lagen är fortfarande inverterbar. Vi kan inte identifiera en viss utgående puls med den inkommande sonden. Med sonden från höger byter de båda tidpunkterna roller för detta exempel.

**Faskontroll.** De två sondtiderna ger olika svar i alla godkända skrivningar. För att också jämföra vid exakt samma klockslag gjorde vi ett tillägg. Starten −4R, −1R, 5L når den ursprungliga starten efter ett steg. Vid steg 64 innehåller båda försöken tre pulser totalt och två i mitten, i motsatta faser. Samma sond från vänster vid steg 64 gav en respektive tre utgående pulser efter avdrag. Det går alltså att skilja två lika starka lokala rörelser åt. I det ena fallet förstördes rörelsen av läsningen.

## Hela sökningen

De två familjerna har samma transportsteg. Under det andra delsteget används de ankommande bitarnas beläggning, som inte ändras när riktningarna byts. Därför är det andra delsteget sin egen invers. För att backa hela systemet gör man först samma lokala byten och sedan transport bakåt. Pulsantalet bevaras exakt. En andra implementation kontrollerade även spegling, antal och invers på alla 87 360 ringtillstånd av längd 3–8 för vardera B1 och B2.

- A läser antalet bitar på vardera av de två närmaste platserna. Fem fria spegelklasser ger 32 regler.
- B läser i stället om var och en av de fyra grannplatserna på avstånd ett och två är upptagen. Nio fria spegelklasser ger 512 regler. Två pulser på en plats räknas där som upptaget. A och B skiljer sig alltså även i hur dubbelbeläggning kodas.
- För varje regel prövades 100 starter med högerpulser på −a och 0 och en vänsterpuls på b, där a och b går från 3 till 12. Nollskrivningen hade enbart högerpulser. Ingen blandning av regler eller tidsberoende växling används. Varje lyckad skrivning lästes från båda håll vid båda tidpunkterna i separata kopior.

| Förhandsbestämt utfall | A | B |
|---|---:|---:|
| Regler med minst en lyckad skrivning | 0 av 32 | 128 av 512 |
| Regel och start med lagring | 0 av 3 200 | 640 av 51 200 |
| Läsbart i samtliga fyra prov | 0 | 640 |
| Läsbart med exakt bevarat inre i minst ett prov | 0 | 400 |
| Regler med sådan bevarande läsning | 0 | 80 |
| Bevarat inre vid alla fyra läsningar | 0 | 0 |

Av 2 560 enskilda läsningar gav 800 ett avvikande yttre svar och exakt samma inre tillstånd som referensen efter 64 steg. Övriga läsningar kunde exempelvis flytta eller lösa upp mönstret. Bevarande avser hela intervallet [−15,15] vid slutet av provet. Alla godkända fall gav ett avvikande svar i alla fyra prov. Vi har inte visat att läsningen är skonsam oavsett fas.

**Förhandsvalet blev B1 med a = b = 3.** B1 vänder om precis en plats på avstånd två är upptagen och båda på avstånd ett är tomma. Vid jämna tider från steg 2 är paret −1L, 1L och vid udda tider −2R, 0R. Den tredje pulsen går utåt. Efter steg 3 är den isolerad från paret, som vänder varje steg. Svaren i alla fyra sondprov kan skiljas från fri passage. Ingen av de fyra bevarar det exakta inre tillståndet. B2 med a = 3, b = 4 är det första exemplet i samma ordning som även klarar bevarande läsning. Därför visar figuren B2.

### Varför just 128 regler?

Följande klassificering kom efter körningen och kontrollerades mot samtliga 54 400 beslut. För B räcker tre frågor om villkoret för en vändning.

- u₁ anger om en enda upptagen granne på avstånd ett ger vändning.
- u₂ anger samma sak på avstånd två.
- v anger om en granne ett steg bort på ena sidan och en två steg bort på andra sidan tillsammans ger vändning.

I det prövade intervallet lyckas skrivningen precis när a = 3, v = 0 och antingen (u₁,u₂) = (0,1) med udda b eller (1,0) med jämnt b. Sex oberoende tabellbitar återstår. Det ger 2 × 2⁶ = 128 regler, med fem b-värden per regel. Resultaten är därför starkt besläktade. De 640 träffarna är inte 640 oberoende bevis på olika mekanismer.

**Förklaring av mötet.** De två framförvarande pulserna kommer först på avstånd p, där p är 1 för udda b och 2 för jämnt b. Vänder båda där, frigörs en utgående puls och det återstående mötet blir en vanlig tvåpulskollision. För att skriva måste de först passera varandra, alltså uₚ = 0. Den vänstergående pulsen kan därefter hamna mellan två högergående som fortfarande håller avstånd a.

När a = 3 ser den i ett steg en granne på avstånd p bakom sig och en på avstånd 3 − p framför sig. För att binda ett par måste den fortsätta åt vänster medan den vänstra ytterpulsen vänder. Det är precis v = 0 och u för avstånd 3 − p lika med 1. Den andra ytterpulsen går vidare och kan inte komma tillbaka. Om den mellersta vänder men den vänstra fortsätter, går alla tre åt höger i ett steg. Samma grannmönster vänder då tillbaka den mellersta, som fortsätter sin passage. Om både den vänstra och den mellersta vänder går de isär.

Vid a > 4 kan mitten aldrig se båda ytterpulserna samtidigt. Vid a = 4 är enda sådana läget två platser till vardera, vilket kräver jämnt b och u₂ = 0 för att nås. Ytterpulserna fortsätter då båda åt höger. En eventuell vändning i mitten varar bara ett steg. En dubbel ankomst ändrar inte de två bitarna, och den tredje är då minst tre platser därifrån. I A kan en plats aldrig se båda ytterpulserna samtidigt under denna passage. Det utesluter den beskrivna bindningen för dessa trepulslägen, inte andra regler, större startgrupper eller andra mått på minne.

## Efterprov med ett helt pulståg

Vi gav B2 alla läspulser redan vid starten, utan att ändra tillståndet under körningen. De rör sig åt höger från positionerna −88 − jg för j från 0 till antal sonder minus ett. Avståndet g var 16, 32 eller 64. Vi prövade 1, 2, 8, 16 och 128 sonder samt kontrollen där hela tåget startar en plats längre till vänster. Detta test valdes efter huvudkörningen.

| Start, 128 sonder, g = 64 | Vänsterut vid slutet | I mitten | Totalt |
|---|---:|---:|---:|
| Noll | 0 | 0 | 131 |
| Ett | 128 | 2 | 131 |
| Ett med ett stegs försening | 1 | 0 | 131 |

Efter 8 256 steg återstod i det andra fallet precis −1R, 0R och en utgående högerpuls från skrivningen, plus 128 vänsterpulser på −42 − 64j. Förseningen gav 8 257 steg och upplösning vid första läsningen. Alla tre avstånd gav samma skillnad. Tåget kodar en bestämd rytm utifrån. Vi har inte skapat en egen tidsreferens eller visat robusthet mot allmänna störningar.

## Vad vi sparade och vad det kostade

| Egenskap | 25A | 25B, B2 |
|---|---|---|
| Dynamiska bitar per plats | 3 | 2 |
| Stillastående minnesbitar | 1 | 0 |
| Maximalt avstånd som kan påverka ett helt steg | 1 | 3 |
| Vad som bär ett bestående spår | En lokal bit | Två pendlande pulser över tre platser |
| Sondens timing | En ensam puls läser spåret utan att ändra biten | En enda tidsförskjutning kan lösa upp paret |

Räckvidden tre kommer från ett transportsteg och läsning ytterligare två platser bort. En enskild puls flyttar sig fortfarande ett steg. En ring med N platser har nu 2N dynamiska bitar. Grannskap, riktningskanaler, ordningen mellan transport och byte, den fasta regeln och samtidig uppdatering ingår också i konstruktionen. Ett simuleringsprogram kan använda arbetskopior. Inga sådana kopior bär information mellan stegen i den matematiska regeln.

En stillastående minnesvariabel är alltså inte nödvändig för lokalt läsbart minne under dessa villkor. Minne i 25B binder två enheter av det bevarade pulsantalet. Vi har inte härlett fysisk energi, massa, våginterferens eller rummets dimension. En pulsriktning och en kedja är fortfarande förutbestämda. Vi gör inget anspråk på universell minimalitet eller på att denna regel aldrig studerats tidigare.

## Nästa fråga

**25C. Kan samma minne fungera utan en given linje?** Låt bitarna färdas på riktade förbindelser i ett nät utan koordinater. På en kedja finns en entydig fortsättning framåt. Vid en förgrening kostar ett val av utgång extra information. Första testet bör vara om en lokal, reversibel regel som behandlar likvärdiga grannar lika kan skicka vidare en ensam puls där. Jämför sedan kostnaden för att lägga riktning i själva rörelsen med kostnaden för en fast vägvisare. Om nätets förbindelser ska kunna ändras behöver även dessa ändringar räknas.

## Granskning och reproduktion

[Regeltabell](../experiments/moving-memory/rules.csv) · [Alla skrivningar](../experiments/moving-memory/writes.csv) · [Sondutfall B1 och B2](../experiments/moving-memory/examples.csv) · [Pulståg](../experiments/moving-memory/repeat.csv)

I writes.csv är read och intact bitmasker från lägsta bit i ordningen vänster 64, vänster 65, höger 64, höger 65. phase använder bitarna för vänster respektive höger och anger skillnad i extra utgående signal mellan tiderna. I examples.csv anger probe vilken sida pulsen kommer från. B1 och B2 är tabellnummer enligt protokollet.

Kör från projektroten. Python 3.11 med standardbiblioteket räcker för beräkningarna. scan.py följer positioner och riktningar. audit.py använder två heltal som bitfält, bygger reglerna oberoende och jämför utfallen med CSV. classify.py kontrollerar formeln. phase.py och repeat.py är efterprov. Sista raden kräver Playwright för Node och Chromium.

```text
python experiments/moving-memory/scan.py
python experiments/moving-memory/audit.py
python experiments/moving-memory/classify.py
python experiments/moving-memory/phase.py
python experiments/moving-memory/repeat.py
python experiments/moving-memory/figure.py
node experiments/moving-memory/check-report.cjs
```

[rorligt-minne.html](https://github.com/izaxon/dot-product-checks/blob/research/wave-flow/docs/rorligt-minne.html) körs lokalt efter **Download raw file**. Figuren i rapporten kan läsas direkt utan nedladdning.
