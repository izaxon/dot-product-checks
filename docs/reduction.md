# 24A · Kan vågen bära kopplingarna själv?

16 december 2026 · [Förhandsprotokoll, låst version](https://github.com/izaxon/dot-product-checks/blob/6c5234da9e3dfa83c6d09a42f3e2ca8b2fcbe323/docs/reduction-protocol.md) · [Grundhypotes](foundation.md) · [Interaktiv HTML att spara och öppna lokalt](https://raw.githubusercontent.com/izaxon/dot-product-checks/research/wave-flow/docs/utan-kantminne.html) · [Alla mätfall](../experiments/reduction/cases.csv)

**Ja, för långlivad koncentration i det här försöket.** När varje kant följer vågen direkt och saknar eget minne klarar 36 av 64 starter kriteriet. På det fasta nätet lyckas ingen. I 24 av de 36 fallen flyttar sig också den starkaste koncentrationen enligt rörelsemåttet från [försök 13](particles.md).

![Andel godkända starter och varaktighet för samma våg med respektive utan kantminne](utan-kantminne.png)

## Vad ändrade vi?

Nätet har två ringar med 32 noder vardera. Vid varje plats finns en tvärkant mellan ringarna. I alla försök är startintensiteten lika på alla noder. En liten slumpmässig fasvariation är gemensam för båda ringarna, men i huvudtestet är tecknet på den ena ringen vänt. En stark topp måste alltså uppstå under utvecklingen. Motfasen är en avsiktligt förberedd källa till instabilitet.

- **L** har konstanta kantvikter på ett.
- **D₀** har oscillatorer som startar i vila utan deformation, som i försök 13.
- **Dₑ** har samma oscillatorer, men de startar i den jämvikt som motsvarar vågen.
- **R** har bara vågens två reella tal per nod. Vid varje delsteg löser vi q cosh²q = 6|zᵢ − zⱼ|² på varje kant och sätter w = 1 − ½ tanh q. Ingen tidigare deformation eller kanthastighet behövs.

R och Dₑ har parvis samma initiala energi och samma första vågderivata. Skillnaden är att Dₑ sedan kan lagra energi och röra sig ur jämvikt. I R ändrar vågen fortfarande kopplingarna. Den återkopplingen är momentan. Varken grannskap eller ringarnas dimension uppstår i detta test.

## Det förutbestämda beslutet

Vid varje avläsning beräknar vi M₇, den största andelen av total intensitet inom sju angränsande tvärpar. Den startar på 7/32. Godkänt kräver M₇ ≥ 0,50 vid minst 161 på varandra följande prov med tidsavstånd 0,5. Fönstret får flytta sig. Tabellen använder tidssteg 0,005. Intervallen är 95-procentiga Wilsonintervall för andelen godkända starter inom den valda fördelningen av faser.

| Modell | Godkända av 64 | Andel och intervall | Även rörelse | Median för längsta tid, alla starter | Längsta tid |
|---|---:|---:|---:|---:|---:|
| L | 0 | 0 % (0–5,7) | 0 | 0 | 0 |
| D₀ | 33 | 51,6 % (39,6–63,4) | 26 | 92 | 266 |
| Dₑ | 32 | 50,0 % (38,1–61,9) | 22 | 76 | 283,5 |
| R | **36** | **56,3 % (44,1–67,7)** | **24** | **93,25** | **254,5** |

Den primära jämförelsen var R mot L. I 36 par lyckades enbart R och i noll par enbart L. Det förhandsvalda ensidiga exakta teckentestet ger p = 2⁻³⁶ ≈ 1,46 × 10⁻¹¹ under antagandet om oberoende frön och lika sannolik riktning vid oenighet. Gränsen var 0,01. D₀ och R behövde vardera minst 16 godkända starter och L högst tre. Alla villkor, inklusive de numeriska nedan, uppfylldes vid båda tidsstegen.

**R går vidare.** Detta ger stöd för att kantminne kan undvaras för det valda fenomenet. Vi har varken prövat en minsta möjlig beskrivning eller påvisat att R är bättre än de dynamiska modellerna.

## Samma start kan ge skilda förlopp

| Jämförelse | Båda lyckas | Bara R | Bara den andra | Ingen |
|---|---:|---:|---:|---:|
| R och L | 0 | 36 | 0 | 28 |
| R och D₀ | 17 | 19 | 16 | 12 |
| R och Dₑ | 16 | 20 | 16 | 12 |

För frö 240101 var det längsta intervallet 251,5 tidsenheter med Dₑ och 35 med R. För 240105 var det 32 med Dₑ och 170 med R. Detta är exempel valda efter avläsning. Den interaktiva rapporten visar samtliga starter. Tabellen visar varför andelen lyckade försök inte säger hur väl den ena modellen förutsäger den andra för en viss våg.

**Lika fas på ringarna.** Ingen av de fyra modellerna fick en godkänd start bland 64 frön. Inte ens den högsta koncentrationen nådde 22,5 %. I denna kontroll är den initiala energin också mycket lägre. Den isolerar därför inte fasens effekt vid lika energi. [Försök 13](particles.md) innehåller en kompletterande kontroll med nästan samma energi men fassteg längs ringarna.

## En kontroll av mekanismen

Vi började med en enskild fasstörning 10⁻⁷ cos(2πmj/32). Tabellen visar förutsagda logaritmiska tillväxttakter i det antisymmetriska delrummet. För D₀ används den periodiska bakgrunden och övergångsmatrisen från [13](../experiments/particles/growth.py). För Dₑ och R används [linjäriseringen i protokollet](reduction-protocol.md). Noll i tabellen betyder att den linjära störningen oscillerar.

| Perioder runt ringen | D₀ | Dₑ | R |
|---|---:|---:|---:|
| 1 | 0,13187 | 0,13203 | 0,13229 |
| 2 | 0,22626 | 0,22631 | 0,22803 |
| 3 | 0,23108 | 0,22606 | 0,22985 |
| 4 | 0,10286 | 0 | 0 |

I den fulla simuleringen följde vi cosinusprojektionen av den relativa täthetsändringen, delad med två gånger störningsamplituden. R och Dₑ följdes till t = 23 med avläsning var 0,5. D₀ följdes vid åtta hela bakgrundsperioder om cirka 2,874085. För varje serie delade vi avvikelsens 2-norm med förutsägelsens 2-norm. Det största relativa felet bland de tolv serierna var 2,48 × 10⁻⁸ avrundat uppåt. [Mätningar och förutsagda kurvor](../experiments/reduction/checks.json).

Det fjärde mönstret skiljer start utanför jämvikt från de båda jämviktsfallen. Det växer bara i D₀ i denna linjära prövning. Att kantminnet finns i Dₑ räcker alltså inte för att starta just denna instabilitet. Senare kan andra mönster mata den fjärde moden genom icke-linjär koppling.

## Rörelse, form och kostnad

Rörelsekriteriet kräver att det starkaste sjufönstrets mitt täcker ett spann på minst åtta platser under minst 80 sammanhängande tidsenheter med godkänd koncentration och utan hopp över två platser per prov. Det kan inkludera en vändning eller byte av topp. För formjämförelsen använder vi det längsta koncentrationsintervallet hos varje godkänd start. Vi förskjuter slutprofilen ett helt antal platser så att de starkaste fönstrens mittpunkter sammanfaller. Överlappet är skalärprodukten av kvadratrötterna av de två normaliserade intensitetsprofilerna. Detta sekundära mått preciserades vid analysen.

| Modell | Median av längsta tid bland godkända | Medianöverlapp | Median H vid start | Dynamiskt tillstånd per bana | Tid för 64 starter |
|---|---:|---:|---:|---:|---:|
| L | – | – | 2,00020 | 1 024 byte | 0,38 s |
| D₀ | 148 | 0,852 | 2,00020 | 2 560 byte | 1,37 s |
| Dₑ | 173,75 | 0,849 | 1,82683 | 2 560 byte | 1,42 s |
| R | 133,25 | 0,841 | 1,82683 | 1 024 byte | 6,04 s |

R tar bort 192 av 320 reella dynamiska värden, en minskning med 60 %. Den numeriska jämviktslösningen gjorde ändå R cirka 4,25 gånger långsammare än Dₑ i just denna körning. Tiderna gäller motfas, 0,005 och 16 arbetstrådar inklusive förberedelse och insamling i minnet. De är engångsmätningar. Tabellens byte avser bara dynamiska värden i dubbelprecision. Hela Pythonprocessens högsta uppmätta arbetsmängd i RAM var cirka 92,5 MiB, inklusive sparade prov, integrator och bibliotek. [Körmiljö och tider](../experiments/reduction/env100.json).

## Numeriska kontroller och begränsningar

- Alla 64 frön 240100–240163 ingår. Fyra modeller, två fasval och två tidssteg gav 1 024 långtidskörningar till t = 400, vardera med 801 prov. Hela 64-nodsgrafen integrerades med RK4. Norm och energi jämfördes med startvärdena vid varje helt steg.
- Största normdriften vid 0,005 var 4,21 × 10⁻⁹. Största energidriften dividerad med max(1, |H₀|) var 1,07 × 10⁻⁸ avrundat uppåt. Vid 0,01 var motsvarande övre värden 1,34 × 10⁻⁷ och 3,40 × 10⁻⁷. Gränsen var 10⁻⁶ vid det finaste steget.
- **Ingen av 512 parvisa klassificeringar för koncentration ändrades** vid halvering. Det tredje tidssteget behövdes därför inte. Rörelse ändrades för frö 240110 i D₀, från ej godkänt till godkänt. Den största ändringen i uppmätt varaktighet i D₀ var 30 tidsenheter. Små fel i bevarandelagarna garanterar inte identiska banor.
- Felet mot den exakta linjära lösningen vid t = 1 var 1,50 × 10⁻⁸ avrundat uppåt i 2-norm. Omnumrering gav identisk lösning vid kontrollen. Maximal absolut skillnad för testade riktningsderivator av energin var under 1,4 × 10⁻¹⁰.
- En separat [NumPy-beräkning](../experiments/reduction/crosscheck.py) i roterande referensram, med antagen antisymmetri och annan lösning av jämviktsekvationen, följde frö 240100 till t = 50 för R, Dₑ och D₀. Största absoluta avvikelsen per plats i intensitet var under 1,21 × 10⁻⁹. Alla långtidsklassificeringar kontrollerades också direkt från råa intensiteter med en andra metod för att summera fönster.

## Reproducera

[Kontrollera](../experiments/reduction/verify.py) sparade resultat från projektroten med Python 3.11 och NumPy. För HTML-testet krävs Playwright för Node och Chromium. Källorna finns i [experiments/reduction](../experiments/reduction/). Versionsuppgifter, 32 startfaser per frö, kontroller, sammanställning och mätvärden per frö finns i repot. CSV-filen använder sub = antal steg per halv tidsenhet, sign = −1 för motfas och +1 för lika fas. För en bana som aldrig når 50 % anges start och slut som noll.

```text
python experiments/reduction/verify.py
node experiments/reduction/check-report.cjs
```

För en ny körning används även psutil och en C++17-kompilator. Från projektroten i en x64-utvecklarterminal för Visual Studio körs följande. Under Linux ersätts första raden med `c++ -O3 -std=c++17 -fPIC -shared experiments/reduction/kernel.cpp -o experiments/reduction/kernel.so`.

```text
cl /std:c++17 /O2 /fp:precise /EHsc /LD experiments/reduction/kernel.cpp /Fe:experiments/reduction/kernel.dll
python experiments/reduction/run.py 50 100
python experiments/reduction/analyse.py
python experiments/reduction/verify.py
python experiments/reduction/crosscheck.py
python experiments/reduction/build.py
node experiments/reduction/check-report.cjs
```

Körningen återskapar fullständiga startvektorer och de 32 platsintensiteterna vid alla prov i den lokala katalogen `experiments/reduction/raw` (cirka 200 MiB). Dessa stora råfiler och maskinberoende binärer ligger utanför Git. En omkörning skriver om de genererade rapportfilerna. Håll originalresultaten tillgängliga för jämförelse. Om ett nytt numeriskt test kräver 0,0025, kör även `run.py 200` och ange `50 100 200` till analysen. De arkiverade kontrollskripten och figuren avser den här körningen vid 50 och 100.

## Nästa fråga

Kan en liten knuff ge ett reproducerbart rörelsesvar även utan eget kantminne? En rättvis jämförelse skulle utgå från samma redan bildade våg i R och Dₑ, med Dₑ initialiserad i jämvikt just när testet börjar. Jämför lika stora motsatta fasimpulser och ett ostört förlopp. Följ både nettoström och form. Då behöver inte olika sannolikhet för paketbildning förväxlas med olika respons på en knuff.
