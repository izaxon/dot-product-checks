# Från en våg till en yta

En puls startar i nod 1. Vi ser hur sannolikheten ändras vid 29 numrerade mätpunkter. Ingen talar om vilka punkter som är grannar. Går det att återfinna hela nätet? I det här försöket fick vi rätt på alla 406 nodpar. När vi fyllde i de återfunna trianglarna framträdde en sluten yta med samma topologi som en sfär.

## Vad vågen avslöjade

Vi använde det oregelbundna nätet från experiment 10. Simuleringen känner till kantlistan. Avkodaren tar endast emot sannolikheterna, provtiderna och startnodens nummer. Den känner modellen i dz/dt = Lz, där L är den vanliga graflaplacianen för en enkel, odirigerad graf med kantvikt ett. Tidsenheten är känd. Avkodaren får inga koordinater, kanter, egenvärden, faser eller komplexa amplituder.

**En startnod innebär här en bestämd beredning av vågen.** Vi läser av fullständiga sannolikhetsfördelningar vid 2 624 tidpunkter. Ett enstaka partikelfynd ger inte en sådan fördelning. På ett kvantsystem skulle den normalt behöva uppskattas genom många upprepningar.

| Kontroll mot det undanhållna nätet | Resultat |
|---|---:|
| Rätt identifierade kanter | 81 av 81 |
| Rätt identifierade par utan kant | 325 av 325 |
| Rätt kortaste avstånd i antal steg | 406 av 406 |
| Återfunna trianglar | 54 av 54 |
| Största avvikelse i L före avrundning | 6,36 × 10⁻⁷ |

För 81 par var avståndet ett steg, för 212 par två steg, för 110 par tre steg och för tre par fyra steg. När vi körde om experiment 10 med den rekonstruerade kantlistan, samma regler, startvillkor och teckenkonvention fick vi identiska tal för våg, diffusion och flöde vid alla 121 sparade tidpunkter. Detta kontrollerar att grafen går att återanvända. De andra utvecklingslagarna var redan givna.

## Vad betyder dimension, riktning och krökning här?

**Dimension.** Vi tolkar varje trippel där alla är grannar som en fylld triangel. Ingen grupp om fyra är parvis sammanbunden. Grannarna runt varje nod bildar exakt en ring och varje kant ligger i två trianglar. Då har varje punkt ett lokalt tvådimensionellt grannskap. Orienteringen går att välja konsekvent över hela ytan. Eulerkarakteristiken är

```
χ = antal noder − antal kanter + antal trianglar = 29 − 81 + 54 = 2.
```

En sammanhängande sluten orienterbar yta med detta värde har släkte noll, alltså sfärens topologi. Grafen som enbart punkter och linjer är ett endimensionellt komplex. Den tvådimensionella tolkningen använder uttryckligen regeln att fylla trianglar. Det förra nätet byggdes för att innehålla en sådan struktur. Rekonstruktionen behövde ingen information om dess konstruktion.

**Riktning.** Runt nod 1 får vi grannarna 4, 21, 23 och 24 i cyklisk ordning. Man kan lika gärna följa ringen åt andra hållet. Vi kan föra ett valt varv vidare över alla trianglar. Det finns ingen absolut kompass, ingen information om vilken sida som är utsida och ingen unik placering i rummet.

**Krökning.** Om varje kant får längd ett och varje triangel är platt och liksidig blir vinkelunderskottet vid nod i lika med 360° − 60° gånger antalet grannar. Här är det positivt vid 20 noder, noll vid fem och negativt vid fyra. Summan är 720° = 4π radianer. Detta är integrerad diskret krökning för den valda metriken. Den vridbara bilden är en separat grafisk placering på en rund sfär. Den har varken lika långa kanter eller den beräknade lokala krökningen.

## Varför en källa ibland misslyckas

Tänk dig att en enda nod är granne med alla andra. Om pulsen startar där, får alla övriga noder exakt samma komplexa amplitud. Varje kant mellan två av dem verkar därför på en skillnad som är noll. Man kan lägga till eller ta bort vilka kanter som helst mellan dessa noder utan att ändra någon av de observerade tidsserierna.

## Två sätt att mäta

### A · En startnod, många tider

En symmetrisk graflaplacian har reella ortonormala egenvektorer vⱼ med egenvärden λⱼ. Starta vid s. Sätt wⱼ = vⱼ(s)vⱼ, en vektor med ett värde per mätpunkt. Sannolikhetsvektorn kan skrivas

```
P(t) = konstant + Σ över j < k av bⱼₖ cos((λₖ−λⱼ)t)
bⱼₖ = 2 wⱼ ⊙ wₖ.
```

Symbolen ⊙ betyder multiplikation element för element. Vi observerar alltså frekvensskillnader. Bland 29 egenvärden finns som mest 406 positiva skillnader. I försöket kunde alla dessa skiljas åt. Den konstanta komponenten ger en sammanlagd rang på 407.

**Hur får vi tillbaka de ursprungliga frekvenserna?** Den konstanta egenvektorn på en sammanhängande graf är v₀ = 1/√n i varje nod, med λ₀ = 0. En linje där den ingår har b = 2wⱼ/n. Då följer en enkel kontroll av skalärprodukten

```
n (b · b) = 2 b(s).
```

Vi valde de 28 positiva frekvenser som bäst klarade kontrollen, mätt som absolut differens delad med summan av beloppen. Det största felet bland de valda var 0,0000109, det minsta bland de övriga 0,00154. De normaliserade vektorerna b är egenvektorerna upp till tecken. Tecknet försvinner i ytterprodukten. Vi bildade

```
L ≈ Σ λⱼ bⱼ bⱼᵀ / (bⱼ · bⱼ).
```

Utanför diagonalen betyder ett värde under −½ att vi väljer en kant. Hela argumentet för denna urvalsregel på just vårt nät finns längre ned. Metoden kan misslyckas vid upprepade frekvensskillnader, osynliga egenmoder eller andra linjer som råkar klara kontrollen.

### Hur avkodningen görs numeriskt

Vi använder tidpunkterna |2j + δ| för j = 0,…,874 och δ = 0 eller ±2,8/29. Efter att en dubblett vid j = 0 tagits bort återstår 2 624 tider. Vi drar nytta av att P(t) är jämn. Sätt a = 2r för r = 0,…,839 och b = 2k för k = 0,…,35. För varje nod bildas två tabeller

```
X(a,b) = medel av P(a+b) och P(a−b)
Y(a,b) = medel av P(a±b±h) över alla fyra teckenkombinationer
h = 2,8/29.
```

Varje frekvens ν bidrar med cos(νa) cos(νb) gånger sin nodvektor i X. I Y finns ytterligare faktorn cos(νh). Vi sätter nodkolumnerna intill varandra. Med en singulärvärdesuppdelning X ≈ U S Vᵀ till rang 407 får matrisen Uᵀ Y V S⁻¹ egenvärdena cos(νh) om båda faktorerna har full rang. Alla λ ligger i [0,n] eftersom L plus komplementgrafens laplacian är nI − 11ᵀ. Därför är νh mindre än π och arccos entydig. Egenvektorerna lyfts tillbaka med U och skalas till ett vid a = 0. Minsta kvadratmetoden ger sedan nodvektorerna för b = 0.

### Känslighet för avrundning

Vi avrundade sannolikheterna före hela avkodningen. Varje rad är en körning med samma startnod och samma provtider. Tabellen är en känslighetskontroll för denna algoritm, inte en allmän precisionsgräns.

| Decimaler | Felklassificerade par av 406 |
|---:|---:|
| 14 | 0 |
| 12 | 0 |
| 11 | 9 |
| 10 | 18 |
| 9 | 24 |
| 8 | Linjerna kunde inte separeras |

Vid elva decimaler översteg avvikelsen från en giltig heltalslaplacian ett. En praktisk avkodare bör då avstå från att ange en säker kantlista. Den lilla skillnaden mellan närliggande frekvenser, cirka 0,00035 i det trängsta fallet, illustrerar svårigheten.

### B · Många startnoder, en kort tid

För en okänd enkel odirigerad graf med n noder kan man i stället starta vid n−1 olika noder och mäta vid t = 1/(2n). För varje nodpar räcker det att välja den ena som start. Vi sätter en kant om sannolikheten vid den andra överstiger t²/4.

**Varför tröskeln fungerar.** Dela upp L i gradmatris och negativ grannskapsmatris. Låt gradmatrisen verka exakt mellan hoppen. För en direkt kant har bidraget från ett enda hopp belopp t gånger |sin z / z| där z är halva gradskillnaden gånger t. Detta ses genom att integrera fasfaktorn för hopptiden från 0 till t. Eftersom |z| ≤ 1/4 blir beloppet minst 0,989 t. Utan kant är detta bidrag noll.

För r hopp finns högst n upphöjt till r−1 val av mellanliggande noder. Fasfaktorerna har belopp ett och den ordnade tidsintegralen har volym tʳ/r!. Det sammanlagda beloppet från två eller fler hopp är därför högst

```
(exp(nt) − 1 − nt) / n < 0,298 t.
```

Därmed hamnar direkt grannskap säkert över t/2 i amplitud och övriga under. Kvadrering ger tröskeln. Vi kontrollerade alla 992 sammanhängande enkla grafer med fyra till sju noder i NetworkX Graph Atlas. Samtliga blev rätt. Minsta observerade sannolikhet för en kant var 0,9793 t² och den största för ett par utan kant var 0,03154 t².

**Gränsen n−1 är optimal i värsta fall** för n ≥ 3 om vi bara får starta i en nod åt gången. Följ en eventuell adaptiv mätstrategi på en fullständig graf. Om två noder aldrig används som start kan deras gemensamma kant tas bort utan att ändra någon mätning från övriga startnoder. Då kan strategin inte skilja de två graferna åt ens med obegränsat många provtider.

### Simulerad mätstatistik

För 29-nätet drog vi utfall ur varje korttidsfördelning för 28 startnoder och använde de uppmätta andelarna. Varje försök rekonstruerade hela grafen. Vi upprepade varje nivå 250 gånger med en fast slumptalsföljd.

| Utfall per startnod | Helt rätt nät | Felaktiga nodpar i medeltal |
|---:|---:|---:|
| 10 000 | 3 av 250 | 4,22 |
| 30 000 | 154 av 250 | 0,48 |
| 100 000 | 250 av 250 | 0 |
| 300 000 | 250 av 250 | 0 |

Detta är en simulering av oberoende utfall utan andra felkällor. En helt lyckad serie är ingen garanti för framtida försök. De två metoderna har olika kostnader i antal startnoder, provtider och precision.

## Varför just 29-nätet går att känna igen

Här följer en separat matematisk kontroll av identifierbarhet med exakta sannolikheter. Den förutsätter alla numrerade mätpunkter och samma kända utvecklingslag. Den är inte ett felbevis för flyttalsalgoritmen.

### 1 · De positiva egenvärdena är särskiljbara

Ta bort faktorn x från det återfunna nätets karakteristiska polynom. Det återstående heltalspolynomet har grad 28. Skriptet certify.py verifierar med exakt aritmetik att det är irreducibelt modulo 23 och har två olika irreducibla faktorer av grad 1 och 27 modulo 37. Dedekinds sats om cykeltyper ger transitivitet och en permutation som fixerar en rot och cyklar övriga 27. Gruppen är därmed dubbelt transitiv på de 28 positiva rötterna.

En rationell linjär relation mellan rötterna skulle fortfarande gälla om vi medelvärdesbildade över alla permutationer i gruppen som fixerar en given rot. Alla andra koefficienter ersätts då av sitt gemensamma medelvärde. Eftersom summan av rötterna är 162 och den fixerade roten är irrationell måste både medelvärdet och dess egen koefficient vara noll. Gör detta för varje rot. Därmed är rötterna linjärt oberoende över de rationella talen. Alla 406 positiva skillnader inklusive skillnader mot noll är olika.

De spektrala projektorerna är algebraiska uttryck i L och egenvärdena och permuteras av samma grupp. Om någon positiv mod vore osynlig vid en viss nod skulle alla positiva moder vara osynliga där, i strid med att deras projektorer summerar till I − 11ᵀ/n. Detta gäller varje möjlig startnod.

### 2 · Bara 28 linjer klarar skalärproduktstestet exakt

För två positiva moder j,k är villkoret n(b·b) = 2b(s) ekvivalent med

```
Σᵢ vⱼ(i)² vₖ(i)² = 1/n.
```

De kvadrerade komponenterna är projektorernas diagonaler. Om villkoret gällde för ett enda par skulle det genom dubbel transitivitet gälla alla olika positiva par. Fixera j och summera över k skilt från j och noll. Då måste Σᵢ vⱼ(i)⁴ = 1/n. Det är likhetsfallet i Cauchy–Schwarz och skulle kräva att alla komponenter har samma belopp. Med 29 reella komponenter av lika belopp kan summan inte vara noll, vilket strider mot ortogonaliteten mot den konstanta vektorn.

En annan graf på samma numrerade noder med exakt samma kurvor måste också ge 406 olika positiva frekvenser, vilket är maximalt. Den måste därför ha enkla egenvärden, en enda nollmod och inga osynliga moder. Dess 28 linjer mot noll måste vara just de 28 som klarar testet. Då ger ytterprodukterna samma L, alltså exakt samma kantlista.

### 3 · Ett gränsfall som kräver oändlig precision

I teorin räcker för detta nät till och med hela den exakta sannolikhetsvektorn vid en enda känd positiv rationell tid. Skillnaden mellan två kandidaters signaler kan skrivas som en ändlig summa av exponentialer med algebraiska koefficienter. Egenvärdena är algebraiska eftersom matriserna har heltalselement. Efter sammanslagning av lika frekvenser är exponenterna vid den givna tiden olika algebraiska tal. Lindemann–Weierstrass sats säger att exponentialerna är linjärt oberoende över de algebraiska talen. Om skillnaden är exakt noll måste varje koefficient vara noll. Då är hela tidskurvorna lika och föregående steg gäller.

Detta är ett entydighetsargument. Vi har ingen praktisk avkodning från ett enda avrundat prov. Räkna inte en exakt reell sannolikhet som ett enda experimentellt utfall.

## Reproducera

Medföljande trace.npz räcker för att börja direkt med blind.py. Den innehåller enbart provtider, startnodens index och sannolikhetsmatrisen. För att skapa om hela experimentet, använd Python 3.11 med NumPy, SymPy och NetworkX och kör följande kommandon från paketets rot.

```
python experiments/wave_inverse/emit.py
python experiments/wave_inverse/blind.py
python experiments/wave_inverse/certify.py
python experiments/wave_inverse/geometry.py
python experiments/wave_inverse/test.py
```

emit.py använder den gamla grafen för att simulera observationer. blind.py bygger answer.json i en separat process. certify.py faktoriserar det karakteristiska polynomet och skriver certificate.json. geometry.py läser den återfunna kantlistan, kontrollerar grannringarna och skapar geometry.json och predicted.json med hjälp av de tidigare modellreglerna. För bilden tas en nod tillfälligt ut. Dess grannring läggs på en polygon och inre punkter placeras med grannmedelvärden. Därefter förs noderna till en sfär och placeringen justeras för läsbarhet. Koden verifierar konsekvent orientering och en total rymdvinkel på 4π. Inga bildkoordinater används vid avkodningen.

test.py öppnar facit och jämför. tests.json innehåller även avrundningstestet, utfallsförsöken och motexemplet. I koden börjar nodnumreringen vid noll. Resultat vid stark avrundning kan bero på version och numeriska bibliotek. Kodens två kompletterande mätmetoder användes i separata försök.

## Bakgrund och status

- [Szigeti med flera om korttidsbeteende för kvantvandringar](https://arxiv.org/abs/1905.03914) och [Zhang och Sarovar om identifiering av Hamiltonoperatorer från tidsserier](https://arxiv.org/abs/1401.5780).
- [Keith Conrad om Dedekinds sats](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf) och [Lindemann–Weierstrass sats](https://encyclopediaofmath.org/wiki/Lindemann_theorem).
- [Diskret Gauss–Bonnet och vinkelunderskott](https://brickisland.net/DDGSpring2016/wp-content/uploads/2016/02/DDG_CMUSpring2016_GeometricStructure.pdf), [Tutte-inbäddning](https://www.cs.harvard.edu/~sjg/papers/tutte.pdf) och [NetworkX Graph Atlas](https://networkx.org/documentation/stable/reference/generated/networkx.generators.atlas.graph_atlas_g.html).

Detta är en syntetisk studie inom [dot-product-checks](https://github.com/izaxon/dot-product-checks/). Härledningarna är arbetsresultat utan oberoende sakkunniggranskning. Vi gör inget anspråk på vetenskaplig prioritet.
