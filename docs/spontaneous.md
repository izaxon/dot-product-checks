# 24D · Kan två spontana vågpaket påverka varandra?

16 december 2026 · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/692c034d865f747226079001ef011825c2869631/docs/24d-protocol.md) · [Interaktiv HTML att spara och öppna lokalt](https://raw.githubusercontent.com/izaxon/dot-product-checks/research/wave-flow/docs/spontana-par.html) · [Grundhypotes](foundation.md)

**Ja, i den här modellen kan en liten lokal ändring i vartdera paketet ändra transporten vid det andra.** Av 128 starter gav 48 två koncentrationer enligt vårt förhandskrav. I 31 av dessa par fick vi utslag åt båda håll. Vi testade hela det fält där paret bildades, med bakgrundsvågen kvar.

![Frö 240401 från jämn intensitet till två koncentrationer. Under bilden visas tiderna till uppmätt svar för tre avstånd.](spontana-par.png)

## Vad som faktiskt uppstod

I [24C](coupling.md) valde vi var två färdiga paket skulle ligga. Här startade alla 128 noder med intensiteten 1/64. Bara fasen varierade lite längs ringen. De två raderna hade motsatt tecken, en förberedd symmetri som består under utvecklingen. Den helt jämna kontrollen utan fasbrus förblev jämn längs ringen.

Varje plats är ett tvärpar på en periodisk stege med 64 steg. Vi använder den momentana lagen i [24A](reduction.md). För en kant mellan noderna i och j gäller

```text
s = |zᵢ − zⱼ|²
q cosh² q = 6s
w = 1 − ½ tanh q
i żᵢ = Σⱼ wᵢⱼ (zᵢ − zⱼ)
```

Nätet och kopplingslagen är givna. Paketen har inga egna variabler. Vi detekterar dem genom två fasta fönster på sju platser vardera med centrum minst tolv steg isär. Vartdera ska bära minst 0,50 av fältets totala intensitet 2 vid 41 prov i följd med ett halvt tidssteg mellan proven. Vi valde det första godkända paret i varje förlopp fram till tid 400. Vi klippte aldrig ut, flyttade eller normerade om något.

| Utfall | Antal |
|---|---:|
| Par under minst 20 tidsenheter | 48 av 128 |
| Par under minst 80 tidsenheter någon gång | 1 av 128 |
| Godkänt svar åt båda håll | 31 av 48 |
| Godkänt svar åt ett håll | 2 av 48 |
| Inget godkänt svar | 15 av 48 |

Den längre observationen gäller frö 240517. Där klarade fönstren 40 och 63 det korta kravet vid tid 200,5. Fönstren 2 och 39 klarade det långa vid 359,5. Vi vet inte om det var samma strukturer. Fasta fönster kan tappa ett rörligt paket och kan även fånga nya toppar som avlöser varandra. Mätningen säger något om lokal koncentration under en viss tid. Stabil partikelidentitet är en öppen fråga.

## Ett konkret förlopp

I det första godkända fröet i nummerordning, 240401, låg områdena mitt emot varandra. Vid tid 331 bar A och B 27,1 respektive 32,4 procent av intensiteten. De återstående 40,5 procenten fick fortsätta utvecklas precis som förut. Vi startade båda försöksriktningarna från samma ögonblick.

| Riktning | Tid till träff | Levande D | Återspelat P | Skillnad F |
|---|---:|---:|---:|---:|
| 7 → 39 | 11,75 | −1,014 | +1,014 | −2,028 |
| 39 → 7 | 12,00 | −5,095 | −1,889 | −3,206 |

Värdena i de tre sista kolumnerna är i enheter om 10⁻⁵. I den första riktningen bytte svaret tecken när kantvikterna fick reagera. Tecknet beskriver strömändring längs ringen. Det säger inte om paketen attraherar varandra.

## Så skiljde vi återkoppling från vanlig vågutbredning

Vi ändrade fasen på de fem innersta platserna i sändaren med högst ±0,02 radianer. Ändringen är lika i båda raderna. Varje nod behåller sin intensitet vid ingreppet. De två yttre platserna ligger orörda, så energi och ström på båda gränserna är oförändrade vid starten. Inga kanter vid mottagaren ändras då.

För varje riktning räknade vi ut en fasprofil som till första ordningen bevarar total energi och summerad längsström. Med b = zᵢ* zⱼ och en fasändring δθⱼ − δθᵢ på en längskant fås derivatorna av energin w s + q²/24 och strömmen J = 2w Im b med avseende på fasskillnaden som

```text
dE = J
dJ = 2w Re b + 4w′(s) (Im b)²
w′(s) = −3(1 − tanh² q)² / (1 + 2 q tanh q)
```

Vi summerar kantbidragen till två gradienter på fem platser och väljer en riktning vinkelrät mot båda enligt protokollet. Summan av längsströmmarna matchas vid starten och behöver inte bevaras under rörelsen.

- **R** låter alla vikter följa den förändrade vågen. **P** återspelar den ostörda vågens vikter vid varje delsteg. I P kan en störning fortfarande nå mottagaren och interferera där.
- **Y** är tidsintegralen av strömmen över de sex inre länkarna i vardera raden vid mottagaren. **D** är halva skillnaden mellan Y för positiv och negativ störning i R. **F** är D minus motsvarande halvdifferens i P. F mäter återkopplingens sammanlagda effekt längs hela förloppet.
- Både |D| och |F| ska nå minst 10⁻⁵ vid samma prov. Vid halverad fasändring ska de dubblerade värdena stämma inom 25 %. Båda fönstren måste då ha hållit minst 0,35 genom hela mätningen i referensen och de fyra störda R-förloppen. Vi söker var 0,25 tidsenhet i högst 20.
- **Pᵦ** återspelar enbart kanter som berör mottagaren. Som kompletterande mått nådde |D − Pᵦ| minst 10⁻⁵ i 61 av 96 riktningar under giltig mättid. Detta är en enklare tröskel utan kravet på halverad störning. Att låsa dessa kanter kan även påverka resten av nätet.
- När vi skar av båda vägarna mellan paketen blev samtliga uppmätta halvdifferenser vid mottagaren exakt noll.

### Efterkontroll med matchad energi och ström

Förhandsprovet gav som mest 1,36 × 10⁻⁷ i initial halvdifferens i total energi och 1,62 × 10⁻⁶ i summerad längsström. De enskilda starterna kunde avvika från referensen med upp till 1,94 × 10⁻⁴ respektive 6,82 × 10⁻⁵.

Efter huvudkörningen justerade vi därför fasprofilerna med som mest 7,90 × 10⁻⁶ radianer. Newtonsteg med minsta norm matchade plus och minus mot varandra i båda storheterna inom 10⁻¹⁴. De kan fortfarande avvika gemensamt från den ostörda vågen. **Ingen av de 96 riktningarna ändrade klassificering** när vi upprepade respons- och intensitetskraven med det finare tidssteget. För denna efterkontroll gjordes ingen separat omkörning med grövre steg eller snitt.

## Vad avståndet kan säga

I en efteranalys delade vi in riktningarna i tre grupper. Mediantiden till första godkända träff steg från 4,25 till 7,50 och 10,50 när avståndet ökade från 12–18 till 19–25 och 26–32 steg. Andelen godkända riktningar sjönk samtidigt från 26/28 via 17/24 till 21/44. De två riktningarna per par är beroende.

Alla 32 riktningar utan träff förlorade sitt giltiga mätfönster senast vid tid 11,25. De sena signalerna kan alltså saknas i statistiken. Tröskeltid beror dessutom på signalstyrka. Det går inte att läsa av en bestämd fortplantningshastighet ur medianerna.

## Gränsen för slutsatsen

Det finns en reproducerbar, dubbelriktad känslighet mellan två spontant koncentrerade områden i ett enda fält. Fasändringen kan själv sända ut en våg. Det är fortfarande oklart om två koncentrationer påverkar varandras rörelse på ett sätt som skiljer dem från två vanliga områden i samma våg. Inget i försöket kräver ett oberoende geometriskt minne eller visar en separat kraftlag.

**Förslag till 24E.** Jämför samma mottagare med två möjliga sändare på samma avstånd, ett paket och ett diffust område. Matcha utsänd störning vid sändarfönstrets gränser och bestäm paren innan mottagarens svar mäts. Mät både ström och förskjutning. Då kan vi testa om koncentrationen i sig gör skillnad.

## Reproduktion

[Urval](../experiments/spontaneous/selection.csv) · [Alla riktningar](../experiments/spontaneous/response.csv) · [Matchat test](../experiments/spontaneous/matched.csv) · [Kod och arkiv](../experiments/spontaneous/)

På Windows kördes Python 3.11.9, NumPy 2.4.6 och MSVC med RK4. Steg 0,005 och 0,0025 gav identiskt första urval för samtliga 128 frön. Vid fin upplösning var maximal drift för total intensitet 7,89 × 10⁻¹¹ och för energi 3,10 × 10⁻¹⁰ eller mindre under bildningen. Vid omstart från samma fina tillstånd var största skillnaden i D eller F vid godkänd träff under 2,49 × 10⁻¹². Lokal massbalans och momentbalans stämde inom 3,18 × 10⁻¹⁰ i sonderingarna, inklusive de föreskrivna viktförloppen.

Kör från projektroten för att kontrollera poängsättning och bygga om rapporten från arkivet. Sista raden använder Node med Playwright och Chromium.

```text
python experiments/spontaneous/verify.py
python experiments/spontaneous/build.py
node experiments/spontaneous/check-report.cjs
```

I selection.csv räknas frame och frame80 i halva tidsenheter. −1 innebär utebliven träff och frö 0 är kontrollen. I response.csv är last och hit angivna i tidsenheter. Uteblivna träffar har hit = −1 och saknar mätvärden vid träff. I fine.npz har halvdifferenserna axlarna riktning, fasstorlek (0,02 och 0,01), tid (81 prov) och modell (R, P, Pᵦ). coarse.npz innehåller R och P vid 0,02. audit.npz innehåller bland annat frö och riktning, fältet vid val, fasprofil, löpande intensitetsminimum och snittkontroll. heat.bin är enbart en bildkopia för HTML, med 8 bitar för kvadratroten ur intensitetsandelen. Full precision används i beräkningarna.

För att generera alla förlopp på nytt, kör följande i en x64-utvecklarterminal. Kör därefter de tre kontrollkommandona ovan. Den lokala katalogen raw innehåller mellanresultat. JOBS styr antalet trådar.

```text
cl /std:c++17 /O2 /fp:precise /EHsc /LD experiments/spontaneous/sim.cpp /Fe:experiments/spontaneous/sim.dll
python experiments/spontaneous/form.py
python experiments/spontaneous/select_pairs.py
python experiments/spontaneous/probe.py
python experiments/spontaneous/archive.py
python experiments/spontaneous/matched.py
```

På Linux ersätts kompileringen med `c++ -O3 -std=c++17 -fPIC -shared experiments/spontaneous/sim.cpp -o experiments/spontaneous/sim.so`. Integratorn använder rotlösaren i [24A](../experiments/reduction/kernel.cpp).
