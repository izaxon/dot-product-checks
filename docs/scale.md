# Varför just ett genom k²?

En våg med dubbelt vågtal får fyra gånger så hög vinkelfrekvens i den fria Schrödingermodellen. I vårt ideala tvådimensionella flöde får samma mönster en fjärdedel så stor vikt i rörelseenergin när virvelamplituden hålls fast. Kan båda sambanden räknas fram var för sig?

## Resultatet

Ja, under två olika villkor som går att testa. Vi använder en kvadratisk periodisk yta och arbetar med heltalsvektorer k = (x,y). Skriv N(k) = x² + y² och uteslut nollmoden.

| System | Extra villkor | Resultat efter normalisering |
|---|---|---|
| Fri våg | Vinkelfrekvenser för vinkelräta riktningar adderas. Ett kvarts varv ändrar inget. | σ(k) = N(k) |
| Idealt flöde | Samma form hos ett par vågvektorer ger samma signerade kopplingshastighet vid oförändrad amplitud. | g(k) = 1/N(k) |

**Produkten σ(k) g(k) blir ett.** Den gemensamma operatorn är den positiva Laplaceoperatorn L = −Δ på fält med medelvärde noll. Vågens fas utvecklas med L. Flödets strömfunktion fås genom att tillämpa L⁻¹ på virvelstyrkan. I strömfunktionen har vi valt den vanliga teckenkonventionen för Euler.

Detta är en koppling mellan två delar av ekvationerna. Hela det olinjära flödet är inte den linjära vågens invers. En akustisk våg med frekvens proportionell mot |k| uppfyller exempelvis inte vågvillkoret.

## Vad som måste läggas till

Vi tar med oss transportformen från experiment 08, fram till och med steg 4 i dess härledning. Där använde vi en tidsoberoende homogen kvadratisk lag för ett reellt fält θ med medelvärde noll, translationer, halvvarvssymmetri och bevarande av medelvärdena av θ² och θ³ för alla trigonometriska startfält. Vi använder **ingen förutbestämd energi** i detta steg.

```
dθₖ/dt = ½ Σ F(p,q) θₚ θq      för p+q = k
F(p,q) = det(p,q) [h(p) − h(q)]
det(p,q) = pₓ qᵧ − pᵧ qₓ
```

h är reell och jämn. Alla sådana h ger divergensfri transport och bevarar alla rumsliga moment av θ för släta lösningar där uttrycken är definierade. Vi kallar ännu inte θ för hastighetens virvelstyrka. Det skulle redan binda θ till en viss hastighet.

Som motexempel välj h(k) = −|k|⁻ᵅ för valfritt α > 0. Alla dessa lagar har samma nollor i F och samma momentbevarande. Alla har en skalningslag. Om båda vågvektorerna multipliceras med s blir hastigheten för samma amplituder multiplicerad med s upphöjt till 2−α. Kopplingarna går dubbelt så fort i SQG-fallet α = 1 vid dubbelt vågtal. För Euler, α = 2, går de lika fort.

**Det avgörande antagandet är alltså att tidsskalan är oförändrad.** Det är ett fysikaliskt villkor som går utöver allmän skalningssymmetri. Vi visar nu att det räcker även utan att anta en potenslag eller att h bara beror på längden.

## Flödet från kopior av samma form

Starta fältet med 2 cos(p·x) + 2 cos(q·x) för två icke-parallella vektorer. Den komplexa Fourierkoefficienten vid p+q är tom vid start. Dess signerade tidsderivata är exakt F(p,q), eftersom varje startkoefficient är ett och båda ordningarna i summan bidrar. Det är denna derivata som jämförs. Enbart kvadraten skulle tappa tecknet.

Två ordnade par har samma form om en gemensam rotation och positiv skalning tar det ena paret till det andra. Kravet gäller alla sådana kopior med heltalskoordinater. En spegling ingår inte. Vi utgår från en kvadratisk torus med lika längdenheter längs axlarna.

### Ett kort bevis

Låt e = (1,0) och låt T vrida 45° och skala längden med √2. Då är T(x,y) = (x−y,x+y), N(Tk) = 2N(k) och det(k,Tk) = N(k). Sätt C = F(e,Te). Genom att jämföra samma form på olika platser får vi

```
F(k,Tk) = C       ⇒       h(Tk) = h(k) − C/N(k).
```

Jämför nu p,q med Tp,Tq. Determinanten fördubblas. För alla icke-parallella p,q ger insättning

```
h(p) − h(q) = 2 [h(Tp) − h(Tq)]
             = 2 [h(p) − h(q) − C/N(p) + C/N(q)].
```

Flytta över termerna. För parallella p,q används en tredje vektor som är oberoende av båda. Vi får

```
h(k) = B + 2C/N(k).
```

Omvänt har denna lösning samma F för alla kopior eftersom determinantens area och den kvadrerade längden ändras med samma faktor. C = 0 ger stillastående dynamik. För C ≠ 0 bestämmer ett enda signerat värde den gemensamma tidsfaktorn om lagen redan är känd till denna form.

### Vilken energi följer?

B försvinner i alla skillnader. Välj representanten som går mot noll för höga vågtal och välj tecken och tidsenhet så att 2C = −1. Då är h = −g med g(k) = 1/N(k). För en trippel p+q+r = 0 är determinanterna cykliskt lika. Följande summa blir noll genom parvis förkortning.

```
g(r)[g(q) − g(p)] + g(p)[g(r) − g(q)] + g(q)[g(p) − g(r)] = 0.
```

Det visar att E = ½ Σ g(k) |θₖ|² bevaras. För den valda representanten är uₖ = i(kᵧ,−kₓ) g(k) θₖ. Då är curl u = θ och |uₖ|² = g(k)|θₖ|². E är alltså rörelseenergin för denna hastighet.

**Två friheter spelar roll.** En gemensam faktor ändrar tidsskalan och eventuellt riktningen. En konstant i h kan ge en extra hastighet längs nivåkurvorna som lämnar transporten av θ oförändrad. Ett rent skalärförsök väljer inte den fysiska hastigheten entydigt. Även E plus en godtycklig multipel av ½ Σ |θₖ|² bevaras. Vi väljer den avtagande vikten och anger normaliseringen öppet.

## Vågen från två vinkelräta riktningar

Skriv en fri Fouriermod som exp(i k·x − i σ(k)t). Dra bort en eventuell gemensam frekvens så att σ(0) = 0. Anta att σ är invariant under ett kvarts varv och att σ(p+q) = σ(p)+σ(q) när p·q = 0. Det senare är ett krav på separerbarhet även i vridna koordinater.

Sätt d(n) = σ(n,0). Axlarna ger σ(x,y) = d(x)+d(y) och d(−n) = d(n). Vektorerna (n,n) och (1,−1) står vinkelrätt. Summera deras frekvenser och dela sedan upp resultatet längs axlarna.

```
d(n+1) + d(n−1) = 2d(n) + 2d(1).
```

Andradifferensen är konstant. Med d(0) = 0 och d(1) = 1 ger induktion d(n) = n². Flödets vikter har inte använts i härledningen. I koden byggs tabellen över d först med denna rekursion och multipliceras därefter med de separat återvunna vikterna. Alla 158 produkter blev exakt ett med rationell aritmetik.

Detta gäller den fria kontinuummodellen på en periodisk yta. Den tidigare tredimensionella dubbelspalten har väggar, diskretisering och absorption. Ingen exakt likhet för den simuleringen följer av beviset.

## Varför dyker primtal upp?

Anta att vi bara jämför par av **ingående** vektorer med N ≤ M. Vi kan läsa av den resulterande komponentens derivata även när dess vågtal hamnar utanför cirkeln. En Fourierkomponent och dess negativa räknas som ett par. Vi arbetar direkt inom klassen av h från transportformen och gör inga ytterligare antaganden om dess riktningsberoende.

**Sats för den ändliga cirkeln.** För M ≥ 2 har lösningsrummet för alla jämförelser av samma form dimension två plus antalet gaussiska primtal upp till kvartsvarv med 2 < N ≤ M och 2N > M. De två grunddimensionerna är tidsfaktorn och konstanten. För en mindre målcirkel räknas bara de primtal som ligger i den.

### Varför inga andra friheter återstår

1. Ett kvarts varv J byter (k,Jk) mot (Jk,−k). Likhet mellan kopplingarna och jämnhet ger h(Jk) = h(k).
2. För 2N(k) ≤ M finns både k och Tk med. Det korta beviset ovan kan då tillämpas mellan k och e, eller Je om k ligger längs första axeln. Vid M = 2 eller 3 finns bara de två längderna 1 och √2. De bestämmer redan B och C.
3. Identifiera (x,y) med det gaussiska heltalet x+iy. Multiplikation med ett sådant tal är rotation och skalning. Om k = ab med N(a), N(b) ≥ 2, så ligger båda faktorerna i den inre cirkeln eftersom N(k) = N(a)N(b). Jämför (1,b) med (a,ab). Om b är reellt ersätt det med ib och a med −ia. Då är paren icke-parallella. Likheten bestämmer h(k) från de redan kända värdena.

### Varför ett ytterprimtal förblir fritt

Varje direkt likformighet mellan två heltalspar kan skrivas som multiplikation med ett förkortat bråk z/w av gaussiska heltal. Nämnaren delar båda ingångarna eftersom den är relativt prim med täljaren. Anta att ena ingången är det gaussiska primtalet π och att 2N(π) > M.

- Om w är en enhet måste z också vara en enhet för att bilden av π ska rymmas. Då jämför vi bara kvartsvarv.
- Annars är w lika med π upp till en enhet. Den andra ingången måste också vara en multipel av π. Inom cirkeln återstår bara kvartsvarv av π, så båda jämförda kopplingarna är noll.

Samma argument gäller om primtalet ligger i det andra paret, genom att vända jämförelsen. Dess värde kan därför ändras fritt på hela kvartsvarvsbanan. Det bevisar dimensionsformeln. Antas dessutom lika vikt i alla riktningar med samma längd, slås spegelvända banor ihop. Våra tal gäller utan detta tillägg.

## Tio hjälppar räcker

Målet är alla N ≤ 100, alltså 158 Fourierpar. Vid M = 100 har ekvationssystemet rang 146. Utöver de två grunddimensionerna saknas tio villkor på målets vikter. De tio banorna finns vid N = 53, 61, 73, 89 och 97, med två spegelvända banor per värde.

| Största tillåtna N för ingångar | Tillgängliga par | Obestämda dimensioner i målet utöver de två grunddimensionerna |
|---:|---:|---:|
| 100 | 158 | 10 |
| 106 | 170 | 8 |
| 122 | 192 | 6 |
| 146 | 232 | 4 |
| 178 | 280 | 2 |
| 193 | 300 | 2 |
| 194 | 304 | 0 |

Väljer vi en hel cirkel behövs M = 194. Det sista hindret är N = 97, exempelvis k = (9,4). Lägg i stället till endast Tk för en representant k per fri bana. Jämför (e,k) med (Te,Tk) och (e,Te) med (k,Tk). Dessa två likheter bestämmer både k och hjälpparet via det korta beviset.

**158 + 10 = 168 par i stället för 304.** Alla 20 extra likheter var oberoende. Med ett hjälppar i taget borttaget och alla kvarvarande jämförelser aktiverade återstod i varje fall en extra frihet i målet.

Tio är också ett minimum för extra ingångspar inom M ≤ 194 i detta försök. För att få information om π krävs en ny icke-trivial multipel av π, enligt argumentet med z/w. Ett par kan inte vara en sådan multipel för två olika primtalsbanor inom gränsen, eftersom dess norm då vore minst 53². Detta är ett minimum för urvalet av frekvenser vid jämförelser av samma form. Antalet verkliga mätningar, beräkningstid och brus är andra frågor.

### En ändring som går att gömma

Öka g med 5 procent enbart vid N = 97. Vikten förblir strikt avtagande över de möjliga längderna. Ändringen klarar varje likformighetsjämförelse till och med M = 193. Med två cosinustermer med amplitud 2 beräknade vi den tomma summamodens startderivata i två separata FFT-upplösningar, 96² och 192².

| Ingångar | Euler | Ändrad vikt | SQG |
|---|---:|---:|---:|
| (1,0) och (−1,−1) | 0,500000 | 0,500000 | 0,292893 |
| (9,4) och (−5,−13) | 0,500000 | 0,550000 | 2,884664 |
| (9,4) och (0,1) | 8,907216 | 8,902577 | 8,086188 |

Första och andra raden är geometriska kopior. Andra raden kräver N = 194. Sista raden visar att en direkt mätning av en känd absolut hastighet kan skilja lagarna redan inom N ≤ 100. Gränsen handlar alltså specifikt om vad man kan sluta sig till bara genom likformighet.

## Tillbaka till förra experimentet

Vi tog de tidigare koordinaterna och lade till referensriktningar samt vridna kopior. Vi bestämde h med jämförelser av samma form. Först därefter hämtade vi de tidigare kopplingsstyrkorna som facit. De tidigare koordinaterna är givna här. Detta steg börjar inte med en anonym lista av tripplar.

| Tidigare par | Med kopior och referenser | Tripplar | Kontrollerade koefficienter |
|---:|---:|---:|---:|
| 8 | 17 | 9 | 27 |
| 19 | 36 | 50 | 150 |
| 47 | 87 | 363 | 1 089 |
| 100 | 155 | 1 677 | 5 031 |

Alla tre cykliska koefficienter per trippel stämde exakt efter val av gemensam orientering per fall. För 8 och 47 par var koordinatsystemen spegelvända relativt tidigare facit. De diagonala kvadratiska bevarandelagarna för vart och ett av de fyra trippelsystemen hade dimension två, med den konstanta vikten och 1/N som bas.

## Reproducera

Kör från den uppackade katalogen med Python 3.11 eller senare och kontroller aktiverade. De två första skripten kräver endast standardbiblioteket. Det tredje använder NumPy.

```
python experiments/scale/identify.py
python experiments/scale/sparse.py
python experiments/scale/measure.py
```

identify.py grupperar ordnade par efter deras exakta komplexa kvot. Den första förekomsten av varje form används som referens. Heltalselimination räknar rangen utan att använda någon föreslagen energivikt. Den kontrollerar sedan dimensionsformeln för alla 19 900 kombinationer 2 ≤ mål ≤ M ≤ 200. Vid M = 194 bestäms vikterna genom återinsättning med h(e) = 0 och h(Te) = 1. Den positiva normaliserade vikten är då 1 − h/2. Resultaten finns i disks.json och recovered.json.

sparse.py kontrollerar hjälpparen och de tidigare fallen. sparse.json innehåller även de tjugo jämförelserna. measure.py jämför med vågrekursionen och beräknar de tre FFT-försöken via den tidigare flödeskoden. Se measure.json. Simuleringarna är syntetiska kontroller av algebra och implementation, inga mätningar av verkliga vätskor.

## Bakgrund och status

Familjen med varierande α beskrivs av [Tran](https://arxiv.org/abs/nlin/0403002). Sambandet mellan virvelstyrka och invers Laplaceoperator för Euler beskrivs i [Ryzhiks föreläsningsanteckningar, avsnitt 3.4](https://virtualmath1.stanford.edu/~ryzhik/STANFORD/STANF272-17/book-split-chapt1and12.pdf). Se även [Levitt om den fria Schrödingerekvationen](https://www.imo.universite-paris-saclay.fr/~antoine.levitt/blog/quantum-mechanics/sec_schrodinger_particle.html) och [Conrad om gaussiska heltal](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/Zinotes.pdf).

Härledningarna om jämförelser, den ändliga cirkeln och hjälpparen är arbetsresultat för [dot-product-checks](https://github.com/izaxon/dot-product-checks/). De har inte sakkunniggranskats. Ingen vetenskaplig prioritet hävdas. Nästa öppna fråga är hur exakt man kan återvinna vikterna när jämförelserna bara stämmer inom en känd feltolerans.
