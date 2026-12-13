# När föds ett nytt mönster?

En våg med två källor och ett flöde med tre Fourierpar kan båda hålla en hel linje tom. Vrider vi fasen hos en enda startkomponent släpper de igenom samma relativa andel i början. Längre fram kan flödet byta vilken fas som ger störst utslag.

## Samma början, olika fortsättning

Vi mäter vågens sannolikhet på linjen x = 0 och flödets rörelseenergi i alla Fourierpar med kₓ = 0. Det sistnämnda mäter energi i mönster som är konstanta i x-led. Det är två olika mätningar. För vardera systemet delar vi utfallet vid fas φ med utfallet vid 180° vid samma tid. Kalla kvoten R. Kvoten är definierad när nämnaren är positiv.

| Tid | Vågens R vid 90° | Flödets R vid 90° | Flödets energi vid 90° i % av startenergin | Vid 180° |
|---|---:|---:|---:|---:|
| 0,01 | 0,5 | 0,499999999887 | 0,001452 % | 0,002904 % |
| 0,1 | 0,5 | 0,49999889 | 0,13908 % | 0,27816 % |
| 0,5 | 0,5 | 0,49938 | 2,0786 % | 4,1624 % |
| 1 | 0,5 | 0,49223 | 1,7498 % | 3,5547 % |
| 3 | 0,5 | 1,32092 | 0,006536 % | 0,004948 % |

Den sista raden visar ett omslag. Båda energierna är då små. Att 90° ger 32,1 % mer än 180° på linjen säger inget om en ökning av hela flödets energi. Bland 13 provade faser i steg om 15° gav 105° högst energi på linjen vid t = 3. Det är ett stickprov. Det exakta maximumet mellan mätpunkterna är okänt.

## Varför kan en hel linje vara tom?

**Våg.** Vi använder det fria tvådimensionella heltalsgittret. Tidsderivatan i en cell är i gånger summan av dess fyra grannars amplituder. Två pulser placeras i (−1,0) och (1,0) med amplituderna 1/√2 och −exp(iφ)/√2. Vid φ = 0 är fältet udda vid spegling i x. Bidragen på mittlinjen tar ut varandra vid alla tider. Genom linearitet och spegelsymmetri är amplituden på varje punkt längs linjen proportionell mot 1−exp(iφ). Därmed är R = sin²(φ/2) exakt när kvoten finns. Här studeras fri spridning, utan den tidigare dubbelspaltens väggar och detektor.

**Flöde.** Vi använder periodiska tvådimensionella Navier–Stokes i virvelform i en ram som följer med medelflödet, utan yttre drivning. Viskositeten är ν = 0,03. Med A = 4/5 och B = 7/20 har de tre initiala Fourierkoefficienterna för virvelstyrkan följande värden. De motsatta vågvektorerna har komplexkonjugerade värden.

| Namn | Vågvektor | Koefficient |
|---|---|---|
| a | (1,0) | −iA |
| b | (1,2) | −iB |
| c | (−1,2) | iB exp(iφ) |

Startenergin är A² + 2B²/5 = 0,689 oavsett fas. Vid φ = 0 är virvelstyrkan udda i x. För speglingen S(x,y) = (−x,y) löser även −ω(S(x,y),t) samma ekvation, eftersom den orienterade arean i den icke-linjära termen byter tecken under spegling och Laplaceoperatorn är spegelsymmetrisk. Entydighet för det släta 2D-flödet bevarar denna symmetri. Alla koefficienter med kₓ = 0 förblir därför noll.

De första två vägarna till (0,2) är −a+b och a+c. Ett oordnat par p,q ger faktorn det(p,q)(1/|q|²−1/|p|²). Deras summa ger exakt

```
dω̂(0,2)/dt vid t=0 = (8/5) AB [1−exp(iφ)].
```

Alltså öppnas linjen genast för varje annan fas modulo 2π, så länge AB ≠ 0. Inom denna familj är det ett nödvändigt och tillräckligt villkor för permanent utsläckning att φ = 0 modulo 2π. En enskild nollställd derivata räcker i allmänhet inte för den slutsatsen.

## Den första avvikelsen

För dessa tre vågvektorer och de angivna faserna får vi när t går mot noll från höger

```
R_flöde(t,φ) = sin²(φ/2)
              − (46924/325125) A² B² sin²(φ) t⁴ + O(t⁵).
```

Med försökets amplituder är koefficienten framför sin²(φ) t⁴ exakt −2299276/203203125, ungefär −0,01131516. Vid 90° och t = 0,05 ger simuleringen (R−0,5)/t⁴ ≈ −0,011213. Serien beskriver början. Den ska inte extrapoleras till t = 3.

### Varifrån kommer fyran?

En term i energin måste ha total vågvektor noll. Skriv hur många gånger varje startvektor ingår, med minustecken för dess motsats. Den heltaliga relationen mellan a, b och c är 2a−b+c = 0 och dess heltalsmultiplar. Ett bidrag med fasfaktor exp(imφ) kräver därför minst 4|m| startfaktorer.

Varje kvadratisk interaktion ökar antalet startfaktorer med ett. En linjär viskös term ökar det med noll. Energin har från början två faktorer. I tidsordning n kan högst n+2 faktorer ingå. Den andra fasharmoniska termen, m = 2, kan därför först uppstå i ordning sex. Vid just den ordningen måste alla interaktioner vara kvadratiska, och produkten av amplituder är A⁴B⁴. Det förklarar varför den första korrigeringen är oberoende av viskositeten.

Efter en förskjutning med π/2 i x är startkoefficienterna A, B, B exp(iφ). Alla utvecklingskoefficienter i potenser av exp(iφ) är reella. Energin är jämn i φ och försvinner vid φ = 0. Fram till ordning fem måste varje energiterm alltså vara proportionell mot 1−cos φ. Energin vid 180° börjar med (8AB/5)² t². När vi delar bort den återstår därför den första möjliga avvikelsen i ordning 6−2 = 4.

Skriptet exact.py räknar ut den återstående konstanten med rationell aritmetik. Det utvecklar amplituderna till grad fem. En tom linje har ingen konstant amplitudterm, så detta ger linjens energi till grad sex. För varje ordning n summeras över alla signerade p+q=k och j från 0 till n.

```
(n+1) ω̂[k,n+1] = −ν |k|² ω̂[k,n]
                  − Σ det(p,q) ω̂[p,j] ω̂[q,n−j] / |p|².
```

Med försökets A,B blir koefficienten för exp(2iφ) t⁶ i energin 1802632384/3175048828125. Tillsammans med sin konjugerade term ger den efter normalisering faktorn −4 gånger denna koefficient delad med (8AB/5)². Ingen anpassning till simulerade värden ingår.

## Från två eller tre tal till en växande mängd

Vi ger simuleringen startkomponenterna och en interaktionsregel. För vågen kan varje cell nå sina fyra grannar. För flödet prövas summor av signerade vågvektorer, vilket också täcker differenser. Tecken och komplexa faser summeras för varje mål innan vi beslutar om det ska ingå. Inget maximalt vågtal, ingen ändlig låda och ingen lista över framtida komponenter matas in i urvalet. Ett heltalsgitter, dynamiken och trösklarna är givna från början.

| Försök | Start | Högst samtidigt | Tillagda | Borttagna | Slut | Största relativa fältfel |
|---|---:|---:|---:|---:|---:|---:|
| Flöde, grundfall | 2 | 85 | 115 | 33 | 84 | 0,00992 % |
| Flöde, tredje frekvens | 3 | 145 | 204 | 66 | 141 | 0,02276 % |
| Flöde, spegling 0° | 3 | 53 | 72 | 29 | 46 | 0,01290 % |
| Flöde, spegling 180° | 3 | 80 | 100 | 29 | 74 | 0,01190 % |
| Flöde, lika våglängd | 2 | 2 | 0 | 0 | 2 | under 10⁻¹² % |
| Våg, spegling 0° | 2 | 566 | 568 | 4 | 566 | 0,08003 % |
| Våg, spegling 180° | 2 | 595 | 597 | 4 | 595 | 0,08180 % |

En flödeskomponent är ett Fourierpar, en vågkomponent är en cell. Antal tillägg inkluderar återbesök. Maximum gäller det urval som tidsintegreras. Tillfälliga kandidater, index och koefficienter tillkommer. Det är ingen mätning av processens minne. I flödets grundfall behöver vi fler samtidiga par än förra försökets fasta 47 vid 0,1 % fel. Här görs urvalet under körning och felet blev lägre. Jämförelsen avgör inte vilken metod som är snabbast.

### Urval och kontroll

1. Varje intervall H = 0,05 beräknas alla bidrag från det aktiva tillståndet. En ny komponent tas med om H gånger derivatans storlek i fältnormen når 10⁻⁵ av initialnormen. För flödet viktas amplituden med 1/|k|. För vågen är vikten ett.
2. Gör en Eulerprognos ett halvt intervall framåt på den utökade mängden. Upprepa testet för att även få med nästa generation. Detta är en prognos. De nya komponenterna startar med amplituden noll i den faktiska integrationen.
3. Bygg tillfälliga kopplingar på urvalet och kör tio Runge–Kutta-steg av ordning fyra, Δt = 0,005. Ta sedan bort komponenter under halva starttröskeln. Deras kvadrerade norm bokförs separat. Bidrag under tröskeln som aldrig aktiveras finns endast med i felet mot referensen.
4. Jämför varje steg inklusive starten, totalt 601 tidpunkter, med oberoende FFT-beräkningar på 96² och 128². Flödesreferensen använder samma tidssteg, 2/3-regeln och ingen gles tröskel. Vågreferensen använder den exakta tidsutvecklingen på ett periodiskt gitter. Skillnaden mellan referensfältens upplösningar var som mest 2,41 × 10⁻¹² relativt. Detta testar rumslig förfining. Det är ingen allmän felgaranti.

Alla nio huvudfall, inklusive två med fasen 0,001 radianer, hade maximalt relativt fältfel under 0,086 %. Fältfelet gäller hastighetens L²-norm för flödet och komplex amplitud i ℓ² för vågen. Bokföringsfelet i energi inklusive viskös värme och borttagna bidrag, eller sannolikhet inklusive borttagna bidrag, var under 8,2 × 10⁻¹¹ relativt startvärdet. Ordinarie fältfel mäts utan återläggning. Utan den extra prognosen steg vågfelet vid 180° från 0,0818 % till 0,666 %. I kontrollförsöket med lika långa, icke-parallella vågvektorer blir faktorn 1/|q|²−1/|p|² noll. Inga nya par ska då skapas.

## När en viktig signal försvinner

Vid φ = 10⁻⁵ radianer blev den beräknade linjesignalen exakt noll i båda systemen med både ordinarie och tio gånger lägre tröskel. Referensen visade en svag signal. Vi utnyttjade att linjen är tom när φ = 0 och uppskattade dess komplexa amplitud genom två nya simuleringar med fas ±0,05 och tröskel 10⁻⁶.

```
U(φ) ≈ φ [U(+0,05) − U(−0,05)] / 0,10
```

| Linjens toppvärde över 601 tidpunkter | Referens | Två extra körningar | Relativt toppfel |
|---|---:|---:|---:|
| Flödets energi | 8,68150 × 10⁻¹³ | 8,67499 × 10⁻¹³ | 0,0750 % |
| Vågens sannolikhet | 1,69283 × 10⁻¹¹ | 1,69142 × 10⁻¹¹ | 0,0833 % |

Vi subtraherar amplituder innan vi kvadrerar. Metoden kostar två körningar och använder en känd symmetri. Att spara energi med hög precision garanterar alltså inte att ett specifikt svagt mönster överlever ett adaptivt urval.

## Reproducera

Python 3.11 med NumPy 2.4.6 användes. Packa upp och kör från rotkatalogen. Skripten skriver om motsvarande JSON-filer i experiments/birth.

```
python experiments/birth/exact.py
python experiments/birth/audit.py
python experiments/birth/phase.py
python experiments/birth/check.py
python experiments/birth/weak.py
```

I results.json är online huvudmetoden, one hoppar över den andra prognosen, keep stänger av borttagning och tight använder tröskeln 10⁻⁶. Kolumnen points i huvudmetoden innehåller koordinater och logaritmen i bas tio av den normaliserade amplitudens storlek. Phase.json innehåller ett separat fassvep på 64² med steg 0,01. Validation.json kontrollerar 90°, 105° och 180° med 96² och steg 0,005. Weak.json gäller den särskilda signalmätningen. Diagrammen visar sparade resultat. Faser i koden anges i radianer utom i fassvepets lista över grader.

## Bakgrund och avgränsning

[Projektet på GitHub](https://github.com/izaxon/dot-product-checks/) gav startpunkten. [Schaeffer m.fl.](https://arxiv.org/abs/1212.4132) behandlar gles dynamik med tröskling och [Worthington m.fl.](https://arxiv.org/abs/1505.01667) beskriver Fourierstrukturen i tvådimensionell Eulerströmning. Udda virvelsymmetri används också i [Kiselev och Šveráks arbete](https://annals.math.princeton.edu/wp-content/uploads/annals-v180-n3-p09-p.pdf) på en annan domän. Utvecklingen med exakta bråk ovan är en beräkning för vårt särskilda val av startmoder. Vi har inte visat att resultatet är nytt i litteraturen eller generellt för alla vågor och flöden.
