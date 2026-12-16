# 24C · Två paket i ett enda vågfält

16 december 2026 · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/ba9307a1274be055c3ecd096ef06777774f09ea0/docs/coupling-protocol.md) · [Interaktiv HTML att spara och öppna lokalt](https://raw.githubusercontent.com/izaxon/dot-product-checks/research/wave-flow/docs/tva-paket.html) · [Mätvärden](../experiments/coupling/sweep.csv) · [Grundhypotes](foundation.md)

**Ja. I dubbelringen ändrade det ena paketets fas transporten vid det andra genom vågens omedelbara återkoppling på nätet.** Vid 90° gick transporten till och med åt olika håll beroende på om kantvikterna fick reagera eller följde en i förväg bestämd bana. En komponent i fassvaret går att utesluta matematiskt för varje linjär utveckling med samma föreskrivna vikter för alla faser.

![Transport i det andra paketets område för 32 faslägen, med tre sätt att bestämma kantvikterna](tva-paket.png)

Vi har visat en mätbar påverkan i en specifik icke-linjär vågmodell. Samma förlopp kan beskrivas som en våg med amplitudberoende kopplingar. Det finns ingen separat kanal i vilken geometrin sänder en signal utan vågen, och vi har inte härlett en universell kraftlag.

## En lokal ändring som inte ger någon knuff

Vi använde samma regel R som i [24A](reduction.md) och [24B](impulse.md). Varje nod har en komplex amplitud, alltså två reella tal. På kanten mellan i och j beräknas vikten direkt ur vågen vid varje delsteg.

```text
s = |zᵢ − zⱼ|²
q cosh² q = 6s
w = 1 − ½ tanh q
i żᵢ = Σⱼ wᵢⱼ (zᵢ − zⱼ)
```

Nätet har två ringar med vardera 96 noder. Ett tvärpar är en plats. Vi tog en stationär profil från [15](interaction.md), behöll sju platser och normaliserade dess kvadrerade norm till ett. Vi lade två sådana profiler i **samma fält**, med centrum vid plats 0 och 12. Båda har motfas mellan ringarna. De två områdena kallas A och B under mätningen. Ingen etikett följer med vågen under utvecklingen. Precis som i 15 är total kvadrerad norm två.

Vi vred hela den vänstra profilen A med samma fas φ på alla dess noder. Eftersom ingen kant berör båda profilerna ändras inga intensiteter, vikter eller energier vid start. I huvudserien är alla startamplituder inom varje profil reella upp till en gemensam fas. Alla kantströmmar börjar därför på noll. Fasen blir mätbar när vågorna breder ut sig.

### Tre fortsättningar från samma start

| Modell | Hur vikterna väljs | Vad som prövas |
|---|---|---|
| R | Varje kant reagerar på den aktuella vågen. | Hela mekanismen utan kantminne. |
| P | Alla kanter följer den levande banan från φ = 0 vid varje delsteg. | Interferens och spridning med samma föreskrivna vikter vid alla faser. |
| Pᵦ | Bara kanter med minst en ändpunkt i B:s sjufönster följer banan från φ = 0. Övriga reagerar direkt. | Vad förändras om vi tar bort just mottagarområdets återkoppling? |

P och Pᵦ är externa kontroller. R har ingen regel som hänvisar till A, B, deras avstånd eller hur de ska röra sig.

## Vad såg vi vid den andra koncentrationen?

Y är integralen från start till tid T av intensitetsströmmen 2w Im(zᵢ* zⱼ), summerad över de sex inre länkarna längs vardera ringen i B:s fasta sjufönster. Vi använder varken en rörlig topp eller en varierande nämnare. Positivt tecken anger transport bort från A längs den kortare vägen. Y har enheten intensitet gånger nätsteg. Intensitet kan passera fönstrets gränser. Därför är Y inget exakt avstånd.

| Fas hos A | Y i R | Y i P | Y i Pᵦ | Första moment i B, R |
|---:|---:|---:|---:|---:|
| 0° | −0,113852 | −0,113852 | −0,113852 | −0,114112 |
| 90° | **+0,055333** | **−0,044859** | **−0,012522** | +0,082427 |
| 180° | +0,084649 | +0,095033 | +0,120814 | +0,045200 |
| 270° | −0,053081 | +0,026040 | +0,054066 | −0,142900 |

Huvudfallet är avstånd 12 och T = 10. Vid 90° vänder tecknet även när endast återkopplingen vid B tas bort. Under samtliga 32 fasförlopp i R fanns minst 0,925 av ursprungligen 1 enhet kvar i vartdera mätområdet vid varje prov fram till 10. När vi speglade uppställningen och bytte roller på A och B bytte transporten tecken. Största avvikelsen från spegelsymmetri vid det fina steget var under 1,7 × 10⁻¹⁴.

Första momentet är summan av intensitet gånger platsens signerade förskjutning från B. Låt L och U vara integrerad ström in från vänster respektive ut åt höger. Lokal kontinuitet ger ΔM = L − U för fönstrets intensitet och Δmoment = Y − 3(L + U). Båda identiteterna kontrollerades. Tabellen visar varför ström och förskjutning inte är utbytbara.

## Ett test som vanlig linjär interferens måste klara

Med givna vikter som är lika för alla φ och en start av formen b + exp(iφ) a gäller superposition. Lösningen kan skrivas u(t) + exp(iφ) v(t). När en amplitud multipliceras med en annan amplituds komplexkonjugat uppstår bara konstanta termer och termer med exp(±iφ). Integrering i tid ändrar inte den egenskapen. Alltså måste

```text
Y(φ) = c₀ + c₁ cos φ + s₁ sin φ.
```

Detta gäller även om de förutbestämda vikterna ändras med tiden. En andra harmonisk komponent, två svängningar per fasvarv, är förbjuden. Beviset kräver att observationen är kvadratisk med fasta mätkoefficienter. Det gäller till exempel inte en kurva över läget för den högsta toppen.

Vi mätte amplituderna Hₙ = 2 |medel av Y(φ) exp(−inφ)| för 32 jämnt fördelade faser.

| Modell | H₁ | H₂ |
|---|---:|---:|
| R | 0,113270 | **0,00912967** |
| P | 0,110295 | 1,54 × 10⁻¹⁵ |
| Pᵦ | 0,121265 | 0,00890223 |

H₂ i R är ungefär 8,1 % av H₁. Pᵦ har också en tydlig H₂. En högre harmonisk kan alltså uppstå utanför B och nå B genom vågen. Den lokaliserar inte ensam orsaken till just mottagarområdet. Därför behövs även jämförelsen av de fullständiga kurvorna R och Pᵦ. Deras största skillnad är 0,10797.

### Fyra mätningar räcker för att avslöja en avvikelse

En enkel efterkontroll är att räkna

```text
K = [Y(0°) + Y(180°) − Y(90°) − Y(270°)] / 4.
```

För den linjära faslagen måste K vara noll. För R i tabellen är K = −0,007864. Fyra är minsta antalet olika faslägen för att kunna förkasta en sådan kurva när alla tre koefficienterna är okända och enbart dessa funktionsvärden finns. Genom tre olika punkter på enhetscirkeln kan vi alltid anpassa c₀ + c₁ x + s₁ y eftersom punkterna inte ligger på en rät linje. Ett nollvärde för K bekräftar däremot inte linearitet. Vissa harmoniska komponenter tar ut varandra eller missas med fyra prov. K är därför inte samma storhet som H₂.

## Beslut enligt protokollet

| Villkor vid T = 10 | Gräns | Utfall vid steg 0,0025 |
|---|---:|---:|
| H₂ i R | ≥ 0,00001 | 0,00912967 |
| Största skillnaden mellan R och P | ≥ 0,001 | 0,101061 |
| Lägsta intensitet i något av de två fönstren | ≥ 0,50 | 0,925465 |
| H₂ i P | < 10⁻⁹ | 1,54 × 10⁻¹⁵ |
| Skillnad mot P vid φ = 0 | < 10⁻⁹ | 0 |
| Fasberoende i B när båda vägarna är avskurna | < 10⁻⁹ | 0 |

**Huvudtestet klarades vid båda tidsstegen.** När nätet bryts kan B fortfarande påverkas av närliggande ändar. Då är Y omkring −0,25152 för alla faser. Det som försvann helt var beroendet av vad som gjordes i A.

### Avstånd, tid och form spelar roll

| Avstånd | Startbredd | H₂ i R | Största skillnad R mot P | Y vid 0° | Y vid 180° |
|---:|---:|---:|---:|---:|---:|
| 10 | 7 | 0,082981 | 0,55290 | −0,56331 | +0,35945 |
| 12 | 7 | 0,009130 | 0,10106 | −0,11385 | +0,08465 |
| 16 | 7 | 0,000574 | 0,04774 | −0,01480 | +0,01538 |
| 20 | 7 | 0,000209 | 0,02025 | +0,00263 | −0,00067 |
| 24 | 7 | 0,000116 | 0,00332 | −0,00001 | +0,00004 |
| 12 | 11 | 0,003308 | 0,14980 | −0,09084 | +0,08268 |

Alla rader avser samma mättid. Vid avstånd 20 byter både 0° och 180° tecken jämfört med avstånd 12. Även vid avstånd 12 växlar tecknet för 0° mellan tid 3 och 10. Vid tid 20 är H₂ där 0,04856 och Y vid 0° är −0,50995. För bredare startprofil sjunker H₂ medan största skillnaden mellan R och P växer. Det finns alltså inget stöd här för en enkel regel som alltid ger attraktion vid lika fas eller en universell avståndslag. [Den interaktiva figuren](tva-paket.html) visar alla sex fall vid 81 tidpunkter.

### Efteranalys med andra profiler

Vi använde också de 31 självbildade vågpaketen från [24B](impulse.md). Vi tog ut varje starkaste sjufönster, vred mittplatsens fas till noll, normerade om och kombinerade varje profil med nästa i fröordning, inklusive sista med första. Därmed får vi 31 par med andra former. De är inte statistiskt oberoende. De är beskurna och återplacerade, så detta är ännu inte ett test av två fritt uppkomna paket som möts utan ingrepp.

Vi använde fyra faser, avstånd 12 och tid 10. Alla 31 par gav |K| över 0,001 i R, med median 0,00917. I P var det största värdet under 4,14 × 10⁻¹⁵. I 30 av 31 par höll båda områdena minst 0,50 genom alla fyra förloppen. För paret 240234 och 240235 sjönk det lägsta värdet till 0,398. Dessa profiler har interna fasvariationer och kan bära ström redan från början, men en gemensam rotation av A ändrar inte startströmmen. Resultatet är en känslighetskontroll utanför det låsta huvudtestet.

## Numerik och reproduktion

[Beräkningskod](../experiments/coupling/) · [Sammanställning](../experiments/coupling/summary.json) · [Fasprov](../experiments/coupling/sweep.csv) · [Alternativa profiler](../experiments/coupling/variants.csv) · [Tidsserier](../experiments/coupling/curves.npz)

- 544 fasfall inklusive två tidssteg, spegling, snitt och tätare provtagning. Fina huvudserien rymmer 64 faser. Dess jämna index ger de ursprungliga 32. Maxskillnaden R mot P på det tätare nätet är 0,101186. H₂ i R ändrades relativt med cirka 1,1 × 10⁻¹³ när antalet faser dubblerades. Ett ändligt fasgitter kan blanda högre harmoniska komponenter. Den linjära nollförutsägelsen gäller exakt även på detta gitter.
- Klassisk RK4 med steg 0,005 och 0,0025. H₂ i R och största skillnaden mot P ändrades relativt med mindre än 9 × 10⁻⁹. I hela protokollserien var absolut normdrift under 6,6 × 10⁻¹⁰ och energidrift för slutna förlopp under 7,3 × 10⁻¹⁰. Den bevarade energin summerar w s + q²/24 över kanterna. P och Pᵦ har externt styrda vikter.
- En separat NumPy-beräkning i det antisymmetriska delrummet med en annan lösning av jämviktsekvationen kontrollerade de fyra kvartsvärdena. Största skillnaden mot den fina 192-nodsberäkningen var 5,41 × 10⁻¹¹.
- Maskinmiljön var Python 3.11.9, NumPy 2.4.6 och MSVC på Windows. CSV-fältet sub anger steg per kvarts tidsenhet, fasen är 2πk/count. Y, vänster och höger randintegral, lokalt moment och intensiteter i tabellen gäller tid 10 utom kolumner med 20 i namnet. I curves.npz är indexordningen fas, provtid och modell (R, P, Pᵦ).

Kör följande från projektroten. De två första kommandona kräver bara NumPy och arkiverade mätvärden. För visningstestet används Playwright för Node och Chromium.

```text
python experiments/coupling/verify.py
python experiments/coupling/crosscheck.py
python experiments/coupling/build.py
node experiments/coupling/check-report.cjs
```

För att simulera igen, kör från en x64-utvecklarterminal för Visual Studio. Under Linux ersätts första raden med `c++ -O3 -std=c++17 -fPIC -shared experiments/coupling/pair.cpp -o experiments/coupling/pair.so`. Integratorn använder rotlösaren i 24A. De sparade kärnorna i cores.csv gör att 24B inte behöver köras om.

```text
cl /std:c++17 /O2 /fp:precise /EHsc /LD experiments/coupling/pair.cpp /Fe:experiments/coupling/pair.dll
python experiments/coupling/run.py
python experiments/coupling/analyse.py
python experiments/coupling/variants.py
python experiments/coupling/verify.py
```

Fulla arbetsarrayer och kompilerade bibliotek ligger lokalt utanför Git. En omkörning uppdaterar rapportdata.

## Nästa fråga

Kan två koncentrationer uppstå i samma våg och sedan påverka varandra utan att vi klipper ut och placerar dem? Det svåra blir att variera deras relativa fas utan att samtidigt lägga in en annan startström i övergången. Ett första test bör därför mäta den oavsiktliga energi- och strömändringen vid båda gränserna och använda en matchad kontroll.
