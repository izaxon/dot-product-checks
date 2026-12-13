# Tre dynamiker ur samma nätverk

Vi ger datorn en lista med förbindelser. Ingen punkt har en position, en vinkel eller ett avstånd i rummet. Kan samma lista bära en våg, diffusion och ett virvlande flöde? Ja, för vissa nätverk. Det avgörande för flödet är vilka riktade utbyten som grannskapet tillåter.

## Vad vi har byggt

Ett enda oregelbundet nät med 29 noder och 81 odirigerade kanter driver alla tre försöken. Vi har valt tre utvecklingslagar. Nätet bestämmer deras koefficienter enligt dessa regler. Alla noder väger lika mycket och alla kanter har vikten ett. Placeringen i bilden beräknas efter simuleringen.

| Modell | Lag | Vad som händer |
|---|---|---|
| Fri Schrödingervåg | i dz/dt = Lz | Amplituder roterar och interfererar. Summan av sannolikheterna bevaras. |
| Diffusion | du/dt = −0,08 Lu | Skillnader mellan grannar jämnas ut. Total massa bevaras. |
| Kvadratiskt virvelflöde | dω/dt = B(L⁺ω, ω) | Noder utbyter virvelstyrka. Cirkulation, energi och enstrofi bevaras. |

L är graflaplacianen. För varje nod summerar den skillnaden mellan nodens värde och varje grannes värde. L⁺ betyder att vi löser Lψ = ω med medelvärdet noll. Det går för ω med summa noll på ett sammanhängande nät. B är en bilinjär regel som tar hänsyn till ordningen mellan noderna.

**Kopplingen till skalärprodukten** syns om vi sätter ett godtyckligt tecken på varje kant och låter D ta skillnaden mellan dess ändpunkter. Då gäller

```
L = DᵀD
xᵀLy = (Dx)·(Dy) = Σ över kanter {i,j} av (xᵢ−xⱼ)(yᵢ−yⱼ).
```

Kanttecknen försvinner ur L. Varje positivt egenvärde λ ger vågens vinkelfrekvens λ, diffusionens avklingningstakt 0,08 λ och flödets energivikt 1/λ. Det gäller exakt i dessa modeller även när nätet är oregelbundet. En enda egenmod hos flödet står still eftersom ψ och ω då är proportionella. Den olinjära rörelsen kräver samverkan mellan olika moder.

## Försöket med 29 noder

Vi började med en femcykel och två noder som båda kopplades till alla fem. Vid varje förfining ersattes en vald kant av två kanter via en ny nod som även kopplades till ändpunkternas två gemensamma grannar. Efter 22 steg kastade vi bort historiken, numrerade om noderna och matade in enbart kantlistan. Detta ger med avsikt ett nät med en sluten triangelyta. Testet av andra nät nedan kontrollerar hur långt resultatet sträcker sig.

Två noder fick startvärdena 1 och 0,65. Vi normaliserade vågens amplitud till enhetsnorm, diffusionen till massa ett och subtraherade medelvärdet för flödet. Beräkningen omfattade 12 tidsenheter. Den använde direkt diagonalisering av L för de två linjära modellerna och ett implicit mittpunktssteg för det kvadratiska flödet. Inget regelbundet rutnät, inga koordinater och ingen FFT ingick i dynamiken.

| Kontroll vid de 121 sparade tidpunkterna | Resultat |
|---|---:|
| Största fel i vågens totala sannolikhet | 1,34 × 10⁻¹⁵ eller mindre |
| Största fel i diffusionens massa | 3,55 × 10⁻¹⁵ eller mindre |
| Kvarvarande avvikelse från jämn fördelning, relativ L²-norm | 7,57 % |
| Största relativa ändring i flödets energi | 4,67 × 10⁻¹⁵ eller mindre |
| Största relativa ändring i enstrofin | 3,56 × 10⁻¹⁵ eller mindre |
| Största ändring av en enskild virvelstyrka | 0,424 |
| Största fel efter återgång till start med baklänges steg | 1,32 × 10⁻¹⁵ eller mindre |

Bevarandefelen är små även när fältet rör sig. De mäter inte hela lösningsfelet. Vid fördubbling från 240 till 480 och sedan 960 mittpunktssteg minskade största skillnaden mellan lösningarna från 4,38 × 10⁻⁶ till 1,10 × 10⁻⁶. Diffusionens minsta värde var −3,55 × 10⁻¹⁶ på grund av avrundning.

## Hur får ett odirigerat nät ett riktat flöde?

Tre noder som alla är grannar bildar en triangel. Välj en cirkulationsriktning i en triangel. Fortsätt till nästa triangel och låt dess varv gå åt motsatt håll längs deras gemensamma kant. På vårt nät stämmer det hela vägen runt. Varje kant hör till precis två av de 54 trianglarna. En global vändning byter tecken på hela flödeslagen.

För att göra valet oberoende av nodnamnen börjar alla noder med samma färgkod. Vi uppdaterar varje kod från dess nuvarande kod och den sorterade listan av grannarnas koder. På just detta nät får alla noder olika koder. Vi börjar med den lexikografiskt första triangeln i kodordning och följer stigande koder i den. Detta är en teckenkonvention. Den säger inget om höger och vänster i den fysiska världen. Vi testade 100 slumpmässiga omnumreringar per visat nät och fick exakt samma kopplingar efter återställning.

### En regel för utbyte mellan grannar

För en orienterad triangel (i,j,k) sätter vi Tᵢⱼₖ = 1. Cyklisk omordning behåller tecknet, byte av två index vänder det. Övriga termer är noll. Den gemensamma kantbalansen gör att summan över vilket som helst av de tre indexen är noll.

```
Bᵢ(ψ,ω) = Σⱼₖ Tᵢⱼₖ ψⱼ ωₖ
E = ½ ω·L⁺ω       Z = ½ ω·ω       C = Σᵢ ωᵢ
```

C är konstant genom kantbalansen. E och Z är konstanta eftersom ψ·B och ω·B har två likadana argument i en helt antisymmetrisk form. Om vi kräver dessa två ortogonaliteter för alla oberoende indata ψ och ω i en bilinjär regel, följer också full antisymmetri genom polarisering. Detta är ett starkare krav än bevarande enbart längs banan ψ = L⁺ω.

Sätt Kᵢₖ = Σⱼ Tᵢⱼₖ ψⱼ. K är antisymmetrisk med radsumma noll. Nettot in till i från k kan därför skrivas Kᵢₖ(ωₖ+ωᵢ). Det som kommer in till den ena noden går ut från den andra. På 29-nätet är varje sådant utbyte noll utanför de ursprungliga kanterna. Beräkningen av ψ är däremot global.

Detta är en diskret modell inspirerad av tvådimensionellt Eulerflöde. Vi har inte visat konvergens mot vätskeekvationerna eller att de tre modellerna är de enda möjliga på nätet.

## Vilka andra nät fungerar?

Vi undersökte alla 992 sammanhängande enkla odirigerade grafer med fyra till sju noder i NetworkX Graph Atlas. Varje nät räknas en gång upp till omnumrering. Vi tillåter en trippel om alla tre parvisa grafavstånd är högst r. Detta begränsar utbytet i B, inte räckvidden hos L⁺. En lag räknas som aktiv om det finns minst ett startfält som ger en nollskild derivata.

| Största avstånd inom en trippel | Aktiv lag med valfri orientering och vikter | Aktiv lag som respekterar alla nätets symmetrier |
|---|---:|---:|
| 1 steg | 354 | 61 |
| 2 steg | 983 | 773 |
| 3 steg | 988 | 900 |
| Utan avståndsgräns | 988 | 900 |

**Vad siffrorna betyder.** För varje graf sökte vi i hela klassen av konstanta helt antisymmetriska T med kantbalans. Den högra kolumnen kräver dessutom att varje omnumrering som lämnar kantlistan oförändrad även lämnar T oförändrad. Detta gäller när tillståndet behandlas som vanliga skalärer under omnumrering. Kravet betyder att en regel kan väljas utan att särskilja identiska noder. Det bevisar inte att regeln är unik eller att samma enkla algoritm väljer den för alla nät.

**Så räknades fallen.** En okänd per tillåten oordnad trippel räcker. Skriv kantbalansen som D₂T = 0. Sätt ψ = x och ω = Lx och samla alla koefficienter till varje monom i B(x,Lx) i en linjär avbildning Q av T. Antalet oberoende aktiva riktningar blir rang([D₂ ovanför Q]) minus rang(D₂). Koderna räknar över rationella tal med heltalselimination. Symmetrifallet grupperar tripplar under grafens automorfier med tecken från omordningen. Om en omordning för tillbaka trippeln med motsatt tecken måste vikten vara noll.

### Fyra noder är ett skarpt minimum inom modellen

Kantbalansen gör att T lever på rummet vinkelrätt mot konstantvektorn. Dess dimension är n−1. En helt antisymmetrisk form med tre argument kan vara nollskild först när n−1 ≥ 3.

På kedjan med fyra noder orienterar vi de fyra tripplarna som randen till en tetraeder. Börja från valfri ände och följ kedjan. Att läsa fyra noder baklänges är en jämn permutation, så båda ändarna ger exakt samma tecken. Denna lag är aktiv och respekterar alla symmetrier. Kedjans två ändar ligger tre steg från varandra. Med gränsen två steg finns bara två tripplar, och deras fria kanter tvingar båda vikterna till noll.

**Med ett fritt val av vikter räcker tre steg i allmänhet.** I varje sammanhängande icke-fullständig enkel graf med minst fyra noder finns en kortaste väg med delsträckan a−b−c där a och c inte är grannar. Lägg till en fjärde nod d som gränsar till någon av dem. Alla fyra ligger inom tre steg parvis. Använd tetraederns rand på dessa fyra. För x lika med enhetsvektorn vid a har Lx olika värden vid b och c. Följaktligen är komponenten vid d i B(x,Lx) lika med ±1. Detta bevis kräver ett val av fyra noder och en orientering. Det uppfyller inte automatiskt kravet i den högra kolumnen.

### Varför stannar vissa flöden?

- **Fullständig graf.** Alla positiva egenvärden är lika. L⁺ω är proportionell mot ω och varje sådan antisymmetrisk regel ger noll. Det förklarar fyra av de 92 undantagen i högerkolumnen.
- **Stjärna.** Varje trippel innehåller minst två löv. De kan byta plats utan att grafen förändras. Symmetri kräver att vikten är oförändrad medan antisymmetri vänder den. Därför blir den noll. Det här är ett exempel bland de andra 88 fallen där en aktiv lag finns om symmetrikravet släpps.

Räkningen visar att tre steg och fri räckvidd gav samma utfall på dessa små grafer. Det är inget generellt bevis för större grafer med symmetrikrav.

## Gränsen vi hittade i det tredje momentet

I experiment 08 spelade M₃ en avgörande roll för ideal kontinuerlig transport. I 29-nätet ändrades nodmedelvärdet M₃ = Σᵢ ωᵢ³/n från 0,035948 till 0,010121. Det går att förklara exakt varför vi inte kan kräva att det alltid bevaras i vår kvadratiska nodmodell.

**Påstående.** En homogen kvadratisk lag F på ett ändligt antal reella nodvärden som bevarar både Σ xᵢ² och Σ xᵢ³ för alla starttillstånd är identiskt noll.

**Bevis.** Tredje momentet kräver Σ xᵢ² Fᵢ(x) = 0. Koefficienterna för xᵢ⁴, xᵢ³xⱼ och xᵢ²xⱼxₖ med olika index där så anges gör att Fᵢ bara kan innehålla termer aᵢⱼ xⱼ² för j skilt från i. Andra momentet kräver Σ xᵢ Fᵢ(x) = 0. Varje term xᵢxⱼ² är nu ensam, så alla aᵢⱼ är noll.

Om lagen bara definieras på nollsummefält och bevarar summan, utvidga den genom att först dra bort medelvärdet. När man utvecklar kvadraten och kuben förskjuts derivatorna bara med kombinationer av de redan nollställda lägre momentens derivator. Beviset gäller därför också där. Detta gäller nodernas vanliga potenser. En modifierad diskret invariant eller fler variabler kan ändra förutsättningarna.

### Ett sätt att bevara alla fyra storheter

Vi provade en annan lag på exakt samma nät. Välj för varje nod fyra grannar i färgkodsordning och bilda en grupp med fem noder. Sortera gruppen efter färgkod. Det gav 29 olika grupper. För varje grupp byggs en matris med fem rader och fyra kolumner.

```
[ 1   ψ   ω   ω² ]
```

Varje nod får som bidrag determinanten av matrisen efter att dess egen rad tagits bort, med växlande tecken. Summan av dessa bidrag över alla grupper bildar högerledet. Kofaktorvektorn är ortogonal mot alla fyra kolumner genom determinantutveckling. De är gradienterna till cirkulation, energi, enstrofi och tredje momentet, upp till konstanta faktorer. Högerledets grad är 0+1+1+2 = 4.

För att behålla bevarandet även i tidssteget använder vi medelvärdet av gammalt och nytt fält i de två linjära kolumnerna. För kvadratkolumnen använder vi (a²+ab+b²)/3 för gammalt och nytt värde a,b. Det följer av faktoriseringen av b³−a³.

| Vid 12 tidsenheter, största ändring under hela körningen | Kvadratisk lag | Lag av fjärde graden |
|---|---:|---:|
| Enskild virvelstyrka | 0,424 | 0,0519 |
| Tredje momentet | 0,02583 | 4,17 × 10⁻¹⁷ eller mindre |

I den andra körningen ändrades ingen av de fyra bevarade storheterna med mer än 8 × 10⁻¹⁶ i absolutvärde. Vid fördubbling från 240 till 480 steg blev största skillnaden mellan fälten 4,12 × 10⁻⁷. Det här är en separat konstruerad dynamik. Dess styrka är inte kalibrerad mot den kvadratiska lagen. Att den bevarar fler tal säger inte att den bättre beskriver en fysisk vätska.

## Reproducera

Kör med Python 3.11, NumPy och NetworkX i den uppackade katalogen. Låt Python-kontrollerna vara aktiverade.

```
python experiments/network/census.py
python experiments/network/model.py
python experiments/network/moments.py
```

census.json innehåller rangresultat för varje graf. Varje rad i radii motsvarar ett, två, tre steg respektive fri räckvidd. De fyra talen är dimensionen hos tillåtna T och deras aktiva bild, följt av samma två tal med symmetrikrav. networks.json innehåller kantlistorna, kontrollvärden och tidsserier för de tre näten. quartic.json innehåller femgrupperna, kontrollvärden och fält för den alternativa lagen. Flyttalsfel vid maskinprecision kan variera mellan system.

## Bakgrund

Vågor och diffusion med samma graflaplacian beskrivs i [Baez och Biamonte, Quantum Techniques for Stochastic Mechanics, kapitel om Dirichletoperatorer](https://math.ucr.edu/home/baez/quantum-mathematics.pdf). Antisymmetriska diskreta flödesregler med energi- och enstrofibevarande har en lång historia, bland annat [Arakawa (1966)](https://people.bath.ac.uk/ensdasr/PAPERS/arakawa_1966.pdf) och [Salmon och Talley (1989)](https://pordlabs.ucsd.edu/rsalmon/salmon.1989.pdf). Graferna kommer från [NetworkX Graph Atlas](https://networkx.org/documentation/stable/reference/generated/networkx.generators.atlas.graph_atlas_g.html).

Grafjämförelsen, härledningarna och simuleringarna är arbetsresultat för [dot-product-checks](https://github.com/izaxon/dot-product-checks/). De har inte sakkunniggranskats. Ingen vetenskaplig prioritet hävdas.
