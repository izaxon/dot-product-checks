# Kan vågen bygga sitt eget schackbräde?

**Beslut den 21 december 2026. Vi avslutar denna väg till ett enda reellt tal per nod.** Den normaliserade modellen D+ kan ordna länkarna nästan perfekt. Den exakta representationen från dubbelspalten kräver dessutom en bestämd relation mellan vågens faser. Vi kan visa varför båda kraven inte uppstår tillsammans från de slumpstarter vi använder.

[Manuskript, PDF](sector-paper.pdf) · [Bevis i text](sector-paper.md) · [Fråga och stoppvillkor](sector-protocol.md) · [Kritisk granskning](sector-audit.md) · [Mätvärden](../experiments/elastic/sector.csv)

## Ett enda fall visar skillnaden

![Till vänster en perfekt tvådelad graf. Till höger vågens värden som inte ligger på de två axlarna.](sector-witness.svg)

Vid tid 192,5 i körning 280004 med 256 noder gick **alla 384 länkar mellan de två grupperna**. Ändå försvann **46,02 procent av vågens kvadrerade norm** när vi behöll ett reellt tal per nod enligt schackbrädets regel. Vi valde till och med den bästa gemensamma fasen för bilden.

Varje punkt till höger är en nod. I en exakt kod skulle de gröna cirklarna ligga på den vågräta linjen och de orange fyrkanterna på den lodräta. Två pilar som pekar åt motsatta håll ligger fortfarande på samma linje. Här behöver vi två linjer som bildar ett kvarts varv.

Detta är en förlust vid en matematisk projektion. Vågen tappar ingen energi när vi betraktar den. Ett fel i hela fältet kan döljas när en detektor summerar många signaler.

## Två olika frågor får varsitt svar

**1. Kan ett nät bära en ny våg med ett tal per nod?** Ja, med rätt förberedelse. Om vi kräver rätt intensitet på varje nod under hela förloppet för alla signerade en- och tvåkällsförsök på samma givna grafhistoria, måste en och samma tvåfärgning fungera genom hela historien. Detta gäller för den specificerade linjära referensvågen även om det reella svaret tillåts vara olinjärt men kontinuerligt i tid och källa. Varje lokal intensitet läses som kvadraten av dess reella amplitud.

![Före och efter bytet kan vägarna färgas var för sig. Tillsammans bildar de en triangel.](sector-switch.svg)

Grannbytet i 27 behåller länken bc. Före finns ab, efter finns ac. Tillsammans bildar de tre en triangel som inte kan tvåfärgas. Även om varje enskild bild fungerar finns ingen gemensam färgning. På ett oförändrat fyrnodsnät visar kontrollen i stället både förstärkning och fullständig utsläckning med den enkla koden.

**2. Kan den våg som själv styr bytena hamna exakt i den koden?** För nästan varje slumpstart i normaliserad 27P är svaret nej. För ett perfekt schackbrädesfält måste energin $H$ vara exakt tre gånger den totala intensiteten $M$. Varje grannpar står då vinkelrätt i det komplexa planet och dess blandterm är noll. Både H och M bevaras, så en start med $H\ne3M$ kan aldrig nå dit. Faktorn tre följer av vår tids- och viktnormalisering. Det är ingen naturkonstant.

Vi kan också visa att om två grafer fungerar med samma färgning och fältet redan ligger exakt på axlarna, så blir deras energier lika under hela intervallet. Vår regel behöver en passage genom likhet för att byta. Konstant likhet utlöser inget byte.

## Var det bara ett olyckligt valt exempel?

Vi kontrollerade alla 36 huvudkörningar i [27P](27-transfer.md) med normalisering. Vi behöll den ursprungliga indelningen vid vardera avläsningen. Sedan fick en annan beräkning välja grupper helt fritt i varje bild, även när de bryter mot grafen. Det ger en optimistisk nedre gräns för förlusten inom just denna tvåaxelkod.

| Mätning | Tid 96,5 | Tid 192,5 |
|---|---:|---:|
| Länkar mellan de avlästa grupperna, median | 99,06 % | 99,48 % |
| Exakt tvådelade grafer | 1 av 36 | 4 av 36 |
| Förlust med avlästa grupper, median | 45,57 % | 46,33 % |
| Förlust med helt fria grupper, median | 13,65 % | 13,80 % |

Minsta fria förlust bland de 72 avläsningarna var 8,11 procent. Vid start var medianen 17,15 procent. Det sker alltså en viss förbättring för den fria anpassningen. Storleken på förbättringen är en mätning på detta urval. Beviset utesluter exakt träff för nästan alla dessa slumpstarter, även vid andra tidpunkter. Det ger ingen universell positiv felgräns när nätstorleken växer.

Vi inkluderade också alla 36 omkörningar med marginal för numeriska dödlägen och nio med halverat maxsteg. Ingen ändrade slutsatsen. Minsta uppmätta startavvikelse från $H=3M$ var 0,004626 och största ändringen av avvikelsen vid mättiderna under 0,000000017. Mätplanen [lades in före den nya beräkningen](https://github.com/izaxon/dot-product-checks/commit/200d4b83625bb385d3a74b655b52ff54368cfae9). Materialet hade redan använts för andra frågor.

## Vad vi har avgjort

Den här kandidaten klarar inte det exakta målet. Vi lägger därför ned sökningen efter bättre parametrar för just den kombinationen av kod, startfördelning och bytesregel. Frågan om andra regler kan skapa interferens ur enklare information är fortfarande öppen. Detsamma gäller [H1](foundation.md) om rum, flöden och långlivade paket. En enda dubbelspaltsbild är ett svagare krav än vår prövning.

Det mest intressanta för en utomstående granskare är beviset med två källor och den skarpa felgränsen för ett lokalt byte i [manuskriptet](sector-paper.md). Delarna om fasta tvådelade nät har kända föregångare. Den exakta kombinationens originalitet är inte fastställd.

## Kontrollera själv

På grenen `research/wave-flow` räcker Python utan extra paket för att kontrollera figurens graf, färgning, förlust och ett fyrnodsexempel. Från projektroten körs

```powershell
python experiments/elastic/witness.py
```

[Indata för exemplet](../experiments/elastic/sector_witness.json) innehåller samtliga komplexa värden och länkar. Kontrollprogrammet tvåfärgar grafen från grunden och minimerar felet över rotationer utan att använda manuskriptets slutna formel. Exemplet valdes efter analysen för att visa att även en perfekt tvådelning kan ge stort fel.

`python experiments/elastic/sector.py` behöver NumPy och NetworkX. Det läser tabellerna, jämför med tidigare länkmått, räknar om medianerna och testar bland annat 108 små fall mot fullständig uppräkning av alla teckenval. `python experiments/elastic/sector_figure.py` återskapar figuren.

För hela mätningen behövs även de binära mellanresultaten för P. Följ [bygganvisningen](27-reproduce.md), gå till `experiments/elastic` och kör `python transfer.py go`, `python single.py go` och `python guard.py go pairs` följt av `python sector.py --measure`. Den andra kommandoraden förbereder filer som den befintliga marginalkontrollen behöver. Jämför först med samma kompilator och bibliotek. Efter en plattformsändring kan händelseföljder skilja sig och kontrollen mot arkiverade resultat då avbryta. De analytiska bevisen förutsätter ingen viss numerisk bana.
