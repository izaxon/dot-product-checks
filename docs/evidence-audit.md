# Vad lärde vi oss av försöken?

Granskad 15 december 2026 mot [källversion 6b21bc7](https://github.com/izaxon/dot-product-checks/tree/6b21bc7b0b67952f801485cc428f1d8aef96a371). [Grundhypotes](foundation.md) · [Litteratur](related-work.md) · [Förslag till prövning](reduction-protocol.md)

**Vår starkaste sammanhängande slutsats är att samma relationer kan bära flera slags dynamik, samtidigt som enkla observationer av dem kan förlora avgörande information.** Vi har ännu ingen körning där en gemensam grundregel ger hela kedjan från relation till geometri, våg, virvelflöde och partikelrörelse.

## Vad underlaget omfattar

Jag har läst de 21 numrerade rapporterna i grenens index, inklusive både 06 och 06b, samt förstudierna. Grenen saknar en entydig koppling mellan förstudierna och numren 01–03. Jag använder därför deras titlar. Antalet HTML-sidor i en tidigare samling är inte en försöksnumrering. För de fyra tidiga fristående HTML-rapporterna har jag använt de inledande resultatavsnitten i de sparade kopiorna. De är inte versionslåsta i denna gren.

Jag har stickprovsgranskat koden som anges nedan och gjort tre fristående kontroller. Övriga tal kommer från ursprungsrapporterna. Detta är en intern granskning utan full omkörning eller oberoende sakkunnigbedömning. En **härledning** är ett argument under antaganden, en **beräkning** gäller ett urval och ett **motexempel** räcker för att fälla det angivna allmänna påståendet. En numerisk tolerans gäller bara den mätning där den kontrollerades.

## Innan den numrerade serien

| Underlag | Vad som håller | Vad det kostar eller lämnar öppet |
|---|---|---|
| [Ursprungliga matriskontroller och dubbelspalt](../README.md) | En matris kan tolkas genom besök i en avbruten slumpvandring. Två vägar kan ge utsläckning när amplituder får tecken och fas. | Matrisidentiteten avgör inte vilken tidsutveckling man ska välja. Simuleringarna prövar ingen fullständig teori om verkligheten. |
| [Representation](representation-study.md) | Ett reellt värde per nod kan bära ett särskilt komplext tillstånd på ett tvådelat nät. | Tvådelningen bär fasinformation. Godtyckliga startfaser och nodberoende potentialer kan lämna delrummet. |
| [Strukturbudget](structure-budget-study.md) | En bra återgivning av täthet eller total energi kan samtidigt ge stort fel i ström eller dissipation. | En komprimerad ögonblicksbild behöver inte fungera som tillstånd för fortsatt simulering. |
| Flödets minsta Fourierbas | Bland 924 möjliga par klarade den bästa projektionen med 18 par 1 % hastighetsfel. Egen utveckling gav 1,14905 %. Det krävdes 19 i den studerade klassen. | Fast stöd, särskilt startfält, diskret referens och provtider. Ingen allmän undre gräns för antal bitar. |
| Välj vågor från start | Sökningen med mindre simuleringar återfann 19 respektive 47 par i grundfallet. | Kostnaden för sökningen och beroendet av horisont och tolerans måste räknas in. |
| När börjar en tom komponent växa? | Om första icke-noll amplitudterm är av grad m börjar intensiteten i grad 2m. Tecken kan skjuta upp starten. | Detta följer redan av att kvadrera en serie. Vågcellen och flödets Fourierpar är olika observationer. |
| Hur långt räcker en rotation? | Två skilda diagonalvikter tillsammans med bevarad norm låser två reella amplituders kvadrater. Tre kan medge utbyte. | Tre projektioner för den komplexa kopplingen är en separat minimalitetsfråga inom vald produktklass. |

## 04–09 · Vilka egenskaper tvingar fram en lag?

| Försök | Resultat | Kritisk gräns och kontroll |
|---|---|---|
| [04](local.md) | I den isolerade trippeln (1,2), (−1,2), (0,4) har två lika längd. Den tredje amplituden är konstant och de andra roterar med frekvens 2,2 Z. | En exakt delmekanism. Isolering, tidskalibrering och kopplingsschema behövs för att bygga en hel våg. |
| [05](birth.md) | Normaliserad intensitet och energi följer samma inledande faslag sin²(φ/2). Flödet kan senare byta vilken fas som ger störst utslag. | Spegelsymmetri och summering av amplituder förklarar likheten. Jämförelsen gäller olika mätstorheter. |
| [06](unified.md) | En liten störning kring valt Eulerflöde efterliknar fri gittervåg i ett band av Fouriermoder. | En passiv markör lyckas nästan lika bra. Det försvagar tolkningen att flödets självkoppling är avgörande. |
| [06b](depth.md) | Heltalsrelationer begränsar första tillåtna fasavvikelsen. Geometrin kan nolla koefficienten och viskositet kan ändra nästa ordning. | Förbjuden term och tillåten men utsläckt term har olika orsaker. Lokal serie ger ingen garanti vid lång tid. |
| [07](recover.md) | Sju fullt aktiva tripplar på åtta märkta Fourierpar bestämmer i exemplet relativa längder och vinklar. Rapporten argumenterar för minimalitet genom uppräkning. | Två dimensioner, teckenregeln och kännedom även om alla uteblivna tripplar ingår. Rotation, spegling och skala kan inte avläsas. Uppräkningen behöver en andra implementation. |
| [08](law.md) | Under specificerade symmetrier återstår 2D-Eulers kvadratiska lag upp till en faktor när E, Z och M₃ bevaras för alla ändliga startpolynom. Fyra par räcker som maximal storlek på varje omedelbart test. | Alla val av par och amplituder krävs. Faktorn kan vara noll. Energin, gittret och medelfriheten antas. Vanlig ändlig projektion kan förstöra M₃. Se [exakta tester](../experiments/law/probes.py). |
| [09](scale.md) | Vågens frekvens och flödets energivikt blir efter normalisering respektive ∣k∣² och dess invers. | Ortogonal additivitet och kvartsvarv används för vågen, formoberoende av skala för flödeskopplingen. Två olika krav på ett redan givet plan. Inversen gäller Poissonproblemet. |

**Granskningspunkt i 08.** Det viktiga bevissteget är att kvartettvillkoret, tillsammans med trippelvillkoret, gör det dubbla additivitetsfelet invariant under heltaliga kolumnoperationer. En primitiv relation ger då en nollkolumn. Det leder till transportformen redan före energikravet. Sista steget använder att två icke-parallella vektorer med olika längder kan sprida en affin relation till resten av gittret. Kontrollräkningen nedan verifierar det särskilda vittnet för tre mot fyra par. En oberoende genomgång av hela beviset bör särskilt kontrollera polarisering, upprepade frekvenser, nollmod och övergången till hela gittret.

## 10–16 · Vad finns redan i nätet?

| Försök | Resultat | Kritisk gräns och kontroll |
|---|---|---|
| [10](network.md) | Samma 29 noder och 81 kanter bär våg, diffusion och kvadratiskt virvelflöde. Av 992 sammanhängande små grafer med 4–7 noder medger 61 en aktiv, symmetrirespekterande regel med räckvidd ett i den testade tensorklassen. | [Koden](../experiments/network/model.py) förfinar en triangulerad sfär. Tre lagar väljs. Global färgförfining väljer konvention och L⁺ kräver global lösning. Lokalt utbyte innebär här inte lokal beräkning av alla indata. |
| [11](inverse.md) | Från en beredning och 2 624 fullständiga sannolikhetsvektorer återfanns 81 kanter och 325 icke-kanter. | Känd enkel grafmodell, märkta sensorer på alla noder och känd tid. [Heltalscertifikatet](../experiments/wave_inverse/certify.py) stöder ett separat entydighetsargument för den grafen. Ett exakt reellt tal kan kräva obegränsad precision. Se navmotexemplet nedan. |
| [12](feedback.md) | Fas kan ändra tecknet på en lokal krökningsändring vid lika initial intensitet och energi. | [Hamiltonianen](../experiments/feedback/model.py) tilldelar varje kant en oscillator, koppling och frekvens. Längd 1/√w är ett tolkningsval. Topologin är fast. |
| [13](particles.md) | Vid g = 12 gav motfas på två 32-ringar 20/32 koncentrationer, varav 15 rörde sig enligt kriteriet. Fast nät gav 0/32. | Små fasstörningar växer i den valda motfasen. [Reduktionen](../experiments/particles/ladder.py) använder antisymmetri. Ett flyttbart sjufönster kan byta topp. Permanens, kollisionstålighet och individuell identitet återstår. |
| [14](inertia.md) | Alla 29 utvalda paket av 64 starter gav vid t = 10 större förskjutningssvar med återkoppling än vid frysning och uppspelning. | Urvalet gjordes före knuffen. Omedelbar respons var identisk. Detta mäter senare återkoppling och definierar ingen universell massa. |
| [15](interaction.md) | Avstånd 10 blev 6,63 vid t = 20 för två märkta fält med delat nät. Separata nät behöll 10. Enfältstestet med uppspelning visar att återkopplingen kan motverka direkt spridning. | [Två fält](../experiments/interaction/model.py) gör identiteten given. I ett fält ändrar relativ fas även interferensen på fast nät. En minskning av avstånd räcker inte för en kraftlag. |
| [16](geometry-waves.md) | En signal når mottagaren trots bruten vågväg när tvärlänkar kopplas ihop. I en separat statisk 3D-beräkning med μ = 0 låg exponenten nära 2. | [En extra fjäder](../experiments/geometry_waves/channel.py) skapar en andra väg. Dimension och återställning väljs. Med μ = 1 ändras den skattade exponenten kraftigt med avstånd. Ingen härledning av gravitation. |

**Varför 08 och 10 inte motsäger varandra.** I 10 finns ett viktigt hinder. En homogen kvadratisk dynamik i ett ändligt antal reella nodvärden som bevarar både summan av kvadraterna och summan av kuberna för alla starter måste stå still. I Σ xᵢ² Fᵢ = 0 utesluter koefficienterna för xᵢ⁴, xᵢ³xⱼ och xᵢ²xⱼxₖ alla termer i Fᵢ utom andra noders kvadrater. Sedan utesluter Σ xᵢ Fᵢ = 0 även dessa. Rapportens alternativa konstruktion är av grad fyra. I 08 arbetar vi med hela frekvensgittret och moment av det rumsliga fältet. Att kräva samma exakta moment av en ändlig nodmodell med kvadratisk lag vore att kräva något vi redan vet är omöjligt.

## 17–23 · Vad kan en observatör veta?

| Försök | Resultat | Kritisk gräns och kontroll |
|---|---|---|
| [17](free-fall.md) | En vridning av fasmönstret ändrar startaccelerationen vid samma energi, intensitet och starthastighet. | Ett direkt motexempel mot universellt lika respons i den modellen. Det lämnar en möjlig approximation för särskilda paket öppen. |
| [18](energy-center.md) | Energicentrets initiala respons byter tecken vid olika styvhet i två fall, omkring 0,5694 och 1,3471. | [Energibokföringen](../experiments/energy_center/ring.py) spelar roll. Att addera en konstant gånger intensiteten kan flytta gränsen utan att ändra intensitetsrörelsen. |
| [19](uniform-field.md) | Två delar av en viktad grannprodukt ger omedelbar respons D och ström J. Relativ spridning i D var 1,484 % för 30 utvalda paket. | Pålagt likformigt fält och urval på samma sorts ring. Liten spridning är inte exakt likhet. |
| [20](matched-pairs.md) | Samma D och J ger samma transport i den jämna låsta ringen under angiven drivning. Ett dynamiskt par skiljer sig med 14,34 % vid t = 1. | [Serieanalysen](../experiments/matched_pairs/series.py) ger första skillnad i ordning Ft⁵ för det konstruerade paret. Därmed faller en allmän sluten modell i D och J för denna dynamik. |
| [21](memory.md) | Sex tidsenheters historik sänkte RMSE vid horisont ett med 91,5 % respektive 87,4 % på 31 nya paket jämfört med en linjär prognos utan historik. | [Stående vågor](../experiments/memory/blind.py) ger identiska passiva historier men olika respons i ordning Ft⁴. De ligger utanför pakettestet. Därför kan prognosvinsten och motexemplet båda vara korrekta. |
| [22](weak-probe.md) | 22,4 mikroradianer räckte i modellen för 99 % beräknad träffsäkerhet på 32-ringen. | Två kända lika sannolika alternativ ±0,3, brus med σ = 10⁻⁶ och kända svar. Ingen generell fysisk detektionsgräns. |
| [23](tomography.md) | 32 kontinuerliga deformationer gav samlat RMSE 0,01259 på 96 kartor med 64 starter och 128 avläsningar. Det separata glesa problemet har optimum sju i värsta fall. | [Kodningen](../experiments/tomography/codes.py) för det glesa fallet använder exakt två tecknade fel. Alla försök startas om. Ingen bevisad global entydighet för kontinuerliga kartor eller ett enda förlopp. |

## Tre fristående kontroller

Kör `node experiments/audit/check.cjs` från projektroten. [Kontrollkoden](../experiments/audit/check.cjs) läser inga resultatfiler. De tre historiska kontrollerna använder exakta små heltal. En separat flyttalskontroll gäller härledningen inför 24A. Den kördes i V8 vid denna granskning.

1. **08.** Summera alla ordnade signerade kvartetter med summa noll för de angivna cosinusstarterna. Efter multiplikation med 130 blir derivatorna av M₃ för Euler med fyra par, alternativet med tre och alternativet med fyra respektive 0, 0 och 4 320. Sista värdet ger 432/13.
2. **11.** Koppla fyra märkta löv till ett nav. De sex möjliga förbindelserna mellan löven kan väljas på 64 sätt. På delrummet (a,b,b,b,b) verkar alla laplacianer som (4(a−b), b−a, b−a, b−a, b−a). Koden prövar båda basvektorerna för varje kantlista. En puls i navet stannar i detta delrum och ger till och med identiska komplexa amplituder. Det är 64 märkta grafer, flera inbördes isomorfa.
3. **23.** För varje par av 16 lägen och alla fyra teckenkombinationer byggdes beslutsträdet om. 64 kartor kräver fem svar, 266 kräver sex och 150 kräver sju. Vid två nollsvar delar de första två teckenmönstren lägena i grupper av storlek k och 16−k efter om tecknen överensstämmer. Kvar finns k(k−1)+(16−k)(15−k) ≥ 112 kartor. Fyra ytterligare svar ger högst 81 följder. Detta bevisar optimalitet i värsta fall för den ideala frågeklassen, även med adaptivitet. Det bevisar varken optimal medelkostnad eller optimalitet för analoga svar.

## Konsekvens för nästa beslut

Behåll 08 som separat matematisk fråga. Behandla 11 och 21–23 som resultat om åtkomst till information. Använd 12–16 för att testa vilka tillstånd som behövs. Ett försök som gör avläsningen bättre ger inte i sig starkare stöd för att geometrin kan uppstå. [Nästa föreslagna test](reduction-protocol.md) minskar antalet tillstånd och behåller den gamla modellen som kontroll.
