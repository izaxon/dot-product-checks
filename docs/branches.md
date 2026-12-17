# 25C · Måste en puls veta vad vänster och höger är?

17 december 2026 · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/83b1952957b2eaa2ab2a7c8b970dcbc33e395c36/docs/25c-protocol.md) · [Grundhypotes](foundation.md) · [25B](moving-memory.md) · [Kod och data](../experiments/branches/)

**En puls behöver ingen kompass för att hitta en väg. Men något måste skilja vägarna åt.** I ett helt symmetriskt Y går en ensam puls tillbaka. En andra puls kan ändra utfallet. I en stege av fyrkanter räcker själva nätets struktur för att en puls ska fortsätta framåt.

Vi hittade också ett sätt att använda rörelse som ett minne i en förgrening. I ett kompletterande test kunde samma förgrening lagra och lämna tillbaka en bit i taget för samtliga 256 åttabitarsord. På bilden är C den gren som används för läsning. Gren A och B representerar 0 och 1.

![Tre uppmätta tillstånd för en nolla. Pendlingen börjar på C, lagras på A och går tillbaka till C när svaret lämnar korsningen på A.](vagval.svg)

[Öppna filen vagval.html på GitHub](https://github.com/izaxon/dot-product-checks/blob/research/wave-flow/docs/vagval.html) och välj **Download raw file** för att spela upp förloppet lokalt. Figuren ovan går att läsa direkt.

## Samma regel överallt

Varje oriktad förbindelse har två möjliga färdriktningar med en bit vardera. Ett tänt ordnat grannpar (u,v) betyder att en puls befinner sig på u på väg till v. Vid v finns ingen ordnad lista som säger vilken väg som är framåt. Alla förbindelser behandlas på samma sätt.

1. Alla pulser färdas ett steg. Vid varje nod räknar vi hur många som kommit fram. En puls vet genom vilken förbindelse den kom.
2. För varje granne till en nod räknar vi hur många fyrkanter den gemensamma kanten ingår i. Vi markerar också grannen om den tagit emot en puls och det saknas ankomster på exakt två stegs avstånd från noden.
3. Dela in grannarna efter dessa två egenskaper. När exakt två grannar ingår i samma grupp byter deras ankommande bitar plats. I övriga grupper ligger bitarna kvar. Skicka i nästa steg varje bit till grannen där den nu ligger.

Med en grupp om två går en ensam puls från den ena grenen ut på den andra. Om biten ligger kvar går den tillbaka där den kom ifrån. En grupp om tre ger alltså återgång för alla tre. För grupper av storlek större än två är detta vårt regelval. För den ensamma pulsen vid en fullständigt symmetrisk förgrening följer det dessutom av ett symmetriargument.

Grupperna kan beräknas på nytt efter bytet. Fyrkanterna ändras inte och antalet bitar som befinner sig vid varje nod är oförändrat av omflyttningen. Samma omflyttning en gång till återställer därför ankomsterna. Transporten backas genom att vända varje ordnat par. Detta bevisar reversibilitet. Pulsantalet bevaras lokalt vid omflyttningen och globalt under hela steget.

### Vad har vi betalat för?

På en graf med E kanter behövs 2E dynamiska bitar. Vid grad två är det två per nod och vid grad tre är det tre. Inga bitar vilar på noderna som i 25A. Den inkommande grenen bär information om färdriktning, och en puls flyttar ett steg per tick. Beroendet av ankomster upp till två steg bort ger högst tre stegs dynamisk räckvidd per helt tick. Fyrkantsantalet kan räknas lokalt ur grafen. Koden lagrar dessa fasta tal för att spara arbete.

Vi ger fortfarande modellen en graf, möjligheten att skilja sina förbindelser åt, två kanaler per kant och en gemensam uppdateringsordning. Vi valde också att räkna just fyrkanter. Om man i stället anger en fast parning på en trevägsnod finns tre val av vilken gren som lämnas utanför. Det motsvarar log₂ 3 bitar i ideal kodning vid likformigt val, eller två bitar med separat fast kodlängd. Slingsignaturen använder information som redan finns i den valda grafen. Den ger ingen kostnadsfri förklaring till hur grafen uppstod.

## 1. Symmetrin sätter en gräns

Anta att en puls kommer från A och att hela situationen förblir identisk om vi byter B och C. En deterministisk regel som respekterar omnumrering måste då ge samma utfall efter bytet. Utgående bit på B och C måste alltså vara lika. När exakt en puls ska skickas ut kan den varken välja bara B, bara C eller båda. Den enda möjligheten är A.

Mer allmänt är det enda antalsbevarande lokala bytet av tre bitar som respekterar alla sex namnbyten, utan annan information, identiteten. Noll och tre ettor är redan bestämda. Med en etta gäller argumentet ovan. Med två ettor tillämpas samma argument på den ensamma nollan. Vi räknade också igenom alla 3! × 3! = 36 antalsbevarande permutationer. Precis en återstod.

### En starkare följd på ett oändligt träd

Välj ett oändligt regelbundet träd med grad minst tre. Börja med ändligt många pulser och inga andra märken. Låt H vara det minsta sammanhängande delträd som innehåller båda ändpunkterna på alla först tända förbindelser.

**En puls kan högst nå ett steg utanför H.** Varje nod precis utanför H har bara en granne in mot H och minst två likvärdiga grannar längre ut. Från början är alla dessa yttre delträd tomma. Om inget har nått längre än ett steg kan nästa ankomst till gränsnoden bara komma inifrån, högst en bit längs dess enda inre kant. Alla yttre delträd kan byta plats utan att situationen ändras. Samma argument som i Y tvingar tillbaka pulsen. Induktion ger gränsen för alla tider.

Detta gäller deterministisk, omnumreringssymmetrisk transport med ett binärt fack i varje riktning och bevarat antal vid varje nods omflyttning. Det kräver en oföränderlig graf och ingen ytterligare information som bryter symmetrin. Det är ingen allmän gräns för vågor, slumpmässiga regler eller modeller där information kan delas. Y-testets långa armar har grad två, så de omfattas inte av trädsatsen.

## 2. En andra puls kan styra en förgrening

I ett Y med 96 steg per arm startade en puls på avstånd 12 från mitten. En andra startade på en annan arm på avstånd 12 + δ. Vid δ = 1 når den första mitten medan den andra är ett steg därifrån. Den upptagna grenen urskiljs. De två andra bildar ett par.

| Tidsförskjutning | Utgående armar om starten är A och B | Tredje armen använd |
|---|---|---:|
| −1 | A och C | Ja |
| 0 | A och B | Nej |
| +1 | B och C | Ja |
| Övriga heltal från −6 till +6 | A och B | Nej |

Den tredje armen användes i 12 av 78 riktade prov. Samtliga sex ordnade val av startarmar följde samma mönster. Utan den rörliga markeringen blev det 0 av 78. En ensam puls återvände i samtliga fall. Vi ser vilka armar som bär en puls. Vi behöver inte märka pulserna med individuella identiteter.

## 3. Kan en rörelse finnas kvar och läsas på ett Y?

Vi provade alla 1 244 starttripplar som uppfyllde avståndskraven. Samtliga tre pulser gick från början inåt. Vi krävde en utgående puls och två lokalt kvarvarande med exakt period två. Vi mätte även om de två nådde förgreningspunkten under den ostörda perioden.

| Förhandsbestämt utfall | Med markering | Utan markering |
|---|---:|---:|
| Lokalt periodiskt par | 51 av 1 244 | 0 av 1 244 |
| Periodiskt par som besökte mittnoden | 0 | 0 |
| Lagringar med minst en avvikande läsning | 51 | Inga lagringar |
| Lagringar med minst en läsning som bevarade exakt inre tillstånd | 51 | Inga lagringar |

**Själva minnet pendlade på en arm.** I 33 fall rörde det sig över platserna 1–3, i 18 fall över 2–4. Mittnoden fick betydelse när en sond anlände. De 51 fallen är varianter med symmetrier, inte 51 oberoende mekanismer. När den utgående pulsen väl är frikopplad räcker exakt återkomst efter två steg för att bevisa fortsatt lagring i frånvaro av nya störningar. På de ändliga testarmarna gäller det tills en puls kan återkomma från änden. Med oändliga armar kan den inte komma tillbaka.

Vi skickade en sond från avstånd 18 i varje fas och från varje arm. En tom förgrening skickar sonden tillbaka till samma arm, på avstånd 22 efter 40 steg. Tabellen gäller skillnaden mot det tomma Y-nätet efter avdrag av ostörd utveckling.

| Avläsning efter 40 steg | Antal av 306 |
|---|---:|
| Annat yttre svar än vid tomt Y | 270 |
| Utgående extrasignal på en annan arm | 168 |
| Annat svar och exakt samma inre tillstånd som utan sond | 51 |
| Extrasignal på annan arm och exakt bevarat inre | **0** |

En ändrad väg kostade alltså i dessa prov en ändring av minnet. Varje läsning gjordes i en egen kopia. Den stränga kontrollen av det inre omfattar alla riktningar inom avstånd mindre än tolv. En försenad puls på samma arm kan ge ett läsbart svar.

### Efteranalys · en växel mellan minne och rörelse

I 66 av de 168 prov som gav en annan utgång hittade vi ett regelbundet byte. I rätt fas befinner sig två utgående pulser på avstånd 1 och 2 på en arm X. En sond på en annan arm Y kommer in från avstånd 18. Efter 40 steg är det lokala paret i samma fas på Y och en puls har gått ut på X till avstånd 20. Det som tidigare var lagrat bestämmer svaret. Det som kommer in bestämmer vad som lagras härnäst.

Här är det exakta förloppet nära mitten med X = A och Y = B. Plus betyder utåt och minus inåt. OB betyder en puls i mitten på väg mot B. En avlägsen utgående puls från skrivningen är utelämnad.

| Steg efter sondstart | Tillstånd |
|---:|---|
| 16 | A1+, A2+, B2− |
| 17 | A2−, A3−, B1− |
| 18 | A1−, A2−, OB |
| 19 | A1−, B1+, OB |
| 20 | B1+, B2+, OA |
| 21 | A1+, B2−, B3− |
| 22 | A2+, B1+, B2+ |
| 40 | A20+, B1+, B2+ |

Byte av grenarnas namn ger de fem andra ordnade fallen. I motsatt fas kan samma sond lösa upp mönstret. Bytet är inte en allmän regel för godtyckliga ankomster.

## 4. En bit i taget utan återställning

Detta försök tillkom efter det låsta protokollet. Vi valde C som viloläge, A som noll och B som ett. Dessa namn används av försöksledaren för in- och utmatning. Ingen nod får veta dem. Alla kommandon finns redan i starttillståndet.

1. Tre inåtpulser på C vid avstånd 3, 6 och 10 skapar pendlingen på C.
2. En skrivpuls från A eller B flyttar pendlingen dit. Ett svar går ut på C.
3. En läspuls från C flyttar tillbaka pendlingen till C. Vi läser den föregående biten genom att observera om svaret går ut på A eller B.

För bit j, räknad från noll, sätt t = 40 + j(40 + h). Vid start ligger skrivpulsen på avstånd t + 18 och läspulsen på C på avstånd t + h + 18. h är tidsavståndet mellan kommandona. Vi kontrollerar både mellanlägen och hela sluttillståndet. En andra simulering läser av enbart vilken datagren som har en utgående puls på avstånd 20 vid lästillfället.

| Ordlängd | h | Ord rätt | Antal bitar rätt | Steg per ord |
|---:|---:|---:|---:|---:|
| 8 | 40 | 256 av 256 | 2 048 av 2 048 | 680 |
| 4 | 80 | 16 av 16 | 64 av 64 | 520 |
| 4 | 240 | 16 av 16 | 64 av 64 | 1 160 |

Kontrollen utan de tre förberedande pulserna ger inget lagrat par. Då studsar varje kommando tillbaka på sin egen gren, vilket ger ett svar på C vid läsning och ingen avkodad databit på den valda mätplatsen.

**Kapaciteten i mitten är en databit åt gången med ett separat viloläge.** Resten av ordet finns i pulsernas placering utanför mitten. Klockning och avstånd har valts av oss. Testerna visar exakt funktion för dessa förberedda följder. De visar inte robusthet mot allmänna tidsfel eller förmåga att lagra hela ordet samtidigt.

## 5. Samma grad, olika möjlighet att färdas

En ensam puls lämnar inga andra samtidiga ankomster som kan hjälpa den välja. Vi jämförde i stället fyra trevalenta nät. Vi provade alla riktade kanter som start och räknade banor som under 32 steg aldrig direkt gick tillbaka över den kant de nyss korsat.

| Graf | Fyrkanter per kant | Utan direkt återgång | Om fyrkanter ignoreras |
|---|---|---:|---:|
| Kub | 2 | 0 av 24 | 0 av 24 |
| K₃,₃ | 4 | 0 av 18 | 0 av 18 |
| Petersengraf | 0 | 0 av 30 | 0 av 30 |
| Periodisk stege med 320 platser på varje sida | 1 längs sidorna, 2 på tvären | 1 280 av 1 920 | 0 av 1 920 |

På stegen får vardera sidokant samma kännetecken som den andra sidokanten. Tvärkanten blir ensam. Därmed kan samma regel fortsätta en rörelse längs en sida. Inga kanaler har märkts som vänster eller höger. **En del av riktningsinformationen finns redan i grafens slingor.** Det är ett villkorat exempel på transport, inte en spontant framväxande dimension.

På en ring utan korta slingor byts de två portarna om markeringarna är lika. Det motsvarar fortsatt rörelse. Skilda markeringar ger återgång, precis som B2 i 25B. På stegen gäller samma sak om alla pulser ligger på en sida, eftersom tvärkanten har en annan fyrkantsklass. Vi jämförde hela tillståndet vid varje steg i 25B:s skrivningar, med och utan sonder i båda faserna och från båda håll. Alla 1 542 jämförelser på ringen och 1 542 på stegen stämde med en separat endimensionell B2-beräkning.

## Slutsats och nästa fråga

Det räcker med en ankommande relation för att skilja bakåt från övriga vägar. För att välja mellan symmetriska vägar behövdes i dessa prov ytterligare information. Den kunde finnas i andra pulsers läge eller i grafens struktur. Vi har varken behövt koordinater i utvecklingen eller tagit bort det givna nätet.

**Förslag 25D.** Kan rörelsen själv ändra vilka grannar som hör ihop och därmed bana väg för nästa puls? Ett första test bör vara ett lokalt reversibelt byte av förbindelser som bevarar antalet grannar, med full bokföring av vad som lagras i själva grafen. Jämför med oförändrade kanter och kontrollera om en ny sond kan återfinna vägen efter att skrivpulserna har försvunnit. Trädsatsen säger att vi måste redovisa var den första asymmetrin kommer ifrån.

## Reproduktion

[Armval](../experiments/branches/ports.csv) · [Sammanställning](../experiments/branches/summary.csv) · [Lagringar](../experiments/branches/writes.csv) · [Alla sondprov](../experiments/branches/probes.csv) · [Transport](../experiments/branches/transport.csv) · [Kontrollresultat](../experiments/branches/checks.json)

Kör från projektroten med modern Node.js. Inga externa paket behövs. Beräkningen använder endast heltal och ändliga mängder. Y-försöken använder högst 81 steg från start på avstånd högst 10. De når inte grenarnas ändar. Minnesförsöket med pulståg använder längre armar och kontrollerades också på tre obegränsade grenar.

```text
node experiments/branches/run.cjs
node experiments/branches/check.cjs
node experiments/branches/register.cjs
node experiments/branches/audit.cjs
node experiments/branches/lab.cjs
node experiments/branches/check-report.cjs
```

run.cjs genererar CSV-filerna. check.cjs kontrollerar symmetri, invers, antal och omnumrering inklusive omvänd grannlista. Alla 10 240 tillstånd på ett kort Y, en femring, K₄ och en graf med två trianglar som delar kant ingår. register.cjs testar ord samt tomkontroller. audit.cjs räknar om Y med en separat regel i grenkoordinater som bara används för kontroll. lab.cjs bygger figuren och den fristående HTML-filen. check-report.cjs kontrollerar förloppen och reglagen i JavaScript utan grafisk webbläsare.

I tabellerna anger flags och cycles om markeringar respektive fyrkantsinformation används. Armarna 0, 1, 2 motsvarar A, B, C. Kolumnen center anger besök i mittnoden under den ostörda perioden. read anger ändrat svar och turn extrasignal på annan arm. intact jämför innanför mätgränsen. kept kräver dessutom ett läsbart svar. center-raderna i summary.csv har samma nämnare som hela skrivförsöket.
