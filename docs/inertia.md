# Hur mycket av knuffen följer med vågen?

Vi ger två kopior av samma vågpaket små knuffar åt motsatta håll. I alla 29 testfallen ger ett nät som reagerar på knuffen större förskjutningssvar efter tio tidsenheter än både ett fryst nät och ett nät som spelar upp sin ostörda rörelse. Den första hastighetsändringen är däremot identisk i alla tre fallen.

## Tre sätt att låta samma våg fortsätta

Vi använder samma två ringar med 32 platser och 64 noder som i [försök 13](particles.md). Vågen bildar själv paketen. Varje plats har två noder och en tvärförbindelse. Alla kanter har vikten w = 1 − ½ tanh q. Dynamiken är oförändrad fram till t = 300.

- **Återkoppling.** Förbindelserna följer den knuffade vågen. Vågen reagerar i sin tur på de förändrade vikterna.
- **Uppspelning.** Förbindelserna följer exakt den bana de skulle ha haft utan knuffen. De rör sig fortfarande, men rörelsen påverkas inte av knuffen. En ostörd kopia beräknas vid varje delsteg.
- **Fryst.** Alla vikter behåller det värde de hade vid knuffen.

I samtliga fall ändrar vi bara fasen på vågen när vi ger knuffen. Fördelningen av intensitet är då exakt densamma. Vi ger ingen ytterligare knuff. Både uppspelning och frysning är externa ingrepp i nätets dynamik.

## Hur långt skiljs kopiorna åt?

Vi mäter paketets centrum X runt ringen. Vid varje tid T efter knuffen jämför vi positionerna X₊ och X₋. Ett positivt tecken betyder att pluskopian ligger längre fram i den riktning som dess knuff pekade. Båda kan samtidigt ha färdats åt samma håll. Ett negativt tecken betyder att ordningen mellan kopiorna har vänts.

| Tid efter knuff | Återkoppling | Uppspelning | Fryst |
|---:|---:|---:|---:|
| 1 | +0,080 | +0,080 | +0,080 |
| 5 | +0,370 | +0,188 | +0,246 |
| 10 | **+0,692** | **−0,173** | **+0,123** |
| 20 | +1,201 | −0,019 | −0,052 |

Värdena är medianer av den teckenbestämda skillnaden X₊ − X₋ i antal platser vid knuffstyrkan h = 0,01. Den första raden är avrundad. Efter tio tidsenheter var skillnaden positiv i 29 av 29 fall med återkoppling, 8 av 29 med uppspelning och 21 av 29 med fryst nät. I 26 fall hade båda kopiorna i alla tre varianterna hela tiden minst halva intensiteten inom sju platser fram till dess, mätt varje kvarts tidsenhet. Alla 29 fall ingår i jämförelsen.

## Vad skulle massa betyda här?

Det går att definiera ett **ögonblickligt tröghetsmått** för en vald position och ett bestämt sätt att ge en knuff. Vi frågar hur mycket centrumets hastighet ändras per enhet fasimpuls. Inversen av det svaret kallar vi m₀ när svaret är positivt.

I de 29 fallen är medianen för m₀ **0,242** och intervallet **0,093–0,454** i modellens enheter. Man får samma m₀ om man fryser nätet vid knuffen. Den omedelbara effekten följer redan av vågens tillstånd och de befintliga vikterna. Den visar i sig inte att geometrin skapar massa.

Om hela paketet uppförde sig som en fri kropp med detta konstanta tröghetsmått skulle kopiorna fortsätta skiljas åt med sin ursprungliga relativa hastighet. Efter tio tidsenheter är medianen av den faktiska förskjutningen delad med denna prognos 85 % med återkoppling, −21 % vid uppspelning och 17 % med fryst nät. En ensam konstant beskriver alltså inte förloppet.

### Härledning och kontroll

Sätt a = 2π/32. Pⱼ är intensiteten i nodparet j och zⱼ är den reducerade amplituden med |zⱼ|² = Pⱼ. Vinkeln följs kontinuerligt över varvgränser. Vid knuffen använder vi

```
C = Σ Pⱼ exp(i a j) = r exp(i φ)
X = arg(C)/a
fⱼ = ∂X/∂Pⱼ = sin(a j − φ)/(a r)
zⱼ(h) = zⱼ exp(i h fⱼ)
```

Här är f beräknad precis före knuffen. Denna fasprofil är periodisk och undviker ett konstgjort hopp vid ringens skarv. Den är vald så att den kopplar till just centrumkoordinaten X. Vi betraktar inte h som en oberoende mätning av mekanisk rörelsemängd.

För en kant j till j+1 längs en ring, skriv Δfⱼ = fⱼ₊₁ − fⱼ. Kantströmmen är Jⱼ = 2wⱼ Im(zⱼ* zⱼ₊₁), med stjärna för komplexkonjugering. Bevarandet av lokal intensitet ger P′ⱼ = Jⱼ₋₁ − Jⱼ och därmed X′ = Σ Δfⱼ Jⱼ vid knuffen. Derivera en gång i h. Samma uttryck fås genom att derivera energin H två gånger eftersom fasen bara ändrar skillnaderna längs ringarna.

```
D = ∂X′/∂h vid h = 0
  = ∂²H/∂h² vid h = 0
  = 2 Σ wⱼ Re(zⱼ* zⱼ₊₁) (Δfⱼ)²
m₀ = 1/D
```

Detta är en lokal identitet i modellen. Varken framtida kantförändringar eller kantens hastighet ingår i D. Varje positivt D ger en positiv kvadratisk energikostnad när man tar medelvärdet över motsatta knuffar. En enskild knuff kan sänka energin för ett paket som redan rör sig. D behöver inte vara positiv för godtyckliga vågor.

För en ändlig tid mäter vi S(T) = (X₊ − X₋)/(2hT). När både T och h går mot noll blir S lika med D. Ett negativt S efter en tid räcker inte för att dra slutsatsen att massan är negativ.

## Vad händer om nätet reagerar lite i taget?

Som uppföljning låter vi en andel α av vågens påverkan på varje kant komma från den knuffade kopian och resten från den ostörda. I ekvationen för p′ ersätter vi |Dψ|² med (1 − α)|Dψ₀|² + α|Dψₕ|², där D här är nätets differensoperator. Varje kant behåller sin egen återställande kraft och sin lokala faktor sech² q. Det är ett styrt test av återkoppling, inte en ny bevarandelag.

Vi kontrollerar även transporten med ett andra mått. Vi summerar kantströmmarna längs ringarna och integrerar över tiden separat för plus- och minuskopian. Det ger en förskjutning för hela fördelningen, inklusive den utspridda delen. Den kräver varken en vald topp eller någon vinkel för centrum.

| Andel återkoppling | Skillnad mellan centrum | Skillnad i integrerat flöde |
|---:|---:|---:|
| 0 % | −0,173 | −0,100 |
| 25 % | −0,084 | −0,063 |
| 50 % | +0,075 | +0,014 |
| 75 % | +0,331 | +0,142 |
| 100 % | +0,692 | +0,358 |

Vid T = 10 ökade båda måtten vid varje steg i samtliga 29 fall. Tabellen visar medianer. Omslaget mellan 25 och 50 procent gäller medianerna vid just denna tid. Det ger ingen universell tröskel.

**En viktig motkontroll.** Jag testade också att blanda hela kantaccelerationen med den ostörda kopians acceleration. Då påverkas även hur starkt skillnaden i deformation återställs. Vid 25 procent blev medianen för centrumskillnaden redan +0,638. För vart och ett av de två måtten var ökningen genom alla steg strikt i bara 13 av 29 fall. De båda sätten att ändra återkopplingen har samma ändpunkter och olika mellanlägen.

## Urval, fel och begränsningar

Det första försöket i response.py använde pilotfallet och tolv tidigare fall som vi redan visste höll ihop från t = 300 till 400 i ostörd form. Det var utforskande. Två olika fasprofiler gav olika stora svar. För att undvika att välja efter framtida beteende används helt nya starter i huvudtestet, med en fasprofil som är normaliserad till centrumets derivata. Samtliga siffror i tabellerna avser huvudtestets paket.

- **Urval före knuffen.** Frön 300–363 med samma motfas, brus 0,01 och koppling g = 12 som i försök 13. Vid varje halv tidsenhet från t = 280 till 300 måste minst hälften av intensiteten finnas inom något sjufönster. Dessutom krävs r ≥ 0,35 vid t = 300. Det gav 29 av 64 vid båda tidsstegen. Inga fall gallrades efter knuffen.
- **Huvudjämförelse.** T = 10 och h = 0,01. Svaret med återkoppling översteg båda kontrollerna parvis i 29 av 29 fall, även för h = 0,005 och 0,02. Vid h = 0 sammanföll den återkopplade och den uppspelade vågen till maskinprecision. Den ostörda banan förändras alltså inte av hur vi implementerat uppspelningen.
- **Numerik.** Runge–Kutta av fjärde ordningen med steg 0,5/48 och 0,5/96. Vid huvudjämförelsen ändrades centrumskillnaden högst 0,0068 platser när steget halverades. Under de 20 tidsenheterna efter knuffen varierade energin med mindre än 1,6 × 10⁻¹⁰ i de fria och frysta systemen vid det finare steget. Normens kvadrat avvek från ett med mindre än 2,7 × 10⁻¹⁰ i alla tre varianterna. Det uppspelade nätet kan utbyta energi med en yttre styrning.
- **Analytisk kontroll.** Vid h = 0,01 avvek den symmetriska differensen för hastigheten från D med högst 0,011 % och energins andradifferens med högst 0,0055 %. Vi använder den direkta vågekvationen för hastighetskontrollen.
- **Räckvidd.** Allt gäller utvalda paket i samma ändliga nät och samma familj av starter. Centrum kan påverkas av utspridd intensitet. Varken ett konstant massvärde, en fri partikel eller en kraft mellan två paket har identifierats.

## Kör om försöket

Kör i projektets rot med Python 3.11, NumPy 2.4.6 och mistune 3. Förstudien läser survey.json från experiment 13. Huvudtestet genererar sina egna starter. gain.py med argumentet drive blandar vågarnas påverkan. Utan det argumentet blandas hela accelerationen.

```
$env:OPENBLAS_NUM_THREADS = '1'
foreach ($s in 48,96) {
    python experiments/inertia/response.py $s
    python experiments/inertia/replay.py $s
    python experiments/inertia/gain.py $s
    python experiments/inertia/gain.py $s drive
}
python experiments/inertia/check.py
python experiments/inertia/build.py
node experiments/inertia/check-report.cjs
```

Nästa kontroll är att ge en svag kraft under en längre tid och sedan ta bort den. Om ett enda tröghetsmått ska beskriva paketet bör det kunna förutsäga rörelsen även när kraftens varaktighet ändras.
