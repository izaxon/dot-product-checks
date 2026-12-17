# 25G · En puls, två rum

17 december 2026 · [H1](foundation.md) · [25F](growth.md) · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/d2cce6ad16bac606e7781b41b6eac41997167967/docs/25g-protocol.md) · [Bevis](25g-math.md) · [Kod och data](../experiments/single/)

**Ja, en enda puls kan fortsätta genom ett obegränsat växande nät utan att kopieras.** Det räckte med sex noder i ett triangulärt prisma. Med samma regel och samma mottagare kunde vi få två olika slags geometri genom att flytta den enda tända biten till en annan inkommande kant. I ena fallet växer medelavståndet logaritmiskt med antalet noder. I det andra växer det linjärt.

![Steg 28. I första nätet följer pulsen den växande ytterkanten. I det andra vänder den vid varje steg.](en-puls.png)

**Prova i [en-puls.html](en-puls.html)** via *Download raw file* på GitHub. Öppna den sparade filen lokalt och tryck **Start**. Följ pilen in till B i båda graferna. Gå fram ett steg i taget med **+**. Efter första steget har båda graferna fortfarande samma form. Efter andra steget kan du dölja pilen och ändå avgöra hur den startade. Sidan beräknar de första 60 stegen med samma kod som försöket.

## Vad vi lade in

I 25F växte antalet tända riktningar minst dubbelt per steg. Här bär grafen exakt en riktad etta. När den når en nod ersätter vi noden med en triangel som i 25F. Varje hörn ärver en av de tre gamla förbindelserna. Vi skickar ettan vidare på precis en av dem och släcker alla andra riktningar.

Vägvalet beror bara på trianglar i grannskapet före delningen. Kalla en nod som ingår i någon triangel för T. Föreställ dig vägarna som tre portar.

- Om mottagaren ligger i exakt en triangel har den två inre grannar och en yttre. Titta på de två inre grannarnas egna länkar ut ur triangeln. Leder precis en till en T-nod byter vi plats på den inre grannens port och den yttre porten. Leder båda till T-noder byter vi de två inre portarna. Leder ingen till en T-nod byter vi inga portar.
- I alla andra fall byter vi plats på portarna till T-grannarna om precis två grannar är T. Annars behåller vi alla portar.

Pulsen går ut genom den port som motsvarar ingången efter bytet. Om ingången blev kvar vänder pulsen. Nätet behöver inte känna till några varv eller koordinater. **Vi valde regeln för att följa en kedja av trianglar.** Detta är ett konstruktivt exempel. Vi har varken sökt igenom alla tänkbara regler eller visat att typiska slumpnät utvecklas så här.

## Huvudförsök · minsta frö och fortsatt rörelse

På fyra noder i K₄ med puls A→B är C och D helt likvärdiga. Att byta deras namn ändrar ingenting observerbart. Ett entydigt val mellan dem skulle bryta symmetrin. För en deterministisk, namnoberoende regel med en utgående ärvd kant återstår bara att vända. Samma spegling överlever varje sådan delning.

Dela nu C en gång **före** starten utan att ändra A→B. Det ger två trianglar ABD och A′B′D′, sammanbundna av AA′, BB′ och DD′. Om D delas i stället blir utfallet detsamma upp till omnumrering. Vi tillför två noder och tre kanter. Det behövs ingen extra riktningsbit för varje nytt vägval. Skillnaden mellan A och B′ som ingång till B kan läsas ur nätet.

| Start eller kontroll | Noder efter 16 380 steg | Vändningar | Olika använda utgångskanter | Uppskattat medelavstånd |
|---|---:|---:|---:|---:|
| K₄ | 32 764 | 16 380 | 1 | 4 096,24 |
| Dela C före start | 32 766 | 0 | 8 192 | 23,15 |
| Dela D före start | 32 766 | 0 | 8 192 | 23,15 |
| Samma prisma, alltid retur | 32 766 | 16 380 | 1 | 4 096,31 |

Vid varje mätpunkt valde vi högst 64 olika noder och räknade kortaste vägar från var och en till alla andra. En gammal kant behåller sin identitet när ändnoderna delas. Tabellen räknar de kanter som pulsen **skickats ut på** under stegen. Räknar man i stället de ingångar som lästs av blir det 8 193 i de två rörliga fallen. Den första ingången från A ligger utanför själva varvet. En tidig kontroll i koden antog felaktigt att båda antalen skulle vara lika. Vi behöll båda måtten och kontrollerade skillnaden.

På det fasta prismat utan delningar kommer samma riktade puls tillbaka efter tre steg för A→B. Vid tillväxt blir de första varvlängderna 4, 8, 16, 32 och 64. Varje varv fördubblar antalet vägar runt ytterkanten. Vid slutet av det tolfte varvet ligger pulsens nästa mottagare på grafavstånd 13 från A. Det är viktigt att skilja det avståndet från de 16 380 stegen. [Induktionsbeviset](25g-math.md) visar att både avståndet från A och antalet olika passerade kanter växer utan gräns. Pulsen stannar i de fyra växande ursprungsområdena B, D, D′ och B′. A och A′ står kvar.

**Alla tre förhandskraven för fortsatt transport höll.** Noll omedelbara vändningar, obegränsat många olika passerade kanter och obegränsat växande avstånd till en orörd startnod. Sex är det minsta möjliga nodantalet för en sådan bana i den prövade klassen. Trevalenta grafer har jämnt nodantal och på fyra noder finns bara K₄.

[Mätserie för huvudfallen](../experiments/single/long.csv) · [Alla 18 riktade starter på prismat](../experiments/single/prism.csv)

## Hur vanligt blev utfallet på små nät?

Vi genererade alla enkla sammanhängande trevalenta grafer med respektive storlek, tog en representant per form under omnumrering och provade alla riktade kanter som start. Varje form väger lika inom sin storlek. Samtliga följdes i 128 steg.

| Noder | Olika former | Riktade starter | Utan vändning | Nådde alla ursprungsområden |
|---|---:|---:|---:|---:|
| 4 | 1 | 12 | 0 | 0 |
| 6 | 2 | 36 | 12 | 0 |
| 8 | 5 | 120 | 4 | 0 |

I prismat fortsatte samtliga tolv starter på en triangelsida utan vändning. Alla sex starter mellan trianglarna vände varje gång. Det följer även av symmetrin. För övriga grafer beskriver tabellen bara mätperioden. [Grafkatalog](../experiments/single/catalog.csv) · [Utfall per start](../experiments/single/small.csv)

## Efterprov · exakt samma nät, en annan ingång

Resultatet för de 18 starterna motiverade en längre jämförelse. Vi lade till en körning med B′→B och ordinarie regel. Vi behöll mottagare, graf, klocka och delningsoperation från A→B. Bara ettans startposition ändrades. Vi räknade sedan **samtliga 536 788 995 olika nodpar i varje slutgraf**. Därför ersätter de exakta medelvärdena nedan stickprovsuppskattningarna för just dessa två grafer.

| Efter 16 380 steg | A→B, längs triangeln | B′→B, mellan trianglarna |
|---|---:|---:|
| Noder | 32 766 | 32 766 |
| Kanter | 49 149 | 49 149 |
| Tända riktningar | 1 | 1 |
| Vändningar | 0 | 16 380 |
| Medelavstånd | 23,4951 | 4 096,5000 |
| Diameter | 27 | 8 192 |
| Trianglar | 8 192 | 2 |

Skillnaden i medelavstånd är en faktor **174,36**. Den kommer av hur nätet byggs upp. I det första fallet förgrenas vägarna inåt så att gamla noder ger korta vägar tvärs över nätet. I det andra fallet läggs nya tvärpar till på samma ställe. Det ger två långa stegar med få genvägar. Ritningens form saknar betydelse för mätningen. [Beviset](25g-math.md) visar att medelavstånden växer som Θ(log N) respektive Θ(N). Detta är två matematiska avståndslagar. De fastställer ingen fysisk rumsdimension.

[Extra körning](../experiments/single/bridge.csv) · [Exakta summor](../experiments/single/exact.csv) · [Antal par på varje avstånd](../experiments/single/distances.csv)

### En bit som kan avläsas även om pulsen döljs

Båda nät börjar med två trianglar. När pulsen går runt växer antalet trianglar med en per två steg. När den vänder förblir antalet två. Från steg 2 kan man alltså skilja startklasserna åt med en enda fråga om grafen.

> Finns det fler än två trianglar?

Svaret räcker utan nodnamn, puls eller en kopia av startkartan. Vi måste känna till de två möjliga typerna av start och att minst två steg gått. Vid lika sannolika alternativ motsvarar det en bit. Det är en global avläsning. Vi vet ännu inte om en annan puls själv kan läsa samma bit lokalt.

Vi kontrollerade detta efter huvudtestet med samtliga 18 starter vid varje steg från 2 till 256 efter omnumrering, totalt 4 590 klassificeringar utan fel, samt de två långa körningarna. [Utvalda mättider](../experiments/single/decode.csv) · [Bevis för alla steg](25g-math.md)

## Vad är bevarat?

Varje steg tillför två noder, tre kanter och sex riktade bitplatser. I slutet finns 98 298 bitplatser i vart och ett av prismats två nät. Exakt en är tänd. Det behövs inget löpande tillskott av slumpbitar, men grafen och uppgiften om var ettan finns kräver lagring. Vi har bevarat pulsantalet. Vi har ännu ingen fysikalisk modell för vad det skulle kosta att skapa noderna.

Den enda pulsens källa pekar ut den senaste triangeln. Vi drar ihop den och använder den återställda grafens portbyte baklänges. Alla fem långa körningar återställdes exakt upp till nodnamn efter omnumrering och omblandning av grannordningen. Inversen använder bara graf och puls. Den gäller på bildmängden. I småtestet jämförde vi också med en andra implementation under de tolv första stegen och kontrollerade symmetri, invers, enkelhet och sammanhang.

## Förslag till 25H

Pröva om en andra puls kan läsa den första pulsens spår utan karta, klocka eller global räkning av trianglar. Börja på frysta ögonblicksbilder. Dölj skrivpulsen och välj en riktad startkant likformigt på varje graf. Tillåt läsaren samma begränsade grannskap i båda fallen. Jämför först med hur bra den kan gissa genom att bara titta efter en triangel vid start. Det skiljer en lokal ledtråd från vad en längre färd tillför. Två samtidiga skrivande pulser kräver en egen regel för kollisioner och ett nytt inversbevis.

## Reproduktion

Från repots rot med Node.js och Python 3.11 eller senare. Försöket använder standardbiblioteken, slumptalsgeneratorn och CSV-skrivaren i 25D.

```sh
node experiments/single/run.cjs
node experiments/single/audit.cjs
node experiments/single/exact.cjs
node experiments/single/decode.cjs
python experiments/single/build.py
```

En andra fullständig körning av de tre första programmen gav samma sju CSV-filer byte för byte. Med Playwright och Chromium tillgängliga återskapar `node experiments/single/check.cjs` bilden och testar 122 visade tillstånd, avstånd mot mätdata, uppspelning och två skärmbredder. Variabeln `CHROME_BIN` kan ange webbläsarens sökväg.
