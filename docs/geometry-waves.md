# Kan geometrin bära en signal?

Ja, när angränsande förbindelser får påverka varandra. I simuleringen reagerar ett vågpaket på ett annat även när ingen av vågorna kan passera gränsen mellan dem. I en separat 3D-modell avtar startaccelerationen nära 1/r² under särskilda villkor.

## 1. En puls i ett tomt nät

I [försök 15](interaction.md) kunde varje förbindelse deformeras lokalt. Nu inför vi en fjäder mellan närliggande tvärförbindelser. Om deras deformationer skiljer sig kostar det energi. Vi väljer samma koppling κ = 4 överallt. Den tidigare lokala återställningen har styrkan μ², med μ = 1 som utgångsläge. När μ = 0 får alla tvärförbindelser ändras lika mycket utan att de lokala fjädrarna drar dem tillbaka.

Två kopior av ett nät förbinds med en tvärförbindelse på varje plats. Vi använder motfas mellan kopiorna som tidigare. I de reducerade variablerna är z vågen, q tvärförbindelsens deformation, p dess rörelsevariabel och L nätets positiva graf-Laplacian, alltså summan av skillnaderna mot grannarna.

```
q′ = 2 p
p′ = 2 [g sech²(q) |z|² − μ² q − κ Lq]
```

Här är g = 12. Det nya bidraget till energin är κ/(2g) gånger summan av (qᵢ − qⱼ)² över alla grannpar, varje par räknat en gång. Den gamla q²-termen multipliceras med μ². Den nya termen i p′ följer av energin. Längsgående kanter följer samma lokala lag som tidigare. Inga termer beror på paketens positioner eller deras inbördes avstånd.

Med z = 0 är q″ = −4(μ²I + κ L)q. På en ring ger en sinus med vågtal k då vinkelfrekvensen ω = 2√(μ² + 4κ sin²(k/2)). En smal grupp av närliggande vågtal förväntas förflytta sin energi med hastigheten dω/dk. För μ = 1 blir den största grupphastigheten √17 − 1 ≈ 3,123.

| Vågtal | Beräknad grupphastighet | Uppmätt energihastighet |
|---:|---:|---:|
| 0,400 | 2,439 | 2,440 |
| 0,915 | 3,123 | 3,119 |
| 2,000 | 2,072 | 2,068 |

Vi sänder en Gaussformad puls med breddparameter 14 i en ring med 1 024 platser och mäter energins centrum under 40 tidsenheter. Startvärdet för p väljer riktningen. Ingen våg z finns i detta test. Hastigheterna mäts i platser per tidsenhet. De beror på vågtal och vald kopplingsstyrka. Det är ingen mätning av en universell hastighetsgräns.

## 2. Stäng båda vägarna för vågen

Vi bryter vågens längsgående förbindelser på två motsatta ställen i en ring med 192 platser. A och B hamnar på var sin halva. Fjädrarna mellan tvärförbindelserna får fortfarande passera gränserna. Båda paketen startar i vila med sjupunktsprofilen från försök 15. Alla deformationer och rörelsevariabler börjar på noll.

Vi kör med båda paketen, enbart B och enbart A. Vi jämför B:s intensitet med och utan A i exakt samma nät. Vi mäter den omfördelade andelen som halva summan av absoluta skillnaderna i intensitet över B:s halva. Förflyttningen är förändringen av B:s tyngdpunkt relativt körningen utan A. Positivt betyder närmare A.

| Startavstånd | Utslag i q | Utslag i B | Omfördelat vid t = 20 | Förflyttning vid t = 20 |
|---:|---:|---:|---:|---:|
| 11 | 1,75 | 2,00 | 44,5 % | +0,726 |
| 15 | 2,63 | 2,88 | 12,0 % | −0,426 |
| 19 | 3,63 | 4,13 | 16,3 % | −0,711 |
| 23 | 4,63 | 5,50 | 13,1 % | −0,587 |
| 31 | 7,38 | 8,13 | 10,8 % | −0,536 |
| 39 | 9,38 | 10,63 | 8,6 % | −0,454 |
| 47 | 11,88 | 13,00 | 5,3 % | −0,249 |
| 63 | 17,00 | 18,38 | 0,4 % | −0,009 |

Utslag i q är första mättiden när skillnaden i deformation vid B:s ursprungliga mitt når 0,001 i belopp. Utslag i B använder samma tröskel för summan av absoluta intensitetsskillnader på B:s ursprungliga sju platser. Mätintervallet är 0,125. Tröskel, pulsbredd, båda paketens utbredning och nätets dispersion påverkar dessa tider. Tabellen visar ingen skarp vågfront.

**Kontrollen som avgör saken.** När vi också tar bort de två geometriska kopplingarna över gränserna är B identiskt med och utan A i samtliga åtta fall. Med kopplingen kvar är minst 68 % av B:s intensitet samlad inom sju platser vid alla mättillfällen fram till t = 24. Vågornas separata normer i kvadrat bevaras med fel under 1,1 × 10⁻¹⁰.

Vid avstånd 11 är förflyttningen +0,726 vid tid 20 och −1,279 vid tid 24. Även riktningen kan alltså växla. Om vi tar bort återställningen (μ = 0) i samma dynamiska prov sprids vissa paket kraftigt. Vid avstånd 31 sjunker den största sjufönsterandelen till omkring 24 % vid körningens slut. Tabellen gäller μ = 1.

## 3. Vilken avståndslag följer av nätet?

Här byter vi till ett förberett jämviktsfält. Vi löser först (μ²I + κL)q = s för en statisk enhetskälla i mitten av ett regelbundet nät. Yttergränsen hålls vid q = 0. Vi mäter skillnaden mellan två grannars q längs en axel, på avstånd r räknat till länkmittpunkten. Ingen funktion av avståndet ingår i uppdateringsregeln.

Vi anpassar sedan storleken på skillnaden till C/rᵅ med minsta kvadrat i logaritmer. Tabellen avser μ = 0 och yttergränsen 1 024 steg från mitten.

| Dimension | Exponent α, r mellan 8 och 32 | Exponent α, r mellan 16 och 64 |
|---|---:|---:|
| 1D | 0,000 | 0,000 |
| 2D | 1,002 | 1,001 |
| 3D | 2,009 | 2,002 |

Förklaringen finns i den lokala lagen. När μ = 0 tar bidragen från alla inre grannpar ut varandra om vi summerar jämviktsekvationen i ett område runt källan. Samma totala flöde måste då passera varje omslutande yta. I en ungefär isotrop tredimensionell omgivning växer ytan som r². Flödet per ytenhet väntas därför avta som 1/r². På motsvarande sätt växer en cirkels omkrets som r i två dimensioner. Vi har valt dimension och grannskap. Det är fältets lutning som följer denna lag.

När μ = 1 är det lokala återställande bidraget kvar i summan. I 3D ger samma anpassning exponenterna 4,99, 9,98 och 18,76 i intervallen 4–12, 8–32 och 16–64. Att exponenten ändras så mycket visar att en enda potenslag passar dåligt. Fältet avtar snabbt med avståndet.

## 4. Två lika paket som båda deformerar nätet

Vi placerar två lika normerade vågor på var sin sida av mitten i ett tredimensionellt nät. Varje våg ligger från början på fem platser längs en axel med amplituder proportionella mot (1, 3, 4, 3, 1). Vågen får spridas i alla tre riktningar på sin sida efter släppet. Först hålls fördelningarna stilla medan tvärförbindelsernas deformation räknas fram med full återkoppling.

```
(μ² I + κ L) q = g P sech²(q)
```

P är den sammanlagda intensiteten. De längsgående kanterna börjar odeformerade. Vi beräknar högerpaketets acceleration vid släppet och drar ifrån accelerationen för samma paket ensamt. Detta tar bort bidraget från den egna deformationen i ensampaketets körning och kontrollerar för randens påverkan. För reala amplituder v längs axeln är bidraget mot mitten summan av 2 vⱼ vⱼ₊₁ (tanh qⱼ − tanh qⱼ₊₁). Uttrycket fås genom att tidsderivera vågens lokala ström. Vi använder inga positionsberoende krafter.

| Avstånd r | Extra acceleration mot mitten | r² gånger accelerationen |
|---:|---:|---:|
| 8 | 0,005219 | 0,3340 |
| 16 | 0,001232 | 0,3154 |
| 32 | 0,0003052 | 0,3125 |
| 64 | 0,00007623 | 0,3122 |

Vid μ = 0, yttergräns 512 och avstånd 16–64 är exponenten **2,005**. Med tre platser per paket blir den **1,999**. För fem platser och intervallet 8–32 blir den 2,039. Med μ = 1 sjunker accelerationen från 5,61 × 10⁻⁶ vid avstånd 16 till 9,25 × 10⁻¹⁰ vid 32.

Vi testade också en källa på en plats och en mottagare med två platser, båda med återkoppling. Exponenten blev 1,993 i 3D över intervallet 8–32 vid μ = 0 och yttergräns 512. I 1D och 2D påverkas de olinjära mätningarna mer av randvillkoren och mättnaden i tanh. Där gäller tabellen ovan för det linjära fältet.

**Begränsningen är viktig.** I detta prov har geometrin redan anpassats till båda vågorna före släppet. Det ger en startacceleration. Det visar varken att fritt bildade paket kommer att skapa samma fält från ett jämnt nät eller att de följer en sådan kraftlag under hela rörelsen. Den dynamiska signalen och den statiska avståndslagen är två skilda resultat.

## Beräkning och kontroller

- **Dynamik.** Klassisk Runge–Kutta av fjärde ordningen med steg 1/96 och 1/192. I huvudserien ändras den uppmätta förflyttningen som mest med 1,3 × 10⁻⁷ platser när steget halveras. Energins största variation är 3,9 × 10⁻⁹ i den finare körningen. Fördubbling till 384 platser ändrar förflyttningen med mindre än 10⁻⁷ vid det grövre steget. Den tomma pulsen jämförs även med exakt utveckling av varje Fouriermod.
- **Statiskt fält.** I en låda med rand vid ±H använder vi sinusmoder i tvärriktningarna. För varje tvärgående egenvärde λ löses återstående differensekvation med cosh γ = 1 + (λ + μ²/κ)/2. Vid källa i mitten bidrar varje aktiv mod med sinh((H − r)γ)/(2κ sinh γ cosh(Hγ)), viktad med modens kvadrerade värde vid källan. Vid γ = 0 används gränsvärdet. Därför behöver vi bara beräkna de efterfrågade platserna även i stora lådor. I små lådor överensstämmer lösningen med direkt matrisinversion inom 10⁻¹².
- **Frisläppning.** För de lika paketen löser vi det olinjära jämviktsproblemet på de belastade platserna med Newtons metod. I en separat kontroll med 47³ inre platser löser vi i stället ekvationen på hela volymen med en sinustransform och följer vågen direkt i tiden. Vid avstånden 8, 16, 24 och 32 beräknas startaccelerationen från förflyttningen vid t = 0,01 och 0,005, med extrapolering mot noll. Största relativa avvikelse från strömformeln i samma lilla låda är 3,1 × 10⁻⁸. Det är en kontroll av beräkningsmetoden. Den stora lådans hela tidsutveckling har inte simulerats.

## Kör om försöket

Kör från projektets rot med Python 3.11, NumPy 2.4.6 och mistune 3. Bilden kräver även matplotlib. De sparade resultaten räcker för de tre sista kommandona.

```
$env:OPENBLAS_NUM_THREADS = '1'
$d = 'experiments/geometry_waves'
python "$d/pulse.py"
python "$d/channel.py" 12 192 1 0
python "$d/channel.py" 24 192 1 0
python "$d/channel.py" 12 192 1 1
python "$d/channel.py" 12 384 1 0
python "$d/channel.py" 24 192 0 0
python "$d/range_law.py"
python "$d/receiver.py"
python "$d/twins.py"
python "$d/direct.py"
python "$d/figure.py"
python "$d/check.py"
python "$d/build.py"
node "$d/check-report.cjs"
```
