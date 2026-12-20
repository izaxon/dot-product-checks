# Reproducera 27A–P och 28A

[Resultat](27-result.md) · [Mätningar](27-measurements.md) · [Enskilt byte](28-result.md) · [Källkod och CSV](../experiments/elastic/)

## Snabbaste vägen

Använd grenen `research/wave-flow`. Hämta [vagen-valjer-grannar.html](vagen-valjer-grannar.html) som fil och öppna lokalt. Sidan har inbäddade mätvärden och inga externa beroenden. GitHubs filvy visar källtext. På den här grenen förutsätter vi ingen separat webbpublicering.

Kör `python experiments/elastic/audit.py` från projektroten för att läsa om huvudmåtten i 27 från de publicerade tabellerna. Detta använder bara Python och simulerar inga banor. För 28A, gruppera `single.csv` och `guard_single.csv` efter n och h. Räkna rader där `delta` är minst 0,1. Kolumnen är skillnaden mellan `addNew` och `addOld` inom samma körning. `neutral` räknar de valda byten där den oberoende rekonstruktionen gav en ökning under 10⁻¹⁰.

## Från grunden

Referenskörningen använder Windows x64, MSVC, Python 3.11, NumPy 2.4.6 och NetworkX 3.6.1. Använd ett komplett projekt med `experiments/bridgefield/field.py` och dess `graphs.json`. NumPy behöver stöd för `bitwise_count`. Använd flyttal med dubbel precision, aktiverade assertions och utan fast-math. Kör i en utvecklarterminal för Visual Studio med x64. Följande block är PowerShell. Mappen `work` skapas automatiskt. Räkna med flera GB ögonblicksbilder, ett antal parallella arbetstrådar och betydande körtid. En omkörning skriver om motsvarande lokala tabeller. Använd en separat kopia om originalen ska jämföras.

```powershell
Set-Location experiments/elastic
$env:OPENBLAS_NUM_THREADS = '1'
python -m pip install numpy==2.4.6 networkx==3.6.1
cl /nologo /O2 /EHsc /std:c++17 /Fe:evolve.exe dynamics.cpp
cl /nologo /O2 /EHsc /std:c++17 /DDOT_LINEAR /Fe:dotwave.exe dynamics.cpp
cl /nologo /O2 /EHsc /std:c++17 /DDOT_LINEAR /DHETERO /Fe:mixed.exe dynamics.cpp
```

På Linux med little-endian, 32-bitars int och sedvanlig komplexrepresentation kan samma tre byggen göras med `g++ -std=c++17 -O3 -pthread dynamics.cpp -o evolve`, sedan `-DDOT_LINEAR` för `dotwave` och båda definitionerna för `mixed`. Den plattformen har inte verifierats här.

### A–I

```powershell
python free.py
python -c "from measure import measure; measure(['U','R','sphere'],'regular'); measure(['S'],'directional')"
python check.py
python probes.py
python -c "from free import generate; generate(['T','I'],'local')"
python -c "from measure import measure; measure(['T','I'],'local')"
python null.py
python scale.py go
python scale.py
python cycles.py
python packets.py
python compact.py
python speed.py go analyze
```

### J–P och efteranalyserna

```powershell
python confirm.py go
python confirm.py
python verify.py
python verify.py refine
python blind.py go
python blind.py
python linear.py go
python linear.py
python delay.py go
python delay.py
python lagcheck.py
python mixed.py go analyze
python impact.py go analyze
python shadow.py go
python transfer.py go
python parity.py
python timing.py
python freeze.py
```

### 28A och kontroll av dödlägen

```powershell
python single.py go
python single.py
python guard.py go single pairs
python audit.py
python build.py
```

`build.py` läser 27L:s första externa fall med 128 noder samt `outside.csv` och `transfer.csv`. Det skapar HTML-filen under `docs`. Med Node.js, Playwright och dess Chromium tillgängliga kan `node ui.cjs` kontrollera den från disk med nätverk avstängt i webbläsaren. Variabeln `CHROME_BIN` kan peka på en egen Chromium. Kontrollen provar bredderna 360, 768 och 1150, uppspelning, val av vy, tidsreglage, blandning och avläsning av enbart nya länkar.

## Vad beräknas?

- `common.py` använder NumPys slumptalsgenerator med frö, storlek och strömnummer. Startgrafer skapas genom att para halvkanter och avvisa slingor, dubbletter och osammanhängande nät. De sparade binärfilerna innehåller varje tidpunkts komplexa z följt av tre grannar per nod eller fyra platser med −1 som utfyllnad. Även vid normalisering sparas z. Det interna fältet i integratorn är då y.
- `dynamics.cpp` använder RK4. För R tabelleras vikt och länkenergi med kubisk Hermiteinterpolation på intervall av längd 1/32768. Direktberäkningen använder åtta Newtoniterationer. D använder skalärprodukten direkt. Integrationen söker den första tillåtna händelsen i varje försökssteg. Teckenbyte ger ett intervall. Vid lika tecken undersöks också möjliga extrema nära noll med en kubisk uppskattning när det minsta ändpunktsbeloppet är högst $128h^2/n$. Tiden preciseras mot en ny RK4-beräkning. Efter ett byte beräknas alla kopplingar på nytt.
- Den lokala regeln ser bara ett litet grannskap. Simuleringsprogrammet använder en global klocka för att välja nästa händelse. Även avläsaren ser hela vågen. Gränsvärden för mätning används aldrig för att välja en framtida graf.
- `errH` är maximal energidrift vid sparade tider delad med max av ett och startenergin. `errM` och `errSum` är absoluta avvikelser i kvadrerad norm respektive fältsumma. `jump` är största lokala energihopp vid byte. `slopeDiff` mäter skillnad i normalhastighet. `ties` räknar en kandidat inom 10⁻¹¹ från dittills tidigaste kandidat i samma steg. Det är en varningssignal som också kan fånga en kandidat som senare ersätts.
- I kontrollerade tabeller med dessa kolumner är maximal drift för H under 2,13 × 10⁻⁷, för M under 1,07 × 10⁻⁷ och för summan under 1,31 × 10⁻¹³. Största rapporterade lokala hopp är under 2,1 × 10⁻¹⁵. Den oberoende kontrollen av 987 byten i K± och D± med hela grafens energi gav högst 2,23 × 10⁻¹⁵. [Verifiering](../experiments/elastic/verify.csv).
- I [A](../experiments/elastic/checks.csv) kontrolleras 16 korta förlopp inklusive rotation, omnumrering, finkörning, separat återspelning och konstant fält. Tidsvändning av åtta U-förlopp återställde samtliga grafer med fältfel under 6,4 × 10⁻¹³. Vid lång körning kan en halvering av steget däremot ge en helt annan bana. [Halveringskontrollen](../experiments/elastic/halve.csv) vid 512 för U har bara 0,39 procent gemensamma slutlänkar. De två K-reglerna har där 100 procent på det undersökta fröet.
- Nära samtidighet flaggades i tre S-banor i B, en S-bana i G och en U-bana i J. En finit sökning kan missa tätt liggande nollpassager. En liten drift bevisar varken rätt händelseföljd eller entydighet vid konkurrerande byten. [28A](28-result.md) visar också hur ett matematiskt dödläge kan väljas av avrundning. Alternativet P i C++ är en särskild numerisk kontroll som kräver $\Delta K>10^{-10}$. De ursprungliga tabellerna använder strikt positivt flyttalsvärde. Kontrollen har gjorts om från start för normaliserad 27P vid huvudsteget och för hela 28A. Övriga ursprungliga serier är inte omkörda med denna marginal.
- I `freeze.py` och `single.py` beräknas vågen på fast graf med exponentialen av den symmetriska operatorn. Den konstanta frekvensen tre tas ut separat. För återstoden är operatornormen högst tre. För tid högst en halv är trunkeringsfelet efter grad 22 högst $1.5^{23}/23!$ per enhetsvektor i exakt aritmetik. Ett urval kontrolleras mot direkt diagonalisering.

## Läs tabellerna rätt

Kompletterande tidsprov, summeringar över länkar och känslighetskontroller är inte nya oberoende system. Startfamiljerna och kriterierna anges i respektive länkad plan i [mätningarna](27-measurements.md). Efteranalyser av sjunodsgräns, tidsordning, färgbyten, fryst kontroll, summeringsordning och numerisk marginal är märkta separat. Råa binära mellanresultat ingår inte i Git. En annan kompilator eller annan ordning för flyttalsoperationer kan ändra enskilda långa förlopp.