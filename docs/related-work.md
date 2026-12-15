# Forskningsläget kring vågor, flöden och föränderliga nät

48 länkade arbeten · 15 december 2026 · [Grundhypotes](foundation.md) · [Granskning av egna resultat](evidence-audit.md) · [Föreslagen reduktion](reduction-protocol.md)

## Slutsats för projektet

Det finns redan rigorösa resultat som kopplar vågor till virvlande Eulerflöde, metoder som bevarar flera flödesstorheter, modeller där en excitation formar sin omgivning och satser om när ett nät kan identifieras. Vårt breda tema har alltså många föregångare. Den intressanta prövningen blir att hålla reda på **vilka antaganden var och en av dessa förbindelser kräver** och försöka klara flera samtidigt med samma dynamik.

Jag skulle i första hand låta en utomstående matematiker försöka fälla satsen i [08](law.md). Den har en ovanligt tydlig omvänd frågeställning. Som nästa fysikaliska modelltest prioriterar jag att skilja statisk självkoppling från dynamiskt minne. Som avgränsat informationsproblem är [23](tomography.md) enklast att kontrollera till slut. Dessa tre prioriteringar har olika syften.

## Urval och begränsningar

Detta är en riktad, kritisk litteraturöversikt. Jag utgick från referenser i projektet och gjorde kompletterande webbsökningar i engelskspråkiga forskningskällor, bland annat arXiv, förlagens artikelsidor, PubMed, PMLR och författararkiv. Jag valde arbeten som delar ekvation, observationsmodell, bevisfråga eller ett viktigt motexempel med försöken. Jag använde originalartiklar där de gick att identifiera och översikter för närliggande modellfamiljer. Länkarna går till den version eller artikelpost som läsaren kan kontrollera.

Jag läste sammanfattningar och relevanta textutdrag. För särskilt närliggande resultat kontrollerade jag också avsnitt i fulltext, exempelvis lemma 2 hos Pemberton-Ross m.fl., avsnitt 5 hos Elgindi m.fl., inbäddningsvillkoret hos Takens och den diskreta p-laplacianen hos James. En arXiv-länk anger tillgänglig version, inte granskningsstatus. Jag har inte kontrollerat varje bevis, alla senare rättelser eller genomfört en fullständig citeringsanalys. Inga anspråk på vetenskaplig prioritet följer av denna sökning.

| Sökspår och exempel på engelska sökord | Fråga som styrde urvalet |
|---|---|
| bipartite quantum walk, real amplitudes, sparse dynamics, rank adaptive | När bevaras en mindre representation av tidsutvecklingen? |
| Madelung, Gross–Pitaevskii, incompressible Euler, vortex mean field | Vad skiljer variabelbyte från en kontrollerad gräns? |
| Fourier triads, vorticity moments, cubic Casimir, uniqueness, inverse characterization | Har någon redan härlett just lagen från våra bevarandekrav? |
| graphity, spectral dimension, rough isometry, dynamical graph | Vilken geometri är inbyggd i grafen? |
| Holstein, Peierls, Davydov, discrete breather, discrete p-Schrödinger | Hur nära ligger vår återkoppling kända nätmodeller? |
| graph Laplacian inverse, Hamiltonian identification, single initial state, quantum walks | Vad är känt när observationerna bara innehåller intensitet? |
| delay embedding, symmetry, observability, signed counterfeit coins, quantitative group testing | När räcker passiv historik och hur ska aktiva mätningar räknas? |

## 1. Representation och gemensam operator

**En reell amplitud per nod.** [Pemberton-Ross, Kay och Schirmer, lemma 2](https://arxiv.org/pdf/1003.4290) finner i ett styrproblem på tvådelade grafer en uppdelning i reella och imaginära amplituder, upp till global fas. För vår enkla variant kan man se orsaken direkt. En reell operator med bara block mellan delarna skickar (x,iy) under multiplikation med −iH till samma typ av par. En gemensam diagonal kan tas bort som global fas. En varierande diagonal kan däremot rotera varje nod olika. Det särskilda fasrummet i [förstudien](representation-study.md) är därmed begripligt utan ny talalgebra. Dubbelringen kan ha en tvådelning medan trianglarna i 10 omöjliggör just den konstruktionen.

**Våg och slumpvandring.** [Baez och Biamonte](https://arxiv.org/abs/1209.3632) behandlar operatorer som knyter samman stokastisk och kvantmekanisk utveckling. I 10 har samma reella symmetriska L två roller. −L har noll radsumma och icke-negativa element utanför diagonalen. −iL är skevhermitesk. Ett gemensamt spektrum förklarar likheten. Vilken av de två generatorerna man ska använda är ett separat val. Att härleda effektiv diffusion ur ett slutet vågsystem kräver en angiven medelvärdesbildning och en tids- eller skalgräns.

**Reducera tillståndet.** [Schaeffer m.fl.](https://arxiv.org/abs/1212.4132) låter en gles approximation ändras genom tröskling under tidsintegrationen. [Hesthaven, Pagliantini och Ripamonti](https://arxiv.org/abs/2007.13153) anpassar rang i en strukturbevarande reduktion för Hamiltonsystem. Jämförelsen belyser två olika risker i våra 19 och 47 Fourierpar. Ett låst stöd missar nya moder och en alltför aggressiv förkortning kan förvränga bevarandelagar. En rättvis jämförelse bör räkna bas, index, omval, minne och integrationsfel, inklusive ström och dissipationshastighet. Antalet amplituder ensamt räcker inte för en prestandasats.

## 2. När blir en våg ett flöde?

Tre matematiskt olika vägar behöver hållas isär.

1. **Variabelbyte.** [Khesin, Misiołek och Modin](https://pmc.ncbi.nlm.nih.gov/articles/PMC6004435/) beskriver Madelungtransformationens geometriska struktur för lämpliga rum av tätheter och vågfunktioner. Lokalt där tätheten är positiv kan en skalär våg skrivas √ρ exp(iθ). I vanliga enheter är hastigheten proportionell mot ∇θ. Där θ är slät och entydig har denna hastighet noll rotation. Vid nollställen kan fasen linda sig och cirkulation kräver särskild behandling. [Reddiger och Poirier](https://arxiv.org/abs/2207.11367) behandlar just matematiska frågor om virvlar, kvantisering och ekvivalens. På en graf behöver vi ange vilka cykler som mäts, hur fasen lindas och hur nollställen hanteras. En viktad ström kan cirkulera även när en lokalt definierad fasgradient har särskilda restriktioner.
2. **Gräns med många virvlar.** [Serfaty, Mean Field Limits of the Gross-Pitaevskii and Parabolic Ginzburg-Landau Equations](https://arxiv.org/abs/1507.03821) ger en verklig förbindelse till inkompressibel Euler. I Gross–Pitaevskii-fallet krymper virvelkärnorna, antalet virvlar växer snabbare än den relevanta logaritmiska skalan och startdata är väl förberedda. Ett rum och en partiell differentialekvation finns redan. Det är en mycket relevant förebild för vilken typ av felkontroll vi behöver. Den ger ingen sats om vår ändliga graf med föränderliga vikter.
3. **Utökad vågmodell.** [Meng och Yang](https://arxiv.org/abs/2403.00596) formulerar visköst flöde genom en icke-linjär Schrödinger–Paulimodell med två komponenter och särskilda termer. Det är viktigt när vi frågar om en enda skalär amplitud räcker. Extra komponenter kan bära information om virvlar och dissipativa termer måste bokföras. En fri skalär våg ger inte automatiskt denna mekanism.

**Följd för 05–06b.** Vår approximation arbetar delvis i motsatt riktning, från en särskild bakgrund i Euler till en störning som liknar en våg. Den passiva markören är en viktig kontroll. En framtida starkare jämförelse bör förutsäga transporterad virvelstyrka, utveckling av cirkulation och överföring mellan skalor på nya starter. Att en faslag sammanfaller vid kort tid är ett för svagt krav.

## 3. Fouriertripplar, geometri och frågan om unikhet

**Vilka moder kan samverka?** [Worthington, Dullin och Marangell](https://arxiv.org/abs/1505.01667) analyserar störningar av enkla stationära Eulerfält på torus och deras Fourierstruktur. [Hairer och Mattingly](https://arxiv.org/abs/math/0406087) använder generering av moder i en fråga om stokastisk 2D-Navier–Stokes. [Elgindi, Hu och Šverák, avsnitt 5](https://arxiv.org/pdf/1511.02530) visar att en Eulerlösning på tvåtorusen som hela tiden har stöd i en fast ändlig mängd frekvenser är stationär, med stöd på en linje genom origo eller en cirkel med centrum i origo. Denna sista begränsning är väsentlig. En roterande isolerad trippel i 04 tillhör en delmodell. För att tolka den som exakt lösning av hela Euler måste också alla utgående kopplingar hanteras.

**När uppstår signalen?** [Pauls, Matsumoto, Frisch och Bec](https://arxiv.org/abs/nlin/0510059) använder rekursion för Fourierkoefficienter i korttidsregimen. [Benavides och Bustamante](https://arxiv.org/abs/2605.03049) undersöker hur triadfaser hänger ihop med kaskadriktning i tvådimensionell turbulens. Det gör fas och rekursiva starttermer till naturliga jämförelseverktyg. För 06b är det intressanta smalare, nämligen vilka heltalsrelationer, koefficientnollor och viskositetsbidrag som bestämmer den första avvikelsen från just vår normaliserade faslag.

**Vilken geometri följer av en lista?** [Harper, Bustamante och Nazarenko](https://arxiv.org/abs/1212.3156) kodar kluster av vågtripplar i en matris för att hitta kvadratiska invarianter. [Qi](https://doi.org/10.1016/j.disc.2026.115058) studerar rekonstruktion av grafer från delmängder om tre hörn som inducerar sammanhängande delgrafer. I 07 är det i stället tre märkta oorienterade frekvenser som uppfyller en signerad addition, icke-parallellitet och tre olika längder. Även frånvaron av en trippel används. Före en prioritetsbedömning bör en andra lösare rekonstruera de sju positiva observationerna och de 49 negativa, och testa vad som händer om ett enda svar saknas. Åtta namn ger totalt 56 möjliga tripplar.

**Vilken lag följer av bevarandet?** [Gurarie, 1995](https://doi.org/10.1016/0167-2789(95)00189-B) analyserar vilka linjära och kvadratiska invarianter en given hydrodynamik kan ha. [Tran](https://arxiv.org/abs/nlin/0403002) behandlar en familj av aktiva skalärer där olika operatorer förbinder det transporterade fältet med strömfunktionen. Att transport bevarar många moment väljer därför inte ensamt energins spektrala vikt. I 08 håller vi energin fast och frågar vilka homogena kvadratiska, translations- och halvvarvssymmetriska lagar som kan bevara E, Z och M₃ för alla ändliga startpolynom. I 09 söker vi ytterligare skäl att välja just vikten. Dessa steg får inte användas som oberoende bevis för varandras antaganden.

**Vad händer på en ändlig dator?** [Arakawa, 1966](https://doi.org/10.1016/0021-9991(66)90015-5) och [Salmon och Talley, 1989](https://doi.org/10.1016/0021-9991(89)90118-6) ger närliggande strukturer för diskreta Jacobianer. [Pavlov m.fl.](https://arxiv.org/abs/0912.3989) går via diskret geometri för inkompressibla vätskor. [Modin och Viviani](https://doi.org/10.1017/jfm.2019.944) bevarar diskreta Casimirfunktioner i en sfärmodell. [Flandoli, Pappalettera och Viviani](https://arxiv.org/abs/2203.08997) analyserar en gräns för Zeitlins approximation på sfären. Här finns både förebilder och en varning. En modifierad diskret invariant behöver inte vara exakt samma funktion som det vanliga rumsliga tredje momentet efter en Fourieravklippning.

**Bedömning av 08.** I de granskade källorna har jag inte identifierat ett resultat med exakt samma omvända hypoteser och fyrparsgräns. Det är ett sökresultat med betydande osäkerhet. Närmaste nästa kontroll är att låta en oberoende läsare försöka konstruera en annan kärna F som klarar alla kvartetter, därefter söka bredare bland funktionalekvationer på abelska grupper och klassificering av aktiva skalärer. Den delen är mer angelägen än fler simuleringar av redan utvalda starter.

## 4. Geometri som data, dynamik eller observation

[Konopka, Markopoulou och Severini](https://arxiv.org/abs/0801.0861) gör grafens förbindelser dynamiska i Quantum Graphity. [Hamma m.fl.](https://dspace.mit.edu/entities/publication/c9a70b2a-9f72-4527-943d-cd77ea31d689) kopplar materia och en föränderlig graf i en Bose–Hubbardmodell. [Caravelli m.fl.](https://arxiv.org/abs/1108.2013) studerar hur områden med olika konnektivitet kan påverka fortplantningen. Dessa är relevanta föregångare till idén om ömsesidig påverkan. Vårt klassiska kantpar q,p på ett redan givet nät har andra frihetsgrader och andra symmetrier.

[Bianconi och Rahmede](https://arxiv.org/abs/1511.04539) låter simplicialkomplex växa enligt en regel där simplexens dimension ingår. [Torres och Bianconi](https://arxiv.org/abs/2001.05934) analyserar spektral dimension för högre ordningars operatorer. Det visar varför antalet koordinater som matas in, dimensionen hos varje byggsten och dimensionen en spridningsprocess uppfattar behöver rapporteras separat. Att 10 saknar koordinater i rörelseekvationen säger inget om hur mycket struktur som finns i förfiningsregeln.

[Kanai](https://doi.org/10.2969/jmsj/03730391) ger bakgrund till bevarad storskalig tillväxt under grova isometrier. [Batson, Spielman, Srivastava och Teng](https://cs-www.cs.yale.edu/homes/spielman/PAPERS/CACMsparse.pdf) diskuterar jämförelse av grafers kvadratiska former och spektra. För vår viktklass räcker det korta direkta [jämförelseargumentet](foundation.md). Ett praktiskt resultat är att en ändrad lokal vinkeldefekt och en oförändrad asymptotisk tillväxtdimension är helt förenliga. Att ändra storleken på ett litet nät och passa en ny lutning på samma fyra punkter vore en svag kontroll.

## 5. Paket, polaroner och ett medium som svarar

**Återkopplingen har nära föregångare.** [Holstein, 1959](https://www.sciencedirect.com/science/article/pii/0003491659900028) är en klassisk utgångspunkt för en bärare kopplad till vibrationer i ett molekylgitter. [Scott](https://doi.org/10.1016/0167-2789(91)90243-3) granskar Davydovmekanismen för lokaliserad energitransport. [Krotz, Provazza och Tempelaar](https://arxiv.org/abs/2103.06285) behandlar blandad kvantklassisk dynamik i realrum och reciprokt rum. [Sous m.fl.](https://arxiv.org/abs/1805.06109) visar i en Peierlsmodell hur fononer kan bidra till bundna bärare. Koppling genom ett gemensamt medium har alltså tydliga förebilder även utan en direkt föreskriven tvåkroppskraft.

Den mest informativa jämförelsen är på ekvationsnivå. Hos oss driver |zᵢ−zⱼ|² en kant. Utvecklat blir det |zᵢ|² + |zⱼ|² − 2 Re(zᵢ* zⱼ). Vikten ändrar därför både diagonalen och hoppet mellan noderna i ett bestämt förhållande. En konstant våg ger noll drivning, motfas ger stor drivning. Ett test med identisk intensitet och varierad relativ fas kan skilja detta från ren lokal täthetskoppling. Att säga att båda påminner om polaroner innebär ingen identifiering med en elektron eller ett kvantiserat gitter.

**Lokalisering har olika styrka.** [Flach och Willis](https://arxiv.org/abs/patt-sol/9704004) beskriver diskreta breathers, rumsligt lokaliserade tidsperiodiska lösningar. Ett M₇-fönster över 80 tidsenheter ger ingen sådan periodicitetssats. Att ett paket överlever en kollision, bevarar identifierbar form eller har en effektiv massrelation är tre ytterligare frågor. I 14 är impulssvaret villkorat på överlevnad före impulsen. I 15 är två etiketter en metod att skilja fälten. I 16 införs en ny kanal. De tre försöken kan därför inte läggas ihop till ett enda bevis för partiklar.

**Närmaste jämförelse för 24A.** [James, diskreta p-Schrödingerekvationen](https://arxiv.org/abs/1008.1153) härleder formellt en modulationsekvation för en kedja med Hertzinteraktion. Kantflödet har typen |u|^(p−2)u. Vår föreslagna statiska reduktion ger w(|u|²)u med w(0) = 1 och nedre gräns 1/2. James rena potens med p > 2 saknar motsvarande linjär del vid noll. Det är en konkret skillnad i småsignalspridning inom en känd familj av icke-linjära grannkopplingar. En särskilt viktig kontroll är att små störningar parallellt med och vinkelrätt mot u i vår modell ser olika derivator. Därför bör ett avstånd definierat genom fryst w testas mot faktiska sonder.

## 6. Rekonstruktion ur fortplantning

| Tidigare arbete | Typ av information | Jämförelse med 11 och 23 |
|---|---|---|
| [Szigeti m.fl.](https://arxiv.org/abs/1905.03914) | Korttidsutveckling för kontinuerliga kvantvandringar på grafer. | Lokala vägar lämnar avtryck i låga tidsordningar. Att återfinna alla kanter från en enda vald start kräver mer. |
| [Burgarth och Maruyama](https://arxiv.org/abs/0903.0612) och [Zhang och Sarovar](https://arxiv.org/abs/1401.5780) | Begränsad åtkomst till spinnsystem respektive parametriserade Hamiltonoperatorer från tidsserier. | Åtkomst, kända kopplingsformer och vad som faktiskt observeras varierar. Räkna antal kontrollerade respektive avlästa noder var för sig. |
| [Seveso, Benedetti och Paris](https://arxiv.org/abs/1809.09211) | Skattning av en tunnelamplitud för givna graffamiljer. | En okänd skala är en annan parameterklass än en okänd kantlista. |
| [Blåsten, Isozaki, Lassas och Lu](https://arxiv.org/abs/2101.10026) och [samma författare om värme och slumpvandringar](https://arxiv.org/abs/2107.00494) | Randens spektraldata, källa–svar eller passagetider under geometriska villkor. | Ger exempel på explicita identifierbarhetsvillkor. Dessa instrument skiljer sig från faslösa, nodvisa sannolikheter och från en enda summerad ström. |

I 11 är resultatet för 29-nätet starkare än en lyckad bildmatchning genom det särskilda algebraiska certifikatet. Samtidigt fäller navexemplet generell entydighet för en start. En meningsfull utvidgning vore en i förväg beräknad gräns för hur nära två möjliga signaler får komma vid ändlig precision. I 23 är topologin redan känd. Där är det dolda storheter vid start som söks, inte kantlistan.

## 7. Minne, symmetri och aktiva frågor

[Takens](https://www.crcv.ucf.edu/gauss/info/Takens.pdf) ger för generiska val under sina antaganden en inbäddning med fördröjda observationer. D och J är specifika symmetriska summor. Ett läge som alltid förblir osynligt under den ostörda dynamiken bryter därför inte mot Takens resultat. [Whalen m.fl.](https://pubmed.ncbi.nlm.nih.gov/30443436/) analyserar just symmetriers roll i observerbarhet och styrbarhet. [Chorin, Hald och Kupferman](https://doi.org/10.1073/pnas.97.7.2968) kopplar reducerad prediktion till Mori–Zwanzigformalismen. Det ger ett sätt att förstå varför historik hjälper när dolda variabler har utelämnats. En regressionsvinst på självbildade paket är dock ingen härledning av en exakt minneskärna.

**Vad kräver sju frågor?** [Florin, Ho och Jiang](https://arxiv.org/abs/2101.09898) kopplar en binär additionskanal med återkoppling till kvantitativ grupptestning. [Choi](https://proceedings.mlr.press/v30/Choi13.html) behandlar bland annat vägning med fjädervåg vid allmännare vikter. [Optimal detection of two counterfeit coins with two-arms balance](https://doi.org/10.1016/S0166-218X(03)00343-3) behandlar en balansvåg. [Jiang, Polyanskii och Vorobyev om två tyngre mynt](https://www.lebesgue.fr/sites/default/files/proceedings_WCC/WCC_2019_paper_65.pdf) använder delmängder och fjädervåg. Man måste jämföra varje instrument innan en gräns förs över.

I 23 har vi exakt två skilda positioner bland 16, två oberoende okända tecken, samma belopp, alla 16 pulskoefficienter i {−1,+1}, ett svar i {−1,0,+1}, anpassning efter varje svar och identiska omstarter. Vid kända positiva tecken kan ett ±-mönster skrivas som två gånger antalet valda träffar minus två, före normalisering. Vid okända tecken är även totalsumman okänd. Det förklarar varför standardresultat om två positiva fel inte omedelbart löser vårt problem. [Den separata kontrollen](evidence-audit.md) ger ett eget ändligt bevis. Jag har inte fastställt om exakt samma instans har publicerats under annan beteckning.

## Prioritering efter jämförelsen

| Kandidat | Vad vi kan försvara i dag | Nästa försök att motbevisa |
|---|---|---|
| 08 | Ett uttryckligt argument för omvänd karakterisering och ett kontrollräknat vittne. | Låt en oberoende granskare söka luckor i övergången från kvartetter till additivitet. |
| 07 | En precist angiven ändlig rekonstruktion med ett minimalitetsargument. | Bygg en separat enumerator och prova bortfall av en observation. |
| 11 och 21 | Två olika mekanismer för exakt osynlighet, plus ett positivt grafexempel. | Sök minsta extra förberedelse som bryter respektive osynlighet med brus. |
| 23 | Exakt minimaxvärde i en angiven liten frågeklass. | Jämför samma teckenalfabet och omstarter med tidigare beslutsproblem. Undersök andra N utan att generalisera från 16. |
| H1 | Delmekanismer med kända föregångare och identifierade hinder. | Kör [24A](reduction-protocol.md) utan justering efter utfall. Pröva därefter ett verkligt flödesmått och en geometri som går att mäta på mer än ett sätt. |

Den viktigaste negativa slutsatsen är att en samling var för sig rimliga modeller ännu lämnar det centrala existenspåståendet öppet. Den mest användbara positiva slutsatsen är att flera av våra delfrågor nu kan avgöras med exakta motexempel eller avgränsade jämförelser.
