# Vad har vi stöd för?

**Granskning den 21 december 2026** · [Beslut](sector-result.md) · [Manuskript](sector-paper.md) · [Äldre evidensgranskning](evidence-audit.md) · [Litteraturöversikt med 48 arbeten](related-work.md)

## Urval och bedömning

Denna granskning gäller om projektets resultat kan motivera en enda reell amplitud per nod. Jag utgick från projektets [tidigare läge](https://github.com/izaxon/dot-product-checks/tree/38577070a35adf069afdd41edeae66f820bc8176), de äldre granskningarna, rapporterna och deras sammanfattningar. För den nya mätningen återlästes råa vågbilder och grannlistor från 27P. Övriga serier sammanfattas efter relevans. De är inte alla oberoende omkörda eller verifierade här.

| Del av projektet | Slutsats som går att använda | Vad som återstår eller redan ingick |
|---|---|---|
| [Dubbelspalt och representation](representation-study.md) | Ett särskilt fält på ett schackbräde kan beskrivas exakt med en reell amplitud per nod. | Färgningen bär fasuppgifter. En korrekt summerad kurva kan dölja stora lokala fel. |
| [04–06b](evidence-audit.md) | Tecken och fas styr hur bidrag förstärker eller släcker varandra. | Likhet på kort tid mellan två lagar kan uppstå även i en passiv kontroll. |
| [07](recover.md), [08](law.md), [09](scale.md) | Precisa frågor om rekonstruktion, nödvändiga bevarandekrav och skalvikter. | Försök 08 är en separat matematisk kandidat. Den förutsätter Fourierstruktur och en given energiform. Ingen prioritet fastställd. |
| [10–11](inverse.md) | I en bestämd familj går det att återfinna ett nät från en mätserie. | Att återfinna en graf säger inte hur många tal som krävs för att driva vågen. |
| [12–16](feedback.md) | Återkoppling och rörliga koncentrationer förekommer på särskilt förberedda nät. | Faser, geometri och i flera fall kantoscillatorer tillför information. |
| [17–20](matched-pairs.md), [21](memory.md), [22](weak-probe.md), [23](tomography.md) | Omedelbar respons, prognos och observerbarhet kan skiljas åt. För 23 finns ett ändligt minimaxresultat. | Historik, val av sond och omstarter har ett pris. En skarp gräns för en frågeklass gäller just den klassen. |
| [24A–D](spontaneous.md) | Den provade koncentrationen kan överleva en reduktion av kantminnet. | Den är beroende av förberedelser. Antalet reella komponenter per nod kvarstår. |
| [25A–J](growth.md), [25K–T](25t-result.md) | Lokala bitregler kan bära minne, bygga vägar och ge rörelse och rytm. | Bitars placering, portar, länkar, scheman eller symmetrier ingår. Ingen generell interferenskod visades. |
| [25U](25u-result.md), [25V–X](25v-result.md), [25Y–Z](25z-result.md) | Avgränsade möjlighets- och omöjlighetsresultat för specifika energier och förenklade regler. | Energier och tillståndsrum varierar. Delresultaten kan inte läggas ihop till en enda modell. |
| [26A–G](26-result.md) | De förberedda kontrollerna återkommer. Oberoende faser ger inga långlivade paket i urvalet. | Ändrade vikter i R skapar inte nya grannar. |
| [27A–P](27-measurements.md), [28A](28-result.md) | Lokala omkopplingar ger stark gruppstruktur och påverkar vågen. Det strängare enskilda bytesprovet missade en storlek. | Att förutsäga vilken grupp en granne tillhör är ett betydligt svagare krav än att återskapa hela vågen. |

## Riktad sökning efter föregångare

Jag sökte på engelska i webbsökning och i arXiv-material och kontrollerade särskilt nedanstående närliggande källor. Tabellen skiljer på vad en källa faktiskt visar och hur den påverkar anspråket här. Den tidigare litteraturgenomgången föregår 27P. För 08 och 23 gäller fortfarande den äldre bedömningen. Deras fullständiga originalitet har inte utretts på nytt i denna avgränsning.

| Sökspår | Närmaste belägg som kontrollerades | Bedömning |
|---|---|---|
| `bipartite quantum walk real imaginary amplitudes` | [Pemberton-Ross, Kay och Schirmer, lemma 2](https://arxiv.org/pdf/1003.4290) behandlar tillstånd med reella och imaginära amplituder i varsin del på ett kontrollerat nät. | Den statiska koden har föregångare. Att upptäcka den genom dubbelspalten ger inget prioritetsanspråk. |
| `bipartite graph gauge time symmetry` | [Biamonte och Turner](https://arxiv.org/abs/1703.02542) kopplar grafstruktur och fasbyten till tidssymmetri. | Samma sorts paritetsargument är väl etablerade. Tidssymmetri avgör inte om en enda signerad utgång räcker för alla källpar. |
| `continuous time quantum walk dynamic graphs switching` | [Herrman och Humble](https://arxiv.org/abs/1902.01346) använder en följd av grafer. [Herrman och Wong](https://arxiv.org/abs/2106.06015) studerar förenklingar av sådana förlopp. | Även en följd av vågoperatorer är en etablerad konstruktion. Vi kräver rätt avläsning vid varje tidpunkt. |
| `conjugate phase retrieval real vectors rank` | [Evans och Lai, lemma 3.4](https://arxiv.org/pdf/1709.08836) ger ranggränsen för realdelen av en komplex Grammatrix av rang ett. | Rangargumentet för en linjär avläsare är elementärt och har kända byggstenar. Kontinuitetsargumentet i sats 1 kräver ingen linjär avläsare. |
| `rank 2 L1 principal component binary optimization` | [Markopoulos, Karystinos och Pados](https://arxiv.org/pdf/1405.6785) ger en metod med sortering för rang två. | Optimeringen över fria tecken i vår felmätning är en tillämpning. |
| `adaptive oscillator network rewiring` | [Gleiser och Zanette](https://arxiv.org/abs/cond-mat/0605536) beskriver hur fasoscillatorer ändrar sina kopplingar efter koherens. | Samutveckling av vågrelaterade värden och nätstruktur är ett äldre tema. |
| `quantum walk coupled classical oscillators equivalence` | [Zschetzsche m.fl.](https://arxiv.org/abs/2512.03681) studerar överföring mellan kvantvandringar och klassiska oscillatorer. | En simulator med fler tillstånd kan undgå vår begränsning. Antal mekaniska koordinater räknar inte ensamt all dynamisk information. |

Jag fann i dessa källor ingen explicit kombination av kontinuerliga signerade svar på tvåkällscirklar, en nödvändig gemensam färgning för hela grafhistorien och den skarpa korttidskoefficienten för vårt byte. Detta är en begränsad sökning. Synonymer i kontrollteori, matrisanalys, signerade grafer och reella representationer kan leda till tidigare resultat. Ett bevis kan också vara en direkt följd av en känd sats även om formuleringen saknas. Inget i underlaget avgör vetenskaplig prioritet.

## Vad skulle fälla eller begränsa manuskriptet?

1. **Sats 1.** Konstruera ett kontinuerligt, signerat svar på alla reella tvåkällscirklar som bevarar kvadraterna utan gemensam tvåfärgning. Tillåt valfri icke-linjär funktion. Kontrollera särskilt övergångar då en enskild källa ger noll utslag. Beviset använder att raden alltid har norm ett, så en annan källa då kan väljas.
2. **Proposition 2.** Försök sänka koefficienten för det isolerade bytet. Måttet är summan av varje detektors eget värsta fel. En annan ordning för maximering och summering ger ett annat problem. Starkare och svagare mätkrav bör inte blandas ihop.
3. **Proposition 3.** Kontrollera att energin verkligen är $3M-z^*Bz$ både före och efter och att gradnormaliseringen används. Ett startfält konstruerat för att uppfylla $H=3M$ är tillåtet matematiskt. Det faller utanför påståendet om nästan alla slumpstarter.
4. **Tolkning.** En diskret automat, ett extra teckenminne, tidsfördröjning, summering över skärmpixlar eller en graf som väljs om för varje sond kan förändra problemet. För sådana modeller är denna slutsats inte en allmän omöjlighetssats.

### Kontroll av den ändliga felgränsen i koden

[Kontrollprogrammet](../experiments/elastic/witness.py) innehåller också en ändlig kontroll av asymptotiken. Sätt $S=\|B_0\|+\|B_1\|$ i operatornorm eller välj en övre gräns. Genom att integrera evolutionsekvationen två gånger och använda unitaritet fås $\|U-I-ihC\|\le (hS)^2/2$. I de tio riktade bidragen från de fem länkarna avviker därför varje relevant imaginärdel från sitt förstagradsvärde med högst $(1+hS)(hS)^2/2$. Den mindre egenvärdesandelen är minst produkten av de två egenvärdena när deras summa är ett. Triangelolikheten och proposition 2 ger då

$$
E\ge\left(\max\{0,\sqrt{7/2}\,gh-\sqrt{10}(1+hS)(hS)^2/2\}\right)^2.
$$

I fyrnodsexemplet med $g=1$ blir kvoten $E/h^2$ cirka 3,499862 vid $h=0,01$ och 3,49999999986 vid $h=0,00001$. Exemplet kontrollerar formeln. Minimaliteten följer av beviset, inte av dessa fyra tidssteg.

**Status.** Manuskriptet är ett internt utkast för kritisk genomläsning. Ingen extern person har kontaktats och ingen oberoende sakkunniggranskning påstås.