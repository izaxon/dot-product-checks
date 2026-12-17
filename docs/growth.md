# 25F · Ett rum som växer från fyra noder

17 december 2026 · [Grundhypotes H1](foundation.md) · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/a219d2ec015426b9dc8f6f8bb68084c3b6442aec/docs/25f-protocol.md) · [Matematiska bevis](25f-math.md) · [Kod och data](../experiments/growth/)

**En enda tänd bit räckte för att fyra noder skulle bli 22 594 på nio steg.** Fem olika delvis tända starter gav liknande avståndsskalor. När vi slumpade platserna för lika många delningar fick vi nästan samma resultat. Mycket av formen kan därför förklaras av hur vi valt att dela en nod.

Det mest specifika resultatet gäller i stället **vilka delar som förblir orörda**. I 94 av 4 095 icke tomma fyrnodsstarter finns minst en ursprungsnod som aldrig kommer att delas, trots att hela nätet fortsätter växa obegränsat. Det kan avgöras exakt från de tolv ursprungsbitarna.

![Tre pulser ut från A. Efter fem steg är A fortfarande odelad och de övriga områdena har vuxit.](vaxande-rum.png)

**Prova i [vaxande-rum.html](vaxande-rum.html).** Välj *Download raw file* på GitHub och öppna den sparade filen lokalt. Välj **Tre ut från A**, gå till steg 6 och tryck **Vänd riktningarna**. Först är A den enda ursprungsnod som står kvar för alltid. När pulserna vänds blir B, C och D kvar och enbart A:s område växer. Nätet har då 684 noder i stället för 1 690. Båda starterna innehåller tre pulser. Alla 4 096 mönster kan ställas in för hand. Sidan beräknar de första sex stegen med samma motor som försöket.

## Vad vi lade in

I [25E](25e-bound.md) utgick vi från ett stort likformigt slumpnät av given storlek. Här börjar vi i stället med ett litet, starkt strukturerat frö och låter antalet noder ändras. Det ligger utanför antagandena i 25E. K₄ är den minsta enkla graf där varje nod har tre grannar. Alla fyra noder är redan kopplade till varandra. Varken en viss dimension eller koordinater används av uppdateringen. Vi tillför en gemensam klocka, ett startnät och följande lokala regel.

1. Läs de tre inkommande bitarna vid varje nod. En nod utan ankomst står kvar och sänder ingenting.
2. Ersätt varje träffad nod med tre hörn i en triangel. Varje hörn ärver en av de tre gamla förbindelserna. Även om båda ändarna delas finns en enda förbindelse mellan respektive hörn.
3. Varje hörn sänder sin egen mottagna bit till de två andra hörnen. Ut längs sin gamla förbindelse sänder det XOR av de två andra ingångarna. Det blir en etta precis när deras värden skiljer sig.

Alla val görs samtidigt. Grafen förblir enkel, sammanhängande och trevalent. Lagen har inga riktningar som vänster eller höger. Varje delning bygger uttryckligen en triangel. Trianglarna och att de ritas i ett plan är alltså inga upptäckter om rummets dimension.

## Växer en signalfront?

Vi följer de områden som härstammar från de ursprungliga noderna. Dessa ursprungsuppgifter är mätinstrument och används aldrig i regeln. Vid steg noll finns den första pulsen redan på väg in till mottagaren.

| En puls på K₄ | Start | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Noder | 4 | 6 | 14 | 36 | 102 | 298 | 882 | 2 594 | 7 654 | 22 594 |
| Tända riktningar | 1 | 4 | 16 | 54 | 166 | 504 | 1 516 | 4 504 | 13 336 | 39 360 |
| Nådda ursprungsområden | 1 | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Aktiva ursprungskanter | 1 | 2 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |

Om vi stänger av all utsändning längs ärvda förbindelser får vi 1 026 noder vid steg 9. Bara ett av fyra ursprungsområden har då nåtts. Inre kopiering räcker för tillväxt. Den yttre signalen gör att tillväxten sprids mellan områdena.

Med två ankomster A→B och C→B släcks bidragen mot D ut i första uppdateringen. Var för sig hade de båda gett en etta där. Två riktningar utåt och fyra inre är då tända. Det är en lokal binär utsläckning. Vi har ännu inte härlett någon vågekvation, fasberoende interferens eller energitransport.

### Ett spår som inte går över

Vid granskningen hittade vi ett bestående minne. **En etta som vid delning skickas ut på en ärvd förbindelse stannar i samma riktning för alltid**, även när ändnoderna byts ut. Den nya änden får samma två olika sidobitar från syskonen och upprepar därför samma val. Det gäller inte en godtycklig startbit. [Beviset](25f-math.md) förklarar även hur två samtidiga ettor kan ge permanent tystnad. Vi kontrollerade 67 422 fortsättningar av tända ärvda riktningar i de sex huvudfallen.

Nätet har en växande front och lagrar spår. En fritt passerande våg som lämnar ostörd bakgrund kräver ytterligare mekanismer eller en annan regel.

## Hur mycket av formen bestämmer pulserna?

För varje styrd körning använde vi åtta kontroller med exakt samma antal delningar i varje steg. I dessa valdes platserna slumpmässigt på nätet utan pulser. Kontrollerna använder extern slump och känner till storleksschemat. Vi jämför alltså effekten av **var** delningar sker, givet **hur många** de är.

Vi skattade D som medelavstånd över kortaste vägar från 64 slumpvalda noder till alla andra. Lutningen β passar log D mot log N vid steg 5–9. Om D följer en potenslag kan 1/β tolkas som en effektiv dimension över dessa storlekar. Tabellen visar första uppsättningen mätpunkter. Sista kolumnen är medianen av kontrollernas lutningar.

| Start | N vid steg 9 | D vid steg 9 | β | 1/β | β slump |
|---|---:|---:|---:|---:|---:|
| K₄, en puls | 22 594 | 251,7 | 0,6286 | 1,591 | 0,6323 |
| K₄, två möts | 27 988 | 296,8 | 0,6362 | 1,572 | 0,6322 |
| K₄, riktad trekant | 64 050 | 504,6 | 0,6363 | 1,572 | 0,6314 |
| K₃,₃, en puls | 24 190 | 256,3 | 0,6395 | 1,564 | 0,6315 |
| Kubgraf, en puls | 28 082 | 293,5 | 0,6389 | 1,565 | 0,6326 |
| K₄, alla bitar tända | 67 452 | 544,2 | 0,6409 | 1,560 | 0,6300 |
| K₄, alla noder delas varje gång | 78 732 | 565,7 | 0,6326 | 1,581 | – |

**Två av tre förhandskrav höll.** För de första fem starterna var spridningen i β 0,0108 och största förändringen mellan delintervallen 0,0089. Båda var under 0,05. Men **0 av 5** avvek från kontrollmedianen med minst 0,05. Vi krävde minst fyra åt samma håll. Med nya mätpunkter blev spridningen 0,0069 och största förändringen 0,0171. Fortfarande nådde ingen av fem den tredje gränsen. Sammantaget föll testet för en gemensam pulsberoende skala.

Full delning förklarar varför värdena ligger så nära varandra. Varje steg tredubblar antalet noder och fördubblar avstånden upp till en liten additiv skillnad. För den referensen är gränsvärdet för log N / log D exakt **log 3 / log 2 ≈ 1,585**. Det är en egenskap hos delningsoperationen. Den fullständigt tända starten ger en annan körning eftersom även den kan få inaktiva noder. Vi har inget bevis för ett gränsvärde för den pulsstyrda regeln.

[Alla lutningar](../experiments/growth/fits.csv) · [Avstånd och bollar vid fem radier](../experiments/growth/measure.csv) · [Full delning](../experiments/growth/uniform.csv)

## Vad håller sig stabilt?

Ingen av de sex styrda körningarna behöll en hel ny triangel från steg 4 odelad till steg 9. I fem fall hade även varje enskild nod från steg 4 delats. I K₃,₃ stod en nod kvar. Två symmetriska sidogrenar vid var och en av dess tre grannar ger alltid lika bidrag och därmed noll tillbaka. Den blir aldrig träffad.

Vi täckte även alla tolvbitarsstarter på K₄ genom exakt 218 klasser under nodernas 24 permutationer. Varje klass simulerades sex steg och viktades med antalet motsvarande namngivna mönster. Vi såg att inget nytt ursprungsområde fick sin första träff senare än vid avläsning 3. Efteråt härledde vi [ett nödvändigt och tillräckligt villkor](25f-math.md) och testade det separat på samtliga mönster. Det är beviset som gör att vi kan uttala oss om obegränsad tid.

| Antal ursprungsnoder som aldrig delas | Icke tomma mönster |
|---|---:|
| 0 | 4 001 |
| 1 | 84 |
| 2 | 6 |
| 3 | 4 |

Den tomma starten står helt stilla. Alla andra växer utan övre gräns. En nod kan vara kvar medan dess grannar fortlöpande byts ut. Vi har inte visat någon rörlig partikel eller stabil fysisk kropp.

[Förlopp och första ankomster](../experiments/growth/history.csv) · [218 klasser](../experiments/growth/orbits.csv) · [Fördelning efter pulsantal](../experiments/growth/permanent.csv)

## Vad kostar tillväxten?

Varje delning ger två extra noder, tre extra kanter och sex extra bitplatser. Från en enda etta på K₄ fick vi vid steg 9 sammanlagt 67 782 riktade bitplatser, varav 39 360 var tända och 28 422 släckta. Alla värden följer deterministiskt ur starttillståndet och stegtalet. Lagringsutrymmet ökar utan att ny oberoende slump tillförs.

En ny triangel har alltid en tänd intern riktning. Vi kan därför hitta de senaste delningarna och läsa av deras ursprungliga ingångar lokalt. Alla sex huvudfallen återställdes nio steg utan historik, upp till nodnamn. Inversen gäller tillstånd som regeln kan producera. Ett tillstånd med bara en etta saknar föregångare. Antalet ettor minst fördubblas i varje icke tomt steg. **Modellen saknar en visad bevarad fysisk energi och uppfyller därmed ännu inte H1.**

## Förslag till 25G

Pröva om en enda puls kan **flytta vidare efter en delning utan att lämna kopior**. Behåll trevalens, omnumreringssymmetri och en lokal invers. Granska först ett helt symmetriskt vägval. Kan en puls välja en av två likvärdiga grenar utan extra information? Om en bit måste tillföras, pröva om den kan lagras i själva grannskapet och återvinnas vid nästa delning. Jämför samma tillväxtoperation med och utan denna information.

## Reproduktion

Kör från repots rot med Node.js och Python 3.11 eller senare. Beräkningen använder standardbiblioteken, slumptalsgeneratorn och CSV-skrivaren från 25D.

```sh
node experiments/growth/run.cjs
node experiments/growth/audit.cjs
node experiments/growth/reverse.cjs
python experiments/growth/score.py
python experiments/growth/permanent.py
python experiments/growth/build.py
```

En andra full körning gav samma sex CSV-filer byte för byte. Med Playwright och Chromium installerade återskapar `node experiments/growth/check.cjs` bilden och testar de 218 klassrepresentanterna, uppspelning och reglage i två skärmbredder. Variabeln `CHROME_BIN` kan ange webbläsarens sökväg.
