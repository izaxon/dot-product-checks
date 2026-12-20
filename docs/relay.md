# 25S · Rörelse med en bit i taget

[Grundhypotes](foundation.md) · [25R](priority.md) · [Låst protokoll](https://github.com/izaxon/dot-product-checks/blob/df278643e66041a2d144fd07027f932b08ed41dd/docs/25s-protocol.md) · [Bevis](25s-math.md) · [Interaktiv simulator](en-bit-i-taget.html)

**En ensam puls kan flytta sig på en fast ring med en enda ändrad länkbit per händelse.** Med en lös ytterlänk räcker fyra bitbyten. Om den tända strukturen måste hänga ihop behövs minst sex under försöksvillkoren. Den extra kostnaden är en gren som tänds och släcks igen. Den håller reda på riktningen när resten av mönstret blir symmetriskt.

För två motriktade pulser gav försöket ett negativt resultat. Alla undersökta förlopp på försöksringen fastnade. Den växande ringen och de fördubblade intervallen från 25R har inte återskapats.

Ladda ned [en-bit-i-taget.html](en-bit-i-taget.html) med GitHubs nedladdningsknapp och öppna filen utan nät. Börja med sex byten och tryck **Byt en bit** sex gånger. Vänd sedan startformen eller välj två pulser. Sidan beräknar de tillåtna stegen ur samma tabeller som försöket.

## A · Har de gamla ringarna plats?

De 27 första kontakterna från 25R gav tillsammans 91 olika grafer efter vändningarna. I 90 av dem kunde endera pulsen återbildas ett steg utåt utan att den andra rördes. I en graf kunde bara ena pulsen göra detta. Alla 27 ringar hade minst ett utfall där båda riktningarna fungerade. Varje ringplats kunde bära en lång gren för sig.

Vi provade även att hålla den andra pulsen stilla hela vägen till nästa möte. I 75 av 91 grafer fanns en följd av möjliga pulsformer åt minst ett håll. Detta räknar kompatibla fysiska länkar i de färdiga lägena. Det säger inget om hur ett lokalt program tar sig mellan dem. [Geometrikontroll per ring](../experiments/relay/old.csv).

## B · Sökning efter en lokal regel

På försöksringen har varje plats en egen sidogren av två länkar. Siffrorna 0, 1, 2 anger hur många som lyser från ringen utåt. X betyder att bara ytterlänken är tänd. En puls är en lång och en kort gren intill varandra. Vi sökte en regel som förvandlar 210 till 021. Det målet är valt av oss.

Varje plats får läsa sitt grannskap och invertera en av sina två bitar. Ett ord och dess spegelbild måste utlösa samma beslut på mittplatsen. Vi gick igenom samtliga 24 kortaste ordningar och krävde exakt ett tillåtet bitbyte vid varje delsteg av en ensam puls. Alla oprövade grannskap lämnas i fred. Tabellen körs utan stegräknare eller förflyttningskommando.

| Läsavstånd åt varje håll | Endast sammanhängande, av 12 ordningar | Lös spets tillåten, av 24 ordningar |
|---|---:|---:|
| 1 | 0 | 0 |
| 2 | 0 | 2 |
| 3 | 0 | 4 |

Den först valda regeln gav **210 → X10 → X11 → X21 → 021**. Alla sex funna tabeller klarade tio varv åt varje håll på ringar med 8, 11, 17 och 64 platser. Sammanlagt verifierades 48 000 enskilda skrivningar. En ensam tänd sidobit, inre eller yttre, blev stående för alla sex tabellerna. Ringen var redan tänd i det provet.

## C · Vad händer vid ett möte?

Två pulser placerades mitt emot varandra med sex tomma platser i vardera luckan på en ring med 16 platser. Vi provade alla valordningar genom att följa samtliga nåbara lägen. Målet var 1221 med tom bakgrund i övrigt. Inga nya beslut lades in för mötet.

Den först valda regeln gav 164 nåbara lägen, fem olika stopp och inga cykler. Ingen av de sex tabellerna nådde målet. Samtliga förlopp stannade före eller vid mötet. [Tabeller och resultat](../experiments/relay/search.json).

## Efterprov 1 · Kan pulsen hållas sammanhängande?

Vid fyra bitbyten är det sista mellanläget antingen spegelsymmetriskt eller frånkopplat. [Beviset](25s-math.md) förklarar varför. Vi tillät därför två extra ändringar och sökte igen på en ring med 21 platser. Tre tabeller med läsavstånd tre klarade detta. Ingen med kortare läsavstånd lyckades.

Den första lösningen gav **000210 → 100210 → 100110 → 100111 → 100121 → 100021 → 000021**. Det tillfälliga spåret syns längst till vänster. Även dessa tre tabeller fastnade i tvåpulsprovet. [Alla tre lösningar](../experiments/relay/detour.json).

Vi tog därefter en puls i taget från vardera sidan av de 27 kontakterna och släckte den andra före start. På dessa ursprungliga grafer kan flera ringplatser vara beroende av samma lediga nod. [Grafregeln](../experiments/relay/graph.cjs) hittar vägen genom att lokalt följa tända länkar. Den får ingen lista över ringplatser. När en spets kan tändas på flera sätt provas varje val.

| Sexstegsregel | Obegränsad rörelse möjlig av 54 starter | Säker för alla val | Ringar med minst en säker start |
|---|---:|---:|---:|
| 1 | 13 | 10 | 5 |
| 2 | 21 | 0 | 0 |
| 3 | 4 | 0 | 0 |

[Fullständig kontroll](../experiments/relay/graph.csv). Varje nåbart läge har kontrollerats mot pulsens form, inklusive efter omnumrering av noderna. Ett möjligt oändligt förlopp kräver en nåbar cykel. En säker start kräver att ingen återvändsgränd kan nås. Vi räknar alltid med att en tillåten händelse utförs om det finns någon.

## Efterprov 2 · Stämmer den geometriska förutsägelsen?

Vi valde regel 1 eftersom bara den gav säkra starter i föregående prov. Vi tog sedan samtliga 1 926 rena kontakter från 25R:s separata startserie, återställde deras fysiska grafer och isolerade återigen de två pulserna var för sig. Vi räknade även med de fem kontakter som inte kunde vända i 25R.

| Utfall | Starter av 3 852 |
|---|---:|
| Alla tillåtna val ger fortsatt rörelse | 1 099 |
| Fortsatt rörelse möjlig men vissa val ger stopp | 312 |
| Alla vägar leder till stopp | 2 441 |

Det [geometriska villkoret](25s-math.md) gav samma besked som den uttömmande kontrollen i samtliga fall. Totalt undersöktes 356 911 lägen med fas och 384 083 övergångar, summerat över starter. I 570 av 1 926 kontakter var minst en av de isolerade pulserna säker, i 529 var båda säkra var för sig. [Efterprovets resultat](../experiments/relay/holdout.json).

Dessa tal mäter rörelse från utvalda pulsformer på redan bildade ringar. De mäter varken spontan födelse eller samtidiga pulspar. Faser och positioner finns hos observatören. Själva regeln använder bara den aktuella grafen.

## Tolkning och nästa fråga

Rörelse kan bäras av en följd av lokala bitändringar. En enda tillfällig gren räcker här för att hålla riktningen när huvudformen blir symmetrisk. Vi har fortfarande konstruerat ett mål, sökt en tabell och antagit en ring. 25R:s tillväxt kräver dessutom nya fysiska noder. En bitregel på ett fast nät kan bara ta redan befintliga resurser i bruk.

**25T** bör testa om samma lokala bitregel kan bära både förflyttning och vändning. Kräv inga särskilda möteskommandon. Pröva först om identiska lokala grannskap skulle tvingas till oförenliga beslut. Testa sedan samtliga valordningar på nya ringstorlekar och avstånd.

## Reproduktion

Kör från projektroten med Python 3.11 eller senare och Node.js (testat med 26.5.1). Gamla grafer hämtas ur projektets frön. Sista kommandot kräver Playwright och Chromium. CHROME_BIN kan peka på en lokal webbläsare. Simulatorn har testats utan nät vid 360 och 1 080 pixlars bredd.

```sh
node experiments/relay/old.cjs
python experiments/relay/search.py
python experiments/relay/detour.py
node experiments/relay/test.cjs
node experiments/relay/holdout.cjs
python experiments/relay/build.py
node experiments/relay/ui.cjs
```
