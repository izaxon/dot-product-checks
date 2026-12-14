# Svarar alla vågpaket lika i ett likformigt fält?

Nästan. Spridningen sjönk från 3,85 till **1,42 procent** för de sju paketen från [försök 18](energy-center.md). I en ny grupp med 23 paket blev den **1,50 procent**. Den återstående skillnaden går att räkna ut direkt från vågen och nätet innan vi slår på fältet.

## Samma påverkan på varje kant

I förra försöket växlade testfältet riktning runt ringen. Vågens utbredning avgjorde hur mycket av fältet den kände av. Vi försökte då kompensera för detta i efterhand.

Nu ändrar vi fasen på varje riktad länk med samma hastighet F, även på länken som sluter ringen. Varje steg medurs ger fasfaktorn exp(iFt) och varje steg moturs dess komplexkonjugat. Den totala fasen runt ringen ändras alltså med 32Ft. En vanlig periodisk potential skulle behöva ta igen sin lutning någonstans. Fasändringen gör att vi kan ge alla länkar samma drivning.

Vi gör två körningar från exakt samma tillstånd med +F och −F. Startresponsen D är skillnaden mellan startaccelerationerna delad med 2F. Vi följer vågens intensitetsflöde runt hela ringen. Nätet får fortsätta att röra sig och påverkas av vågen. Här studerar vi ett pålagt fält, inte fritt fall under en annan vågs inverkan.

| Grupp | Antal | Medelvärde av D | Relativ spridning |
|---|---:|---:|---:|
| Tidigare paket | 7 | 1,9060 | 1,423 % |
| Nya paket | 23 | 1,9001 | 1,495 % |
| Alla | 30 | 1,9015 | 1,484 % |
| Alla med nollställt nettoflöde | 30 | 1,9016 | 1,484 % |

Spridningen är gruppens standardavvikelse delad med medelvärdet. De två grupperna ligger nära varandra. Den enskilda responsen varierar från 1,8232 till 1,9491. Siffrorna gäller paket som klarat vårt urval, i ett enda slags nät.

## En skalärprodukt ger två mätbara tal

Skriv vågens amplitud på plats j som ett par reella tal (xⱼ, yⱼ). Sätt k till nästa plats medurs. För varje grannpar kan vi räkna ut två saker.

- **Likhet** ges av skalärprodukten xⱼxₖ + yⱼyₖ.
- **Riktat flöde** är proportionellt mot determinanten xⱼyₖ − yⱼxₖ. Den är också en skalärprodukt om man först vrider den första vektorn ett kvarts varv.

Multiplicera båda med kantens vikt wⱼ = 1 − tanh(uⱼ)/2. Summera över kanterna och multiplicera med 2/M där M är vågens totala intensitet. Då ger den första summan D och den andra nettoflödet J. Med komplex notation kan vi skriva dem tillsammans.

**D + iJ = (2/M) Σ wⱼ conj(zⱼ) zₖ**

Varför ger likheten just startresponsen? Om fasen på alla kanter vrids med θ blir flödet för det givna tillståndet

**J(θ) = J cos θ + D sin θ.**

Derivatan vid θ = 0 är D. När θ = ±Ft är tillståndet och dess första tidsderivata identiska vid starten i båda körningarna. Den inre rörelsen tar därför ut sig när vi bildar skillnaden mellan accelerationerna. Kvar blir 2FD. Det gäller även när nätet redan rör sig.

### Kan skillnaderna bero på startrörelsen?

För varje paket valde vi en egen konstant fasförskjutning −arg(D + iJ) före drivningen. Det nollställer nettoflödet och gör den nya responsen lika med √(D² + J²). Lokala strömmar kan finnas kvar. Detta är ett separat ingrepp i länkarna som ändrar den totala fasen runt ringen.

Spridningen för alla 30 ändrades från 1,48435 till 1,48444 procent. **Paketen har olika radie i diagrammet även när de har samma nettoflöde.** Det förklarar varför vi inte får identisk acceleration i det här försöket.

## Vad bestämmer skillnaden?

Utgå från värdet 2 för en jämn våg med samma fas överallt och enhetsvikt på alla länkar. Skriv rⱼ = |zⱼ| och δ som fasskillnaden från j till k. Då är D exakt 2 − A − B − C.

| Term | Uttryck summerat över grannpar och delat med M | Medelvärde för 30 paket |
|---|---|---:|
| A, olika amplitud | Σ (rⱼ − rₖ)² | 0,05744 |
| B, olika fas | Σ 2rⱼrₖ (1 − cos δ) | 0,02781 |
| C, deformerade länkar | Σ tanh(uⱼ) rⱼrₖ cos δ | 0,01324 |

A och B är aldrig negativa. C kan ha båda tecknen. Uppdelningen förklarar avståndet till 2. Den fördelar inte variationen mellan paket i tre oberoende orsaker, eftersom termerna samvarierar.

## Vad händer efter starten?

Vi integrerar nettoflödet över tid och tar halva skillnaden mellan fältriktningarna för att få ΔX. Då kan vågen passera ringskarven utan att dess uppmätta transport hoppar. Vid tiden 3 är spridningen i förflyttning 1,76 procent. Vid tiden 10 är den 2,23 procent. I båda fallen ingår samtliga 30 paket.

Efter tre tidsenheter har 22 paket behållit minst halva intensiteten inom ett rörligt fönster på sju platser vid varje mätning i båda fältriktningarna. Efter tio återstår 15 enligt samma kriterium. När paketen börjar spridas mäter vi fortfarande transport, men tolkningen som en sammanhållen partikels rörelse blir svagare.

Ett nästa test är att välja paket med samma D och J men olika inre struktur. Om deras rörelser skiljer sig efter starten kan vi mäta hur länge de två talen räcker för att förutsäga transporten.

## Kontroller och reproduktion

Vi använder samma nät och urval som i [försök 17](free-fall.md). Förutom de tidigare sju paketen bildar vi 256 nya starter med slumptalen 464–719. Vid varje halv tidsenhet från 280 till 300 måste minst hälften av intensiteten ligga inom sju sammanhängande platser. Beloppet av intensitetens första cirkulära moment ska vara minst 0,35 vid 300. Samma 23 nya starter klarar gränserna med båda tidsstegen.

Vi använder RK4 med 48 respektive 96 steg per halv tidsenhet, F = 0,015 och F/2. Vi mäter accelerationen genom att ta centrerade tidsdifferenser av flödet med steg 0,0002 och 0,0001 och extrapolera. Skillnaden mot skalärprodukten är under 10⁻⁹. Att halvera tidssteget för hela förloppet ändrar D med mindre än 10⁻⁶. Vi mäter också transporten vid var fjärdedels tidsenhet till tiden 10.

Eftersom fältet tillför arbete kontrollerar vi energiförändringen mot F gånger integralen av den totala strömmen med rätt tecken för varje körning. Felet är under 10⁻¹⁰ i den finare körningen. Vi verifierar också lokal intensitetsbalans och en alternativ formulering där all länkfas ligger vid ringskarven och en linjär potential verkar på platserna.

Kör från projektets rot med Python 3.11, NumPy, matplotlib, mistune 3 och Node. De fyra sista kommandona räcker med lagrade mätningar.

```
$d = 'experiments/uniform_field'
$tmp = New-Item -ItemType Directory -Path (Join-Path $env:TEMP (New-Guid).ToString())
foreach ($s in 48,96) {
    foreach ($n in 400,464,528,592,656) { python "$d/form.py" $s $n $tmp.FullName }
    python "$d/run.py" $s $tmp.FullName
}
python "$d/check.py"
python "$d/figure.py"
python "$d/build.py"
node "$d/check-report.cjs"
```
