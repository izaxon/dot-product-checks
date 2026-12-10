# Hur få strukturer räcker för ett flöde?

Reproducerbar, avgränsad CPU-studie: 10 december 2026.

## Frågan och det som faktiskt mäts

Vi testar hur många Fouriermoder som behövs för att självständigt utveckla ett bestämt flöde med högst 1 % eller 0,1 % fel. Vi jämför även ögonblicksbilder som projiceras från den fulla lösningen: de är lättare att komprimera än en modell som måste förutsäga framtiden utan att se referensen.

Minst betyder **minst bland de testade representationerna**, under dessa initialvillkor, mättider, felmått och tidshorisont. Ingen universell minsta representation eller beräkningsvinst har visats.

## Modell och numerik

Periodisk inkompressibel Navier–Stokes i två dimensioner, täthet 1, utan drivning. Området är [0,2π)². Med u=(∂yψ,−∂xψ)+U och ω=−Δψ utvecklas ∂tω=−u·∇ω+νΔω. Medelhastigheten U=(0,35,−0,2) är konstant och lagras separat.

Referens: 64² FFT-nät, ν=0.03, dt=0.005, t=0…3.0, observation var 0.1. Vi använder strikt 3|kx|<N och 3|ky|<N för avaliasering. Den högsta referensmoden är därför |kx|,|ky|≤21. Varje RK4-steg och mellansteg projiceras på samma Galerkin-rum. Ingen normalisering återställer bortkastad energi.

De kompakta modellernas baser är antingen det initiala modstödet, dess energimässigt starkaste modpar eller alla moder i en given kvadrat |kx|,|ky|≤K. Den starkaste startmoden väljs bara från initialenergin, aldrig från framtida referensdata. ±k behålls tillsammans. Modellerna utvecklas självständigt från sina projicerade initialvillkor; full referens används bara vid utvärderingen.

## Felmått och energibalans

Hastighetsfelet är relativt L2-fel för den rumsligt varierande hastigheten. Den gemensamma medelströmmen får inte dölja felet. Energifel avser fluktuationernas kinetiska energi E=½Σ|ωk|²/|k|². Dissipationshastigheten är D=νΣ|ωk|². Global energi inkluderar också |U|²/2, som bevaras.

Vi mäter varje fels största värde över de 31 förutbestämda observationstiderna. Nollnormaliserade relativa mått används inte: huvudfallen har strikt positiv referensenergi och dissipation; ν=0-kontrollen använder bevarandefel och exakt noll värme i stället. Den integrerade värmen H beräknas som en egen RK4-ekvation H′=D. Den sätts aldrig till E(0)−E(t). Identiteten E(0)−E(t)−H≈0 blir därför ett oberoende numeriskt kontrollmått. H är en energibokföring per massa, inte en temperatur-PDE.

## Resultat vid högst 1 % fel

Tabellen visar minsta testade representation som klarar **hastighet, energi, dissipationshastighet och slutlig integrerad värme samtidigt**.

| Fall | Representation | Oberoende reella ω-värden | Tillstånd + bas | Max hastighetsfel | Max energifel | Max dissipationsfel |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Slutet planvågsskjuvflöde | initial_support | 2 | 44 byte | 0 % | 0 % | 0 % |
| Två samverkande moder | square_cutoff_7 | 224 | 1820 byte | 0.636913 % | 0.00179504 % | 0.0411529 % |
| Liten rörelse med stora gradienter | initial_support | 4 | 64 byte | 0 % | 0 % | 0 % |

Tillståndet inkluderar dessutom två medelhastigheter och en värmeintegral. Varje konjugatpar har en komplex koefficient, alltså två reella frihetsgrader. Fast kvadratbas behöver en Int32-gräns; en fri modlista behöver två Int16-koordinater per par. Fourierkoefficienterna sparar fortfarande fas, även om man beskriver dem med två reella tal.

### När få moder räcker

Det första fallet har identiskt noll självadvektion. Dess enda konjugatpar dämpas och förskjuts enligt exp[−ν|k|²t−i(k·U)t]. Stödet är invariant under utvecklingen. Den lilla representationen bär därför rätt framtida hastighet, energi och viskös energiomvandling.

### När initialt få moder inte räcker

De två sneda startmoderna utvecklar nya vågtal. Som mest ligger 8.79982 % av fluktuationsenergin utanför startstödet. Modellen som bara följer startmoderna når 47.3797 % hastighetsfel. Det gäller trots att även den reducerade modellen bevarar sin egen korrekta energi–värmebalans: en intern balans är inte bevis på att rätt flöde har simulerats.

Den icke-linjära advektionen flyttar energi mellan moder utan att själv minska totalsumman. Viskositeten omvandlar kinetisk energi till intern energi. Vi kontrollerar dessa två effekter separat genom nollsumma för den icke-linjära energitransfern och en positiv dissipationshastighet i värmeintegralen.

### En kompakt bild kan vara lättare än en kompakt framtidsmodell

Med K=6 blir det största hastighetsfelet 0.937813 % om vi varje gång komprimerar den redan kända referensbilden. När samma bas själv måste utveckla flödet blir felet 1.41788 %. Därmed klarar bildkompressionen 1 %-gränsen men den självständiga modellen misslyckas. Med den striktare gränsen 0,1 % på alla fyra dynamiska mått krävs minsta testade square_cutoff_10, med 440 reella ω-värden och 3548 byte inklusive bas och medel/värme.

### Rätt hastighet och energi kan ändå ge fel dissipationshastighet

Det tredje fallet har en fin skjuvmod med bara 0,8 % av den grova modens hastighetsamplitud och 20 gånger högre vågtal. Att kasta den ger högst 0.799974 % hastighetsfel och 0.00639959 % energifel, men 2.4961 % fel i momentan dissipationshastighet. Gradienter väger in vågtalet: D innehåller |k|² gånger hastighetsenergin. En energitröskel ensam räcker därför inte för rätt viskös energiöverföring.

## Alla testade budgetar

### Slutet planvågsskjuvflöde

omega=1.6*cos(x+y). Självadvektionen är exakt noll.

| Bas | Reella ω-värden | Byte inkl bas | Max hastighetsfel | Max E-fel | Max D-fel | Slutligt H-fel | Klarar alla 1 % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| initial_support | 2 | 44 | 0 % | 0 % | 0 % | 0 % | ja |
| square_cutoff_1 | 8 | 92 | 0 % | 0 % | 0 % | 0 % | ja |
| square_cutoff_2 | 24 | 220 | 0 % | 0 % | 0 % | 0 % | ja |
| square_cutoff_4 | 80 | 668 | 0 % | 0 % | 0 % | 0 % | ja |
| square_cutoff_8 | 288 | 2332 | 0 % | 0 % | 0 % | 0 % | ja |
| square_cutoff_21 | 1848 | 14812 | 0 % | 0 % | 0 % | 0 % | ja |

### Två samverkande moder

omega=1.6*cos(x)+1.4*cos(x+2*y). Olika |k| och icke-parallella k ger nya moder.

| Bas | Reella ω-värden | Byte inkl bas | Max hastighetsfel | Max E-fel | Max D-fel | Slutligt H-fel | Klarar alla 1 % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| initial_support | 4 | 64 | 47.3797 % | 1.48155 % | 15.5236 % | 5.57504 % | nej |
| dominant_initial_support | 2 | 44 | 36.4405 % | 13.2791 % | 43.3628 % | 31.9584 % | nej |
| square_cutoff_1 | 8 | 92 | 36.4405 % | 13.2791 % | 43.3628 % | 31.9584 % | nej |
| square_cutoff_2 | 24 | 220 | 20.4187 % | 1.05647 % | 12.891 % | 3.97546 % | nej |
| square_cutoff_3 | 48 | 412 | 14.2122 % | 0.42394 % | 6.18618 % | 1.59528 % | nej |
| square_cutoff_4 | 80 | 668 | 6.66285 % | 0.13668 % | 2.21255 % | 0.514323 % | nej |
| square_cutoff_5 | 120 | 988 | 3.18138 % | 0.0377231 % | 0.724774 % | 0.141951 % | nej |
| square_cutoff_6 | 168 | 1372 | 1.41788 % | 0.00875232 % | 0.178061 % | 0.0329348 % | nej |
| square_cutoff_7 | 224 | 1820 | 0.636913 % | 0.00179504 % | 0.0411529 % | 0.00675471 % | ja |
| square_cutoff_8 | 288 | 2332 | 0.270329 % | 0.000334001 % | 0.00668107 % | 0.00125684 % | ja |
| square_cutoff_9 | 360 | 2908 | 0.105636 % | 6.74557e-05 % | 0.00117268 % | 0.000253835 % | ja |
| square_cutoff_10 | 440 | 3548 | 0.0411664 % | 1.4364e-05 % | 0.000279257 % | 5.40515e-05 % | ja |
| square_cutoff_11 | 528 | 4252 | 0.018441 % | 2.97864e-06 % | 6.00455e-05 % | 1.12086e-05 % | ja |
| square_cutoff_12 | 624 | 5020 | 0.00777319 % | 5.65937e-07 % | 1.15765e-05 % | 2.12961e-06 % | ja |
| square_cutoff_16 | 1088 | 8732 | 0.000168022 % | 3.43013e-10 % | 6.99521e-09 % | 1.29068e-09 % | ja |
| square_cutoff_20 | 1680 | 13468 | 4.49929e-06 % | 4.18913e-13 % | 5.54686e-12 % | 8.41919e-13 % | ja |
| square_cutoff_21 | 1848 | 14812 | 0 % | 0 % | 0 % | 0 % | ja |

### Liten rörelse med stora gradienter

Två parallella skjuvmoder med hastighetsamplituder 1 och 0.008, vågtal 1 och 20. Självadvektionen är noll.

| Bas | Reella ω-värden | Byte inkl bas | Max hastighetsfel | Max E-fel | Max D-fel | Slutligt H-fel | Klarar alla 1 % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| initial_support | 4 | 64 | 0 % | 0 % | 0 % | 0 % | ja |
| dominant_initial_support | 2 | 44 | 0.799974 % | 0.00639959 % | 2.4961 % | 0.0388364 % | nej |
| square_cutoff_1 | 8 | 92 | 0.799974 % | 0.00639959 % | 2.4961 % | 0.0388364 % | nej |
| square_cutoff_2 | 24 | 220 | 0.799974 % | 0.00639959 % | 2.4961 % | 0.0388364 % | nej |
| square_cutoff_4 | 80 | 668 | 0.799974 % | 0.00639959 % | 2.4961 % | 0.0388364 % | nej |
| square_cutoff_8 | 288 | 2332 | 0.799974 % | 0.00639959 % | 2.4961 % | 0.0388364 % | nej |
| square_cutoff_16 | 1088 | 8732 | 0.799974 % | 0.00639959 % | 2.4961 % | 0.0388364 % | nej |
| square_cutoff_20 | 1680 | 13468 | 0 % | 0 % | 0 % | 0 % | ja |
| square_cutoff_21 | 1848 | 14812 | 0 % | 0 % | 0 % | 0 % | ja |

## Vad lagringssiffrorna betyder

En 64²-hastighetsbild med två Float64-komponenter använder 65 536 byte. Ett reellt virvelfält med separat medelhastighet använder 32 784 byte; för ett periodiskt, inkompressibelt 2D-flöde bestämmer virvelfält och medelhastighet hela hastigheten. Virvelfältets nollmedel ger N²−1 oberoende reella värden även om en faktisk tät array lagrar N². Med två medelhastigheter och en värmeintegral blir den teoretiska referensbudgeten N²+2 reella värden. Den jämförelsen är också relevant och redovisas i JSON. Nätet och de Galerkin-trunkerade modellernas funktionsklasser är inte identiska.

Vi allokerar faktiskt de kompakta koefficientarrayerna, koordinaterna och medel/värmevärdena och testar exakt avkodning till det behållna tillståndet. Själva tidsintegrationen använder fortfarande täta komplexa FFT-arrayer: 65 536 byte för ω plus 16 byte medelhastighet och en värmeskalär med 8 bytes numerisk payload, utöver arbetsarrayer och objekt. Vi hävdar därför ingen uppmätt minnes- eller tidsvinst för körningen. Lagringsbudgeten avser det kodade dynamiska tillståndet och dess bas, inte hela programmet.

## Verifiering

| Fall | Halvt dt: max hastighetsfel | 96²: max hastighetsfel | Max relativ energibudgetrest |
| --- | ---: | ---: | ---: |
| Slutet planvågsskjuvflöde | 2.71591e-13 % | 0 % | 2.47e-15 |
| Två samverkande moder | 2.72267e-08 % | 1.75576e-06 % | 3.38e-11 |
| Liten rörelse med stora gradienter | 4.02395e-08 % | 0 % | 2.22e-11 |

En separat ν=0-körning bevarar energi till relativt 3.06e-13, enstrofi till 8.04e-14 och ger exakt noll integrerad viskös värme. Alla huvudkörningar kontrollerar också divergens, konjugatsymmetri, nollmedelvirvel, total icke-linjär energitransfer samt energi- och enstrofibalans direkt från högerledet. De slutna skjuvfallen jämförs med sina analytiska exponentiella lösningar.

## Reproduktion och gränser

```sh
python experiments/flow-structure-budget.py
```

Fullständiga värden, referenshistorik, alla felmått, kvalitetsgränser och lagringsposter finns i [flow-structure-budget.json](flow-structure-budget.json). Skriptet avbryter om kontrollerna misslyckas.

Detta är tre valda släta 2D-fall på en periodisk domän under tre tidsenheter. Ingen turbulens, väggmodell, temperaturutveckling, 3D-virvelsträckning, adaptiv modselektion eller universell optimalitet testas. Vi har testat två fasta basfamiljer, inte hittat det bästa möjliga sättet att beskriva varje flöde. Felgränserna gäller de angivna observationstiderna; de är inte ett matematiskt bevis för varje mellanliggande tidpunkt. Nästa mätbara fråga är om en adaptiv metod kan lägga till de moder som behövs för flöde **och gradienter**, med kostnaden för urval och rekonstruktion inkluderad.
