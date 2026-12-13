# Vilken lag väljer flödet?

Två flöden kan ha samma kopplingar, samma startfält och samma bevarade energi och enstrofi. Båda kan gå att köra baklänges. Ändå kan de utvecklas olika. Vi kan skilja dem åt genom att följa ett enda ytterligare tal, medelvärdet av virvelstyrkan i kubik.

## Resultatet

Betrakta ett reellt fält ω med medelvärde noll på en periodisk tvådimensionell yta. För en homogen kvadratisk lag med translationssymmetri och symmetri under ett halvt varv räcker det att följande tre tal har noll tidsderivata för varje möjlig startprofil med ändligt många Fourierkomponenter.

| Storhet | Definition | Vad den mäter |
|---|---|---|
| Kinetisk energi E | ½ Σ ∣ωₖ∣² / ∣k∣² | Rörelseenergi med större vikt för långa vågor i virvelfältet |
| Enstrofi Z | ½ ⟨ω²⟩ | Hur stark virvelstyrkan är, oavsett tecken |
| Tredje momentet M₃ | ⟨ω³⟩ | Hur starka positiva och negativa virvlar väger mot varandra |

Vinkelparenteser betyder rumsligt medelvärde. M₃ är ett tecknat moment. Det är ingen fullständig beskrivning av fördelningen. Att kravet gäller för **alla startfält** är avgörande.

**Slutsats.** Under antagandena nedan återstår Eulers tvådimensionella virvelekvation multiplicerad med en reell konstant. Den kan vara noll. För en icke-trivial dynamik återstår tidsskalan och tecknet. Vi antar redan vad kinetisk energi betyder för ett virvelfält. Viskositet, yttre drivning och en linjär vågekvation härleds inte.

## Fyra Fourierpar räcker och behövs

Ett Fourierpar är två motsatta frekvenser k och −k som tillsammans ger ett reellt mönster. Vi tillåter valfria amplituder och faser och mäter den **omedelbara** ändringshastigheten vid start. Det räcker att pröva alla kombinationer av högst fyra par. Ett enda försök med fyra förvalda par räcker däremot inte för att bestämma hela lagen.

Skälet är att ändringen i E och Z är ett polynom av grad tre i startamplituderna och ändringen i M₃ är av grad fyra. Varje enskild term innehåller därför högst fyra olika Fourierpar. Om ett sådant polynom försvinner på varje motsvarande koordinatdelrum försvinner alla dess koefficienter.

### Ett motexempel för tre par

På heltalsgittret tar vi Eulerlagens koppling för två vektorer p,q och dubblar den precis när den orienterade arean det(p,q) är delbar med tre. Detta är en konstruerad alternativ lag. I en sluten trippel p+q+r = 0 är determinanterna för (p,q), (q,r) och (r,p) lika. Därför kan den gemensamma hastigheten ändras för en hel trippel, medan dess nollor, energibalans och enstrofibalans bevaras. Båda lagarna uppfyller de angivna symmetrierna.

Båda är också reversibla i följande mening. Om ω(t) löser ekvationen så är −ω(−t) en lösning, eftersom högerledet är kvadratiskt. I varje symmetrisk ändlig Fourierprojektion bevarar båda dessutom fasrumsvolym. För att högerledet för ωₖ ska bero på ωₖ eller dess komplexkonjugat krävs en nollmod eller kopplingen mellan −k och 2k. Båda ger noll. Divergensen i de oberoende reella koordinaterna är därför noll. Varken denna volym eller möjligheten att vända tiden väljer ensam mellan lagarna.

För M₃ måste vi summera bidrag från fyra signerade vektorer med summa noll. Används högst tre par, förekommer antingen ett motsatt par eller en upprepad vektor.

- Vid p, −p, q, −q är alla icke-noll areor lika i absolutbelopp.
- Vid p, p, q, −2p−q är de möjliga absoluta areorna 0, D och 2D för D = ∣det(p,q)∣. Tre delar D precis när tre delar 2D.

Alla nollskilda bidrag i samma test får då samma faktor, så de tar fortfarande ut varandra. Den alternativa lagen klarar alltså **varje** sådant test med högst tre par. Detta gäller vid start. Nya moder kan uppstå omedelbart och göra en längre observation mer informativ.

### Ett försök som avslöjar skillnaden

Välj fyra vågvektorer som summerar till noll.

```
p = (1,0)    q = (0,1)    r = (1,2)    s = (−2,−3)
ω(x,0) = 2 [cos(p·x) + cos(q·x) + cos(r·x) + cos(s·x)]
```

Bara paret p,s av de sex paren i denna kvartett har en nollskild determinant delbar med tre. Dess bidrag ändras med 36/13. Med båda tecknen och derivatans kombinatoriska faktor blir skillnaden 12 × 36/13 = 432/13. Direkt beräkning med exakta bråk i probes.py ger

| Vid start | Euler | Alternativ lag |
|---|---:|---:|
| dE/dt | 0 | 0 |
| dZ/dt | 0 | 0 |
| dM₃/dt | 0 | 432/13 ≈ 33,23 |

Skriptet verifierar även att om den sista cosinustermen multipliceras med h blir svaret 432h/13 för de 21 provade h-värdena. En svag fjärde komponent kan alltså upptäckas genom en signal som växer linjärt med dess amplitud.

## Hur mycket kan tid ersätta ett större startfält?

Vi kan beräkna de första termerna i tiden exakt. Skriv ω = Σ wₙ tⁿ och låt B vara den symmetriska bilinjärform som ger högerledet, inklusive faktorn ½. Då är (n+1)wₙ₊₁ summan av B(wⱼ,wₙ₋ⱼ) för j från 0 till n. Varje steg har ändligt stöd. Vi behöver ingen avklippning och inget antagande om konvergens av hela serien för att beräkna dessa formella koefficienter.

| Aktiva par vid start | Första nollskilda term i M₃ för alternativet | M₃ vid t = 0,1 i simuleringen |
|---|---|---:|
| p, r | −(235827936/17265625) t⁵ | −0,00012777 |
| p, q, r | −(39456/1625) t³ | −0,02357021 |
| p, q, r, s | (432/13) t | 3,18532306 |

Alla aktiva cosinustermer har amplitud 2. M₃ är noll vid start. I Eulerfallet är samtliga positiva ordningar noll. Alla sex serier har kontrollerats till och med grad sju med rationell aritmetik. De angivna ordningarna gäller just dessa val av startfält och alternativ lag.

### En gräns för alla försök med två par

**Ingen på förhand fixerad ändlig derivataordning räcker för att identifiera lagen från E, Z och M₃ med högst två startpar.** Här tillåts alla sådana startfält. Vi mäter dessa tre tal, inte de enskilda Fourierkoefficienterna.

Byt ut tre i den alternativa lagen mot ett udda primtal L. Börja med två oberoende vektorer a,b och sätt D = det(a,b). Varje term i tidskoefficienten av grad n i M₃ byggs genom n binära kopplingar från n+3 startvektorer valda bland ±a och ±b. Deras summa är noll. Vid varje enskild koppling delar vi in startvektorerna i tre grupper. De två ingående grenarna har summor X,Y och alla övriga har summa −X−Y.

I basen a,b är grenarnas koordinater heltal. Den fysiska determinanten är D gånger ett heltal m = det(X,Y) beräknat i denna bas. För triangeln med hörn 0, X och X+Y är längden av randen mätt i Manhattanavstånd högst n+3. I varje koordinat är den sammanlagda förflyttningen fram och tillbaka dubbla spännvidden. Om bredden är B och höjden H får vi alltså 2(B+H) ≤ n+3. Dubbla triangelarean är högst BH, eftersom extremvärdet för varje hörn kan tas i ett hörn av den omslutande rektangeln. Därmed

```
|m| ≤ BH ≤ (n+3)² / 16.
```

Om L delar D är hela dynamiken på delgittret dubbelt så snabb som Euler och momenten bevaras. Annars kan ingen nollskild koppling ändras så länge (n+3)² < 16 L. Parallella startpar ger stillastående lösningar. Välj nu L större än gränsen för den högsta önskade ordningen. Alternativet klarar då samtliga dessa tvåparstester, trots att dess faktor varierar mellan till exempel vektorparen (1,0),(0,L) och (1,0),(1,1). Enligt härledningen nedan måste något fyrparstest avslöja skillnaden.

För L = 3 är varje koefficient till och med grad tre alltså skyddad. Grad fyra kräver sju startvektorer, som inte kan summera till noll för två oberoende par. Därför är grad fem den tidigast möjliga för just denna lag, och vårt exempel når gränsen. Detta argument avgör inte vad en fullständig tidsserie eller tre startpar med högre tidsderivator kan identifiera.

## Härledning utan antagen transportlag

### 1 · Tillåt alla symmetriska kvadratiska kopplingar

Låt frekvenserna ligga i ett gitter med två oberoende generatorer. Betrakta en tidsoberoende homogen kvadratisk funktion av fältet som bevarar medelvärdet noll. Vi studerar dess värde på trigonometriska polynom. Translation av startfältet ska translatera dess tidsderivata och ett halvt varvs rotation ska rotera derivatan på samma sätt.

Genom polarisering kan den kvadratiska lagen skrivas med en symmetrisk bilinjär kärna F. Translationer innebär att en produkt av frekvenserna p,q bara kan ge p+q. Verklighet och halvvarvssymmetri gör F reell och oförändrad om båda tecknen vänds.

```
dωₖ/dt = ½ Σ F(p,q) ω[p] ω[q]      där p+q = k
F(p,q) = F(q,p) = F(−p,−q)
F(p,−p) = 0
```

Summan är ordnad. Sätt F(p,0) = 0 som hjälpkonvention. Vi har ännu inte antagit att parallella vektorer eller lika långa vektorer har noll koppling. Vi har heller inte antagit en Poissonklammer, en produktregel eller en hastighet som transporterar ω.

### 2 · Två moment ger ett villkor på varje trippel och kvartett

Derivera Z och M₃ vid start och jämför koefficienterna för varje produkt av tre respektive fyra Fourieramplituder. Man kan polarisera över reella fält och sedan komplexifiera. De signerade Fourierbasfunktionerna får då användas separat. Med upprepade frekvenser räknas varje par av positioner.

```
Σ F(pᵢ,pⱼ) = 0    summerat över i < j,
när Σ pᵢ = 0 och listan har längd 3 eller 4.
```

Formlerna fortsätter gälla om någon vektor är noll, eftersom en kortare identitet då återstår. Sätt in p, −p, q, −q. Halvvarvssymmetrin ger F(p,−q) = −F(p,q). F är udda i båda argumenten var för sig. Därmed är F(p,p) = 0.

### 3 · Det avgörande steget från fyra till två

Mät felet i additivitet i första argumentet med

```
G(a,b;x) = F(a,x) + F(b,x) − F(a+b,x).
```

Sätt s = a+b. Subtrahera trippelvillkoret för s,x,−s−x från kvartettvillkoret för a,b,x,−s−x. Uddheten ger

```
G(a,b;x+s) = G(a,b;x) + F(a,b).
```

Samma G uppstår för a,−s respektive b,−s. Därmed ger även förskjutning av x med a eller b en ändring som är oberoende av x. Bilda det dubbla felet

```
T(a,b;c,d) = G(a,b;c) + G(a,b;d) − G(a,b;c+d).
```

När c eller d ökas eller minskas med a eller b tar de konstanta ändringarna ut varandra. Symmetrin hos F gör att T är symmetrisk vid byte av de två grupperna. Alltså kan vi addera eller subtrahera kolumner mellan grupperna utan att ändra T.

Det går även inom en grupp. För att ersätta b med b+a utför vi i tur och ordning c ← c+a, b ← b+c, c ← c−a, b ← b−c. Alla andra kolumner är då återställda.

Fyra gittervektorer i två dimensioner har en icke-noll heltalsrelation. Dividera bort gemensam faktor. Med Euklides algoritm kan relationens primitiva koefficientvektor göras till en enhetsvektor upp till tecken genom heltaliga kolumnoperationer på vektorerna och motsvarande inversa operationer på relationen. Någon kolumn blir då noll. T är oförändrad och är uppenbart noll med en nollkolumn. Alltså är T alltid noll. Det betyder att G(a,b;x) är additiv i x.

### 4 · Transportformen följer

Skriv p,q som kolumner av heltalskoordinater i gitterbasen e₁,e₂ i detta steg. Låt f(p) vara kolumnen med F(p,eᵢ) och låt M ha elementen F(eᵢ,eⱼ). Eftersom G är additiv i sista argumentet är

```
F(p,q) − f(p)·q
```

additiv i p. Genom att beräkna uttrycket på basvektorerna får vi

```
F(p,q) = V(p)·q + V(q)·p,     V(p) = f(p) − ½ M p.
```

Här är punkten parningen mellan en linjär funktion och en vektor. Eftersom F(p,p) = 0 måste V(p) försvinna på p. I två dimensioner ger det V(p)·q = h(p) det(p,q). En konstant basarea kan absorberas i h så att vi nu åter använder fysiska koordinater. Uddheten hos V ger h(−p) = h(p).

```
F(p,q) = det(p,q) [h(p) − h(q)].
```

Detta är precis formen för transport med en divergensfri hastighet som beror linjärt på fältet. Exempelvis kan man välja hastighetens Fourierkoefficient till i h(p) (−pᵧ,pₓ) ω[p] och använda −u·∇ω. Det är därför alla rumsliga moment ⟨ωⁿ⟩ bevaras för släta lösningar där uttrycken är definierade. Hittills har vi endast använt Z och M₃ som bevarandekrav utöver nollmedelvärdet. Valet av h återstår.

### 5 · Energin väljer Euler

Sätt g(p) = 1/|p|² i fysisk geometri. För icke-parallella p,q och r = −p−q ger energins trippelvillkor efter division med den gemensamma determinanten

```
g(r)[h(p)−h(q)] + g(p)[h(q)−h(r)] + g(q)[h(r)−h(p)] = 0.
```

De tre punkterna (g,h) ligger alltså på en linje. Välj en gitterbas u,v med olika längder. Det går alltid genom byte av v mot v+nu för lämpligt heltal n. Välj tecken så att u·v ≥ 0. Subtrahera från h den affina funktion av g som stämmer i u,v. Resten är nu noll där, och blir noll även i summan av två oberoende nollställen med olika längder.

Börja med u+v och addera sedan u eller v. Först når vi u + jv för j ≥ 1 och därefter varje summa ru + jv med positiva heltal r,j, eftersom varje delsumma med båda koefficienterna positiva är längre än båda basvektorerna. För varje annat gitterelement w ≠ 0, välj z långt in i denna kon så att z och z+w båda ligger där, inte är parallella och har olika längder. Det går eftersom förbjudna z ligger på högst två räta linjer. Använd nu z+w och −z. Resten är noll även i w.

Följaktligen är h en affin funktion av 1/|p|². Konstantledet försvinner i differensen, och vi får

```
F(p,q) = κ det(p,q) [ 1/|q|² − 1/|p|² ].
```

Detta är Eulers koppling med vår teckenkonvention. Omvänt uppfyller den kraven genom transportformen och energins trippelvillkor. Därmed är båda riktningarna visade. En icke-noll mätning sätter κ inklusive tecken.

## Gränsen för ett ändligt experiment

Beviset gäller hela gittret. För att isolera frågan om de relativa styrkorna i de tidigare ändliga urvalen antar vi redan vilka icke-parallella additionstripplar som är tillåtna, att parallella ingångar ger noll och att geometrin är känd eller återskapad. I dessa urval finns inga liksidiga tripplar.

E och Z ger en fri multiplikator för varje trippel. Vi använder en godtycklig cyklisk ordning av de tre namnen. För ett par p,q i rätt cyklisk ordning sätter vi F(p,q) = sᵢ (1/|q|² − 1/|p|²), med motsatt tecken för motsatt ordning. Detta är den allmänna lösningen av de två linjära trippelvillkoren. Värdet på determinanten matas inte in som multiplikator i lösaren.

Vi ställer upp kvartettvillkoret bara där alla potentiellt nollskilda bidrag har sina utgångar i urvalet. Ett bidrag med lika ingångslängder har redan tvingats till noll av de två trippelvillkoren när den tredje längden är annorlunda. Tabellen visar dimensionen av lösningsrummet efter villkor med högst två, tre respektive fyra olika Fourierpar.

| Fourierpar | Okända styrkor | Efter två | Efter tre | Efter fyra | Oberoende villkor vid fyra |
|---:|---:|---:|---:|---:|---:|
| 8 | 9 | 3 | 1 | 1 | 8 |
| 19 | 50 | 11 | 4 | 1 | 49 |
| 47 | 363 | 129 | 56 | 1 | 362 |
| 100 | 1 677 | 630 | 229 | 1 | 1 676 |

För 100 par gav 23 457 icke-triviala inre kvartettvillkor exakt rang 1 676. Vi väljer ut oberoende rader modulo ett primtal och löser dem med rationell aritmetik. Ett nollskilt heltalsvittne som klarar alla rader ger den matchande övre ranggränsen. För två och tre par kontrolleras rangen också med direkt heltalselimination. Alla relativa styrkor sammanföll med de orienterade areorna, upp till gemensam faktor. Tabellen räknar algebraiska villkor. En enskild laboratoriemätning behöver inte motsvara en sådan rad.

**En konkret följd för förra försöket.** Från listan ABG, BCG, CDG, CEH, DEG, DFH, EFG återfår vi åtta vektorer med nio möjliga additionstripplar. I absolutbelopp får ABG, BCG, CDG, DEG, EFG relativ styrka 1 och ACH, BDH, CEH, DFH styrka 2. Styrkan här är multiplikatorn före skillnaden i inversa kvadrerade längder. De sju observerade tripplarna innehåller information om lika längder genom den kända observationsregeln. Denna del av testet förutsätter alltså en kopplingsstruktur. Det fristående beviset på hela gittret använder ingen sådan lista.

**Ett negativt resultat.** När vi i stället sätter alla utelämnade utgångar till exakt noll och kräver att den vanliga rumsliga kuben ska bevaras även vid avklippningen, blir rangen full i alla fyra fallen. Endast den stillastående lösningen av det linjära problemet återstår. En vanlig Fourierprojektion bevarar alltså inte generellt det tredje momentet. Vi återställer de relativa styrkorna hos den underliggande lagen. Detta gör inte varje avklippt simulering exakt momentbevarande.

## Vad experimentet mäter

Tre startfält med två, tre eller fyra par kördes på periodiska gitter. För varje fall kördes Euler och den konstruerade lagen med samma startvärden. FFT-beräkningen använder en annan implementation än de exakta bråken. Två heltalsvektorer har determinant delbar med tre precis när deras rester modulo tre ligger på någon gemensam linje genom origo i det tvådimensionella rummet över tre element. Vi summerar därför fyra vanliga Eulerberäkningar på dessa delmängder och korrigerar för att två nollrester räknas fyra gånger.

Vid t = 0,1 gav fyra startpar M₃ ≈ 3,185323 för alternativet och −5,08 × 10⁻¹⁰ för Euler. Med tre startpar är båda derivatorna exakt noll vid start. Vid t = 0,1 har alternativet ändå nått −0,0235702. Det illustrerar skillnaden mellan ett omedelbart test och en hel tidsserie.

Vi jämförde 48² och 96² gitterpunkter med 40 Runge–Kutta-steg och därefter 96² med 80 steg. Största ändringen i M₃ vid de 21 provtiderna vid halverat tidssteg var under 3,2 × 10⁻⁸. I den finaste körningen var största relativa driften i E eller Z mindre än 1,3 × 10⁻¹². Detta är kontroller för valda försök, inga felgränser för andra startfält.

## Reproducera

Python 3.11 användes. De fyra första skripten använder standardbiblioteket. Den fristående FFT-körningen kräver NumPy. Kör med kontroller aktiverade från den uppackade katalogen.

```
python experiments/law/probes.py
python experiments/law/inverse.py
python experiments/law/bridge.py
python experiments/law/series.py
python experiments/law/replay.py
```

probes.py testar motexemplen med exakta bråk. inverse.py skapar ranks.json, quartets.json med utvalda oberoende kvartetter och rates.json med rationella multiplikatorer. bridge.py börjar med de anonymiserade tripplarna och använder förra försökets geometriåtervinning innan de relativa styrkorna beräknas och jämförs med facit. series.py beräknar de exakta tidskoefficienterna i series.json. replay.py skriver tidsserier och nedprovade fält i replay.json.

### Forskningsbakgrund och avgränsning

Virvelstyrkans moment är etablerade bevarade storheter i ideal 2D-hydrodynamik. Se [Symmetries and conservation laws of two-dimensional hydrodynamics](https://www.sciencedirect.com/science/article/pii/016727899500189B). [Hairer och Mattingly](https://arxiv.org/abs/math/0406087) behandlar hur icke-parallella Fouriermoder med olika längder genererar andra moder. [Zeitlins modell](https://link.springer.com/article/10.1007/s00220-024-05047-x) ger en annan ändlig struktur med modifierade bevarade storheter.

Här ställer vi den omvända frågan om vilka kvadratiska lagar som kan bevara de tre givna storheterna. Härledningen och minimalitetstestet är ett arbetsresultat för [dot-product-checks](https://github.com/izaxon/dot-product-checks/). De har inte sakkunniggranskats. Sökningen fastställer ingen vetenskaplig prioritet. Resultatet härleder varken två dimensioner, energins form eller den periodiska domänen från informationsbevarande ensamt.
