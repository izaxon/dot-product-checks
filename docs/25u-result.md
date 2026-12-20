# 25U · Vad händer när regeln bara har sett en puls?

[Lägesbild mot H1](25u-status.md) · [Låst protokoll och regler](https://github.com/izaxon/dot-product-checks/tree/039b7cd02be4e657364f1d86c769ddc540c6248d/experiments/blind) · [Testplan](25u-protocol.md) · [Bevis](25u-math.md) · [Simulator](fyra-utfall.html)

**Växelverkan kan uppstå utan undervisning om möten. Den pålitliga vändningen från 25T uteblev.** Av 124 regler som alla flyttar en ensam puls kunde 27 vända två pulser på fyra bitbyten i någon ordning. Ingen klarade det i alla tillåtna ordningar. Två regler gav i stället ett bestående mönster med en ensam puls efter mötet under slumpmässiga val.

Det här är ett resultat om en förberedd ring med två sidobitar per plats. Vi talar om antal och rörelse hos mönster. Vi har varken identifierat materiella partiklar eller visat att två verkliga partiklar kan försvinna.

## Prova ett möte

Ladda ned [fyra-utfall.html](fyra-utfall.html) och öppna filen utan nät. Välj ett av de fyra exemplen eller slumpa ett förlopp. Alla börjar med likadana pulser på samma platser. Regeln och startläget är konstanta. Bara ordningen på tillåtna bitbyten ändras.

| Slut för regel 25 på 16 platser med fyra tomma platser framför paret | Sannolikhet |
|---|---:|
| En ensam puls medurs | 30,32 % |
| En ensam puls moturs | 30,32 % |
| Alla sidolänkar släcks | 30,75 % |
| Två långa grenar står still | 8,61 % |

Regel 25 valdes som illustration efter försöket. Sannolikheterna är beräknade ur samtliga nåbara lägen med likformigt val av tillåten bit i varje steg. En separat kontroll gav samma värden. Den fasta ringen finns kvar i alla fyra fallen. [Exakta bråk](../experiments/blind/outcomes.json).

## Vad var dolt under sökningen?

25T använde exempel på både rörelse och möten. Här fick [sökningen](../experiments/blind/train.py) bara fyra bitbyten från 210 till 021, en ensam puls som flyttar sig en plats. Vi provade alla ordningar och sparade de kortaste lokala bitvillkoren för varje enskilt steg. Ett villkor används också i spegelbild. 0 betyder ingen tänd sidolänk, 1 bara den inre, 2 båda, X bara den yttre. Vi behöll möjligheten till X från 25S.

284 kombinationer reducerades till 124 olika funktioner. [Samtliga frystes före tvåpulsprovet](https://github.com/izaxon/dot-product-checks/commit/039b7cd02be4e657364f1d86c769ddc540c6248d). Varje regel har fyra villkor med totalt 13 eller 14 bitkrav före spegling. Alla klarade tom bakgrund och en ensam puls i båda riktningarna på 12, 16, 19 och 31 platser. Rörelsen är vald i förväg. Växelverkan följer av hur samma glesa villkor svarar när fler bitar är tända i närheten.

## Huvudprov · direkt kontakt

Från 2112 på en annars tom bakgrund av sidogrenar mätte vi om samma fyra platser blir 1221 efter fyra bitbyten. Alla 24 möjliga ordningar för de fyra nödvändiga ändringarna kontrollerades. Även val som omedelbart förstör möjligheten räknades med när sannolikheten beräknades.

- 97 regler saknade en sådan väg.
- 27 regler hade sex lyckade ordningar vardera. Bästa sannolikhet var 2/9 vid likformigt val i varje steg.
- 0 regler gav säker vändning. Därmed kunde ingen klara hela garantin från 25T. Den positiva kontrollen med 25T gav åter 52 ändringar mellan färdiga vändningar på 16 platser.

En utåtriktad slutform kan själv vara blockerad. Fyra korrekta bitbyten räcker därför inte för att visa fortsatt fri rörelse.

## Öppet prov · start på avstånd

Här började pulserna med sex lediga platser i båda luckorna på ringen med 16 platser. Vi följde alla möjliga bitval upp till 20 000 olika lägen per regel. Samma läge i olika rotationer räknades en gång.

- Alla 124 hade minst en väg till kontakt. För 84 hittades en väg till utåtriktad form. Dessa två observationer behöver inte gälla samma väg.
- 48 grafer kunde följas färdigt. Av dem hade 46 ett nåbart stopp, 47 en cykel och 43 en sluten cykelklass med fortsatt aktivitet. Kategorierna överlappar.
- För 76 regler nåddes gränsen. Saknade utfall i dessa sökningar kan inte uteslutas.

Vi körde också 64 slumpföljder per regel, totalt 7 936. Av dessa stannade 3 539 inom 512 bitbyten. Resten hade fortfarande ett tillåtet val vid gränsen. I 620 följder nåddes exakt kontakt och i 60 av dessa syntes senare exakt utåtriktad form. Det svagare kriteriet med två rena pulser först nära och senare längre från varandra uppfylldes i 393 följder. Det säger inget om huruvida samma individuella objekt överlevde.

[Resultat per regel](../experiments/blind/results.csv) · [Summering](../experiments/blind/summary.json). Kolumnerna cyclic, closed och weak lämnas tomma för ofullständiga sökningar. Frön för slumpföljderna är 25 000 000 + 1 000 × regelnummer + j, där j går från 0 till 63.

## Efterprov · två pulser blir en

Regel 12 och 19 var de enda två bland de 48 helt kartlagda graferna som saknade stopp. Vi följde upp dem på 11–20, 24, 31 och 64 platser med luckorna så lika som möjligt. Alla 26 tester kunde kartläggas fullständigt, totalt 72 900 lägen summerat över testerna. I varje läge finns en väg till en ensam puls som fortsätter runt ringen.

Vid upprepade likformiga val blir det därför **med sannolikhet ett en ensam puls kvar**. Spegelsymmetrin ger lika sannolik riktning. En väljare som medvetet undviker vissa val kan ändå hålla systemet utanför dessa slutlägen i all oändlighet. [Data](../experiments/blind/sizes.csv) · [Varför slutsatserna skiljer sig](25u-math.md).

## Efterprov · kan pulserna bära en bevarad energi?

Här möter vi ett hinder för [grundhypotesen](foundation.md). Ingen av de 124 reglerna kan bevara en icke-konstant energi som är summan av samma funktion av tre intilliggande platser, om bevarandet ska gälla varje tillåtet bitbyte i varje konfiguration. För 101 regler hittade vi dessutom konkreta vägar som utesluter strikt positiv energi för båda fria pulsriktningarna för en sådan summa med godtycklig fast räckvidd på stora ringar. [Beräkningsbevis och avgränsningar](25u-math.md) · [Rang per regel](../experiments/blind/energy.csv) · [Vägar](../experiments/blind/paths.json).

## Reproduktion

Kör från projektroten med Python 3.11 och Node.js. Beräkningarna använder standardbiblioteken och 25T:s sparade positiva kontroll. För sista kommandot behövs Playwright och Chromium. CHROME_BIN kan ange en lokal webbläsare. Simulatorn har testats utan nät vid 360 och 1 080 pixlars bredd.

```sh
python experiments/blind/train.py
node experiments/blind/test.cjs
node experiments/blind/local.cjs
python experiments/blind/follow.py
python experiments/blind/outcomes.py
python experiments/blind/energy.py
python experiments/blind/audit.py
node experiments/blind/crosscheck.cjs
python experiments/blind/build.py
node experiments/blind/ui.cjs
```
