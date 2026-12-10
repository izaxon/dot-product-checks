# Hur lite information räcker? Första studien

**Nästa etapp är genomförd:** [rätt våg, rätt flöde och rätt energi mot en
uppmätt lagringsbudget](structure-budget-study.md). Där finns både
kodning av 3D-vågbilder och självständigt utvecklade reducerade 2D-flöden.
[Utforska felgränserna interaktivt](https://izaxon.github.io/dot-product-checks/structure-budget.html).

Status: 10 december 2026. Detta är ett avgränsat experiment med representationer
av en bestämd gittermodell. Det visar vilka förenklingar som är exakta under
angivna villkor, och ger konkreta motexempel när villkoren bryts. Det bevisar
ingen universellt minsta representation och introducerar ingen ny kvantfysik.

[Öppna 3D-labbet med jämförelsen aktiverad](https://izaxon.github.io/dot-product-checks/quantum3d.html?compare&probe=symmetric).

## Vad som är byggt

- Flyttbar källa i höjdled och en separat faslutning i z. Standardförsöket är
  oförändrat när båda är noll.
- Jämförelse av hela detektorytan, den summerade y-kurvan och totalt registrerad
  sannolikhet. Ingen binning används i felmåtten.
- En uttrycklig knapp som pausar och mäter sannolikhetstäthetens skillnad i alla
  3D-celler. GPU-läsningen görs ett z-snitt i taget för att begränsa arbetsminnet.
- Tre packade CPU-representationer, med faktisk arraylagring och explicita
  kontroller av när en representation får användas.
- Beräkning av sannolikhetsström mellan grannar och test av dess fasberoende och riktning.
- Ett separat, litet viskositetstest mot en analytiskt känd skjuvström.

De nya packade CPU-representationerna är ett experimentverktyg. Webblabbets
WebGL-beräkning använder fortfarande sina befintliga RGBA32F-texturer. Det finns
ännu ingen uppmätt förbättring av GPU-minne, bildfrekvens eller beräkningstid.

## Komplexa tal och reella talfält

Ett komplext tal kan representeras av ett par reella tal. Operationen
`i * (u + i v)` blir paret `(-v, u)`. Fasen och rotationen försvinner inte när
vi ändrar datatyp eller koordinater.

I [representationsmodulen](quantum3d-representation.js) skriver vi

\[
\psi=D(a+ib),\qquad
D_j=\begin{cases}1,&j\text{ vit},\\ i,&j\text{ svart}.\end{cases}
\]

Både a och b är vanliga reella arrayer. Med L som schackbrädets antisymmetriska
grannoperator, V som reell potential och gamma som absorptionshastighet blir

\[
\dot a=La+Vb-\gamma a,\qquad
\dot b=Lb-Va-\gamma b.
\]

Vita celler har `(La)_j = -J sum(a_grannar)` och svarta har motsatt tecken.
Två sådana fält beskriver godtyckliga komplexa tillstånd i vår modell utan
informationsförlust. Det är ett koordinatbyte med samma antal amplitudvärden.

| Representation | Lagrade amplituder för N celler | Villkor |
| --- | ---: | --- |
| Komplex referens | 2N reella tal | Alla tillstånd som modellen stöder |
| `two-field` | 2N reella tal | Samma tillstånd, även rumslig potential |
| `sector-a` | N reella tal | b är noll; denna implementation kräver V = 0 |
| `mirror-even` | N reella tal | Jämnt nät; våg, geometri, potential och absorption har rätt z-spegelsymmetri |

`encodeSector` och `encodeMirrorEven` kontrollerar villkoren. De avvisar
otillåtna tillstånd. `projectSector` är en annan, uttryckligen förlustgivande
operation. Den kastar bort b och återställer inte normen.

### Ett fält kan lagra hela den symmetriska vågen

Låt R spegla z till n−1−z och låt s vara +1 på vitt och −1 på svart.
För jämnt n byter speglingen färg. Om den fulla vågen uppfyller R psi = psi,
kan det andra reella fältet återvinnas genom

\[
b_j=s_j a_{Rj}.
\]

Därmed återvinns hela den komplexa vågen, dess täthet och dess ström. Det är
mer information än den ursprungliga kompakta modellens lokala täthet visar.
Frihetsgraderna motsvarar en komplex våg på halva den spegelsymmetriska domänen.

Även en rumsligt varierande potential fungerar om den är spegelsymmetrisk.
Potentialsteget blir då en rotation mellan två spegelcellers lagrade värden.
Denna extra, icke-lokala avkodning skiljer sig från webblabbets ursprungliga
punktvisa schackbrädesprojektion, som fortfarande är avstängd för tunnling.

## Varför hundraprocentig kurvlikhet är ett svagt mått

Sätt C psi = s psi* och P = (I+C)/2. I det symmetriska grundförsöket är den
normaliserade kompakta vågen chi = sqrt(2) P psi. Då gäller

\[
|\chi_j|^2=|\psi_j|^2+s_j\operatorname{Re}(\psi_j^2).
\]

Den extra termen är udda under z-speglingen. När hela höjden summeras försvinner
den. Symmetriska absorberare bevarar samma identitet för detektorns y-profil.
Det gäller redan före normalisering och binning, bortsett från flyttalsfel.

Detta är en egen härledning för uppställningen, byggd på känd bipartit struktur.
En identisk kurva testar alltså inte alla frihetsgrader i den fulla vågen.

### Resultat från den första CPU-studien

[Full rapport](../experiments/results/quantum3d-representation.md) och
[maskinläsbara resultat](../experiments/results/quantum3d-representation.json).
Studien använder 32³ celler, våglängd 12, 150 steg och sluttid 72.

- Två reella fält återger referensen för alla sju testfall, inklusive asymmetrisk
  potential. Oberoende exakthetstester ger komponentfel under 7e−18 i de testade
  små näten.
- Den strikta spegelrepresentationen återger hela tillståndet i de symmetriska
  fallen, även med symmetrisk potential och absorption.
- En källa med faslutning 0,14 avvisas korrekt av spegelrepresentationen.
  Om vi i en separat felsökningskontroll ändå antar spegelsymmetri blir den
  normaliserade täthetens TV-avstånd cirka 41,74 procent och hela detektorytans
  cirka 36,96 procent. Y-kurvans TV-avstånd är samtidigt bara cirka 0,000113
  procent. Den felaktiga representationen är inte ett tillåtet produktionsläge.
- Ett tillstånd som ligger helt i det bortkastade b-fältet projiceras till noll.
  Det är ett direkt motexempel för just den projektionen.

TV är halva summan av absolutskillnader mellan separat normaliserade
fördelningar. Därför redovisas också absolut norm, detekterad sannolikhet och
total budget. CPU-studien behåller projektionens minskade norm, medan
webblabbet normaliserar sina båda startpaket till ett. Dessa två konventioner
ska inte blandas ihop när råa sannolikheter eller tillståndsfel jämförs.

### Faktisk lagring

Vid 32³ celler, Float64:

| Representation | Amplituder | Detektor + övriga förluster | Tillståndsarrayer totalt |
| --- | ---: | ---: | ---: |
| Komplex referens / två reella fält | 524 288 byte | 524 288 byte | 1 048 576 byte |
| Ett reellt fält | 262 144 byte | 524 288 byte | 786 432 byte |

Amplitudlagringen halveras i det tillåtna enfältsfallet. När full förlusthistorik
behålls är minskningen för dessa tillståndsarrayer 25 procent. Delad geometri,
objektkostnad, GPU-texturer och tillfälligt avkodade utdata ingår inte i dessa
totalsiffror. Rapporten specificerar dem separat. Detta är inte ett bevis på
minsta möjliga bitmängd: exempelvis normalisering, global fas och blockerade
celler kan innebära ytterligare begränsningar.

### Kontroller med de riktiga shaderprogrammen

[Native GLES-proverna](../experiments/results/quantum3d-native-probes.json)
kör webblabbets faktiska GLSL på 48³, till t = 40,1067, via Mesa llvmpipe.
Detta är programvarurendering och verifierar inte Android eller browser-DOM.

För grundförsöket är täthetens normaliserade TV-skillnad cirka 31,02 procent,
hela detektorytans cirka 0,02236 procent och y-kurvans cirka 0,00000591 procent.
Även flyttad källa och faslutning lämnar mycket små detektorskillnader för dessa
släta paket. Att bryta en garanti betyder inte att ett stort fel måste synas i
varje sammanfattande mätning. Därför finns nu även knappen för hela volymtätheten.

## Kopplingen till flöden

För vår gittermodell, med hbar = 1 och J = 1/h², är sannolikhetsströmmen ut från
cell i till dess granne j

\[
I_{i\to j}=2J\operatorname{Im}(\psi_i^*\psi_j).
\]

Den nya funktionen `bondProbabilityCurrent` beräknar detta från både fulla och
packade tillstånd. Testerna verifierar riktningen mot en analytisk plan våg.
Ur gitterekvationen följer kontinuitetsbalansen

\[
\dot\rho_i=-\sum_{j\sim i}I_{i\to j}-2\gamma_i\rho_i.
\]

Detta är sannolikhet per tid mellan celler. Det är ännu inte massflöde i en
klassisk vätska och ingen Navier–Stokes-lösare.

### Madelungs omskrivning

För en slät skalär vågfunktion utan noder lokalt kan vi skriva

\[
\psi=\sqrt\rho\,e^{iS/\hbar},\qquad \mathbf v=\nabla S/m.
\]

Schrödingerekvationen ger då en kontinuitetsekvation och en Euler-liknande
rörelseekvation:

\[
\partial_t\rho+\nabla\cdot(\rho\mathbf v)=0,
\]
\[
\partial_t\mathbf v+(\mathbf v\cdot\nabla)\mathbf v
=-\nabla(V+Q)/m,\qquad
Q=-\frac{\hbar^2}{2m}\frac{\nabla^2\sqrt\rho}{\sqrt\rho}.
\]

Fasen har blivit en hastighetspotential. Kvantpotentialen Q ger en extra kraft.
En sådan skalär fas ger lokalt virvelfri hastighet där tätheten är positiv,
medan allmänna vätskeflöden kan ha släta virvelfält. Vid noder är omskrivningen
singulär; globalt måste cirkulation och fasvillkor också bevaras. Enbart
godtycklig täthet och hastighet är därför inte alltid en fullständig ersättning.

### Är viskositet att vågen krockar med sig själv?

Viskositet överför rörelsemängd mellan delar av en fluid som rör sig olika snabbt.
Ordning i den makroskopiska rörelsen övergår till intern värme. Molekylär rörelse
och växelverkan ligger bakom detta. En vågs självinterferens kan däremot vara
helt reversibel. Inte heller en godtycklig icke-linjär självkoppling ger
automatiskt viskositet; den kan bevara energin.

För en inkompressibel fluid med konstant kinematisk viskositet är den viskösa
termen `nu * Laplacian(v)`. Den utjämnar hastighetsskillnader. Den tar inte bort
massa, och i ett periodiskt, isolerat fall bevarar den den globala rörelsemängden.
Vår absorber tar i stället bort sannolikhet från det modellerade området.

Det är fullt möjligt att makroskopisk friktion uppkommer från fler mikroskopiska,
i grunden reversibla frihetsgrader när bara en del av informationen följs.
Den mekanismen finns inte i vår enkla enpartikelmodell. En användbar fluidmodell
behöver antingen sådana extra frihetsgrader eller en väl definierad effektiv
dissipation med rätt bevarandelagar och energibokföring.

## Ett första verkligt viskositetstest

[Experimentkod](../experiments/viscous-shear.mjs) och
[resultat](../experiments/results/viscous-shear.json).

Vi jämför en nätberäkning med ett exakt specialfall av inkompressibel
Navier–Stokes i ett periodiskt område:

\[
\mathbf v=(\bar U+A(t)\sin(ky),0),\qquad
A(t)=A_0e^{-\nu k^2t}.
\]

Tryck och täthet är konstanta. Advektionstermen är noll i detta fall. Medelrörelsen
bevaras, medan energin i variationerna, A²/4 per massenhet, avtar. Skillnaden
mellan ursprunglig och kvarvarande variationsenergi bokförs som värme. Ingen
temperatur-PDE har lagts till.

| Antal nätpunkter | Absolut amplitudfel vid t = 2 | Absolut energifel |
| ---: | ---: | ---: |
| 32 | 0,0014509 | 0,0005830 |
| 64 | 0,0003609 | 0,0001451 |
| 128 | 0,0000901 | 0,0000362 |

Felet minskar cirka fyra gånger när upplösningen fördubblas och tidssteget
minskas proportionellt mot cellbredden i kvadrat. Medelhastighetens största
drift är 1,34e−15. När viskositeten sätts till noll förblir nätfältet oförändrat.

Den kända sinusfamiljen kan beskrivas av två lagrade tal: medelhastighet och
amplitud. Det använder 16 byte i den faktiska Float64-arrayen, jämfört med
256–1 024 byte för nätfältet i dessa prov. Vågtal och fas är givna. Detta visar
värdet av att välja representation efter problemklassen; det komprimerar inte
godtyckliga flöden till två tal.

## Återskapa försöken

```sh
node tests/quantum3d-physics.mjs
node tests/quantum3d-representation.mjs
node experiments/quantum3d-representation.mjs --n=32 --steps=150
node experiments/viscous-shear.mjs
python tests/quantum3d-gles.py
python experiments/quantum3d-native-probes.py
```

De fyra Node-kommandona behöver inga paket. GLES-kommandona behöver NumPy och
native EGL/GLES; se instruktionerna i Python-filen. Dessa kontroller ersätter
inte ett test av hela gränssnittet på en faktisk telefon med WebGL 2.

## Fortsättning som resultaten motiverar

1. Visa korrekt avkodat sannolikhetsflöde och bevara skillnaden mellan projektion
   och exakt symmetrireduktion i alla mätningar.
2. Pröva kontrollerad approximation när symmetribrottet är litet, med felgränser
   för både tillstånd och observationer. En liten y-kurvskillnad räcker inte.
3. Jämför faktisk körtid och minne mot en komplex lösare på halva den symmetriska
   domänen innan någon prestandafördel påstås.
4. Utöka det separata fluidtestet till ett känt virvelflöde, exempelvis
   Taylor–Green, och kontrollera divergens, rörelsemängd och viskös energiminskning.

## Tidigare arbeten och källor

- Pemberton-Ross, Kay & Schirmer (2010), [Quantum Control Theory for State
  Transformations](https://arxiv.org/pdf/1003.4290), Lemma 2: reella och imaginära
  amplituder på bipartita nät.
- Coutinho & Godsil (2020), [Graph Spectra and Continuous Quantum Walks](https://homepages.dcc.ufmg.br/~gabriel/assets/files/coutinho-grafspec.pdf),
  avsnitt 1.8–1.9: generell bipartit blockstruktur och reell omfasning.
- Khesin, Misiolek & Modin (2018), [Geometric hydrodynamics via Madelung
  transform](https://pmc.ncbi.nlm.nih.gov/articles/PMC6004435/).
- Reddiger & Poirier (2022), [Towards a mathematical Theory of the Madelung
  Equations](https://arxiv.org/abs/2207.11367): lokala och globala villkor.
- Chern med flera (2016), [Schrödinger's Smoke](https://cseweb.ucsd.edu/~alchern/projects/SchrodingersSmoke/):
  en praktisk fluidrepresentation med två komplexa komponenter, särskild energi
  och projektion på inkompressibilitet; artikel och kod finns på författarsidan.
- Meng & Yang (2023), [Hydrodynamic Schrödinger equation](https://doi.org/10.1103/PhysRevResearch.5.033182):
  generaliserad brygga till strömning med virvlar.
- Meng & Yang (2024), [Quantum spin representation for the Navier–Stokes
  equation](https://arxiv.org/abs/2403.00596): kopplingen kräver en icke-linjär
  tvåkomponentsmodell och en diffusionsterm. Vårt nuvarande kvantlabb implementerar
  inte den modellen.
- NASA Glenn, [Viscosity](https://www.grc.nasa.gov/www/BGH/viscosity.html):
  viskösa spänningar och hastighetsgradienter.

Forskningsarbetenas kvantdatorresultat innebär inget löfte om hastighetsvinst i
vårt klassiska webblabb. Representation, fysisk modell och hårdvarualgoritm
måste jämföras var för sig.
