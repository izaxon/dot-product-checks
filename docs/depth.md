# Hur länge följer flödet vågens faslag?

**Tre startmönster räcker för att styra hur många termer två faslagar har gemensamt.** Heltalsrelationen mellan startmönstren ger en undre gräns. Vid vissa sidförhållanden försvinner den första tillåtna termen exakt. Då avgör viskositeten om vi får vänta en eller två ordningar till.

## Resultatet i korthet

I förra experimentet mätte vi hur fasen hos en startkomponent påverkar energin i flödesmönster som är konstanta i x-led. Vi jämförde med en linjär våg med två källor. I båda fallen normaliseras signalen mot den egna signalen vid 180° vid samma tid. På vågens spegellinje är kvoten exakt sin²(φ/2) genom linearitet och symmetri, där kvoten finns. För flödet gäller det som gränsvärde när tiden går mot noll.

Vi mäter **första potens av tiden med en nollskild koefficient i skillnaden mellan kvoterna**. Om skillnaden börjar med t⁶ blir den ungefär 64 gånger mindre när en tillräckligt liten tid halveras. Det finns ingen väntetid då skillnaden är exakt noll.

| m | Första energiterm vid 180° | Första skillnad i kvoten vid 90°, H = 2 | Koefficient med förra försökets amplituder |
|---:|---:|---:|---:|
| 1 | t² | t⁴ | −0,01131516 |
| 2 | t⁴ | t⁶ | −0,00110242 |
| 3 | t⁶ | t⁸ | +0,00077223 |
| 4 | t⁸ | t¹⁰ | +0,00029869 |

Under samma förutsättningar gäller ordningen 2m+2 vid H = 2 för samtliga m från 1 till 256 genom ändlig exakt beräkning. För större m vid just H = 2 har vi en undre gräns. För **varje** positivt heltal m visar vi nedan att likhet gäller för alla positiva H utom högst ändligt många.

## Modellen

Låt x ha period 2π och y ha period 2π/H, där H > 0. Avstånden i frekvensplanet är alltså 1 och H. H är lådans bredd delad med dess höjd. För H = 2 kan vi också lägga mönstret på en kvadrat med period 2π genom att upprepa y-perioden två gånger.

Vi använder en slät, inkompressibel tvådimensionell strömning utan yttre kraft och utan medelfart. Med ν ≥ 0 är den vanliga ekvationen för virvelstyrka i Fourierkoordinater, med vår teckenkonvention,

```
dωₖ/dt = −ν |k|² ωₖ − Σ det(p,q) ω[p] ω[q] / |p|²
                         p+q=k
```

Summan är över ordnade par av nollskilda vågvektorer. Nollmoden är noll. När ν = 0 får vi Eulers ekvationer. Vi använder de tre positiva representanterna nedan, deras komplexkonjugat vid motsatta vektorer och noll i övrigt. A och B är positiva.

| Beteckning | Vågvektor | Koefficient |
|---|---|---|
| a | (1, 0) | −iA |
| b | (m, H) | −iB |
| c | (−m, H) | iB exp(iφ) |

Genom att förskjuta x med π/2 och y med (1−m)π/(2H) blir koefficienterna A, B och (−1)ᵐ⁺¹ B exp(iφ). Förskjutningen bevarar energin. Tecknet för jämna m är viktigt. Utan det byter 0° och 180° roller i den förskjutna representationen.

Vi mäter energin E i alla Fourierpar med kₓ = 0. De motsvarar horisontella skjuvflöden som bara varierar med y. Detta är en linje i frekvensplanet. Vågens jämförelsesignal mäts på en linje i rummet.

```
E(t,φ) = Σ |ω(0,jH)|² / (jH)²     för j = 1, 2, …
R(t,φ) = E(t,φ) / E(t,π)
Δ(t,φ) = R(t,φ) − sin²(φ/2)
```

R är odefinierad i själva startögonblicket. Resultaten gäller för små positiva tider. Vi använder ändliga Taylorutvecklingar av släta lösningar och behöver inte anta konvergens hos en oändlig serie.

## Sats 1 · En gräns direkt ur startvektorerna

Betrakta ett translationssymmetriskt system med ett linjärt frekvensbevarande led och ett kvadratiskt led som adderar vågvektorer. Låt startvektorerna bilda kolumnerna i K och låt fasfaktorn för startkomponent j vara exp(i sⱼ φ), med heltal sⱼ. Motsatt vektor har motsatt fas. För en translationsinvariant kvadratisk mätning, exempelvis ett urval av modenergier, definiera

```
L(r) = min Σ |vⱼ|    över heltalsvektorer v med Kv = 0 och s·v = r.
```

Saknas en sådan relation är L(r) oändlig. Fasharmonisk r, alltså faktorn exp(irφ), kan inte uppträda i tidsordning n om n+2 < L(r).

**Bevis.** En amplitudterm i ordning n innehåller högst n+1 startfaktorer. Det följer induktivt genom att det linjära ledet behåller antalet, medan det kvadratiska multiplicerar två termer vars tidsordningar summerar till n−1. En kvadratisk mätning har då högst n+2 startfaktorer. Deras signerade antal v uppfyller Kv = 0 genom translationsinvarians och s·v = r genom fasmultiplikation. Faktorer som tar ut varandra kan bara öka det totala antalet. Därför är n+2 ≥ L(r). Vid likhet finns ingen plats för linjära steg eller överflödiga par.

Detta räknar det **totala antalet kvadratiska interaktioner** i ett bidrag. Det är inte längden på den längsta grenen i ett förgrenat beräkningsträd. Att en term tillåts avgör inte om dess koefficient är skild från noll.

## Sats 2 · Fasresponsen för tre startvektorer

För den angivna familjen finns rationella funktioner Cₘ och Jₘ av H sådana att

```
Δ(t,φ) = A^(2m) B² sin²(φ) t^(2m+2)
          × [ Cₘ(H) + ν Jₘ(H) t + O(t²) ].
```

Utvecklingen gäller vid varje fix fas mellan 0° och 180°. Ändpunkterna ger exakt noll skillnad. För varje m är Cₘ skild från noll som rationell funktion. Därmed kan den första tillåtna termen försvinna bara vid ändligt många positiva H för varje m.

### Steg 1 · Varför just 2m+2?

Den primitiva heltalsrelationen är 2m a − b + c = 0. Enligt sats 1 kräver den första fasharmoniska termen minst 2m+2 startfaktorer, den andra minst 4m+4. För energin blir lägsta möjliga tidsordningar 2m och 4m+2.

I de förskjutna koordinaterna har Fourierrekursionen reella koefficienter som Laurentpolynom i exp(iφ), så E är jämn i φ. Vid φ = 0 är det ursprungliga virvelfältet udda i x. Ekvationen bevarar denna egenskap genom symmetrin ω(x,y) → −ω(−x,y) och entydighet. Då förblir hela den mätta linjen tom. Fram till och med grad 4m+1 är därför varje energiterm proportionell mot 1−cos φ, även med viskositet.

### Steg 2 · Nämnaren får verkligen rätt ordning

Vid ordning m är de kortaste vägarna till (0,H) att addera m kopior av a till c, eller m kopior av −a till b. En gren som först kombinerar flera parallella a ger noll. Det finns därför bara en typ av kedja per väg. Dess faktor, utan startamplituder, är

```
F = (−H)^m / m! × ∏ [1 − 1/(j²+H²)]     för j = 1,…,m.
D = 4 F² / H².
```

Varje faktor är nollskild när H > 0. De två vägarna har motsatta tecken vid φ = 0 och lika tecken vid φ = π. Det finns inga ytterligare bidrag till energins första fasharmoniska term på denna grad. För att uppnå kortaste relationen måste de två energigrenarna dela upp de m+m kopiorna av a, en −b och en c. Båda måste sluta med x-koordinat noll och nollmoden bidrar inte. Enda möjligheten är m kopior av a på vardera sidan. Därmed är

```
E(t,π) = D A^(2m) B² t^(2m) + O(t^(2m+1)).
```

Sätt s = sin²(φ/2). I differensen E(t,φ) − s E(t,π) försvinner alltså alla termer före grad 4m+2. Division ger gränsen 2m+2.

### Steg 3 · Vilka bidrag överlever?

I grad 4m+2 kräver andra fasharmoniska termen precis 4m kopior av a, två av −b och två av c, eller det spegelvända valet. Viskositet kan inte ingå. I nästa grad måste exakt ett linjärt steg ingå eftersom överflödiga startfaktorer bara kommer i par. Därför är nästa koefficient proportionell mot ν, även efter division. Ett bidrag p till koefficienten för exp(2iφ) ger tillsammans med sin spegel och subtraktionen vid 180° faktorn 2p(cos(2φ)−1) = −4p sin²φ.

För att beräkna p låter vi T(i,j,k) vara bidraget från i kopior av a, j av −b och k av c i första möjliga tidsordning i+j+k−1, utan startamplituder. Motsvarande vektor är (i−m(j+k), H(k−j)). Enstaka startfaktorer har värde ett. Nollvektorn har värde noll. Övriga fås genom att dela upp de tre antalen i två icke-tomma grupper med vektorer p och q. Summera över oordnade uppdelningar och dividera med i+j+k−1. Varje summand är

```
det(p,q) (1/|q|² − 1/|p|²) T(vänster) T(höger).
```

Sätt U(j,k) = T(m(j+k),j,k). De enda positiva y-värden på mätlinjen som kan bidra i denna grad är H och 2H. Därför får vi

```
P₁ = [ U(0,1) U(2,1) + U(1,2) U(1,0) ] / H²
P₂ = U(0,2) U(2,0) / (4H²)
Cₘ = −4 (P₁ + P₂) / D.
```

Här är U(0,1) = F. Koefficienterna är rationella funktioner av H utan poler för H > 0. De båda leden kan vara stora jämfört med sin summa. Detta är mekanismen bakom undantagen.

### Steg 4 · Varför koefficienten inte kan vara identiskt noll

För m = 1 räcker det att C₁(2) = −46924/325125. För m ≥ 2 kan vi visa att Cₘ har en pol när vi rent algebraiskt sätter H² = −(3m−1)². I detta argument betyder kvadrerad längd x²+y² utan komplexkonjugering. Detta är ett test av en rationell funktion, inget fysiskt val av sidförhållande.

Betrakta T(i,1,2) upp till i = 3m. I alla delgrenar med j+k = 1 är |x| ≤ 2m. Vid j+k = 2 är |x| ≤ 2m och y är 0 eller ±2H. Ingen av deras använda inversa längder har pol på teststället. Nollvektorn utelämnas som vanligt. Vid j+k = 3 och y = H har vi x = i−3m. Endast i = 1 ger en sådan pol i den inversa längden. T(0,1,2) är noll eftersom startvektorerna −b och c har samma längd.

Vi måste kontrollera att T(1,1,2) verkligen är nollskild där. Sätt

```
L = m²+H²,  M = (1−m)²+H²,  N = (1−2m)².
V = T(1,0,2) = H² (1/L−1) (1/L−1/M) / 2.
T(1,1,1) = 2(2m−1)V.
3 T(1,1,2) = H V [ (4m−1)(1/L−1/(N+4H²))
                         − 2(2m−1)²(1/L−1/N) ].
```

Vid teststället är HV nollskilt och hakparentesen blir

```
−1/(2m−1) + 1/(8m−3) + 2(2m−1)/(4m−1) + 2 > 0.
```

När nästa a adderas får T(2,1,2) alltså en pol. Den enda vägen som för denna pol vidare är att addera ett a i taget, eftersom två eller fler a ensamma ger noll. Vid varje efterföljande steg är multiplikatorn nollskild. Övriga summander är reguljära på teststället. Polen finns därför kvar i U(1,2).

Spegling i y byter tecken på varje determinant. Följaktligen är U(2,1) = (−1)ᵐ U(1,2) och U(1,0) = (−1)ᵐ F. Bidragen i P₁ förstärker varandra. Varken P₂ eller D har pol där, och D är nollskild. Därmed har Cₘ en pol och kan inte vara identiskt noll. Detta avslutar beviset.

## Undantagen är mätbara i den exakta serien

När H ändras kontinuerligt är heltalsrelationen oförändrad. Kopplingarnas storlek ändras däremot. Tabellen visar samtliga positiva nollställen för C₁ och C₂. Siffrorna för H är avrundade. Endast vid den exakta roten gäller den högre ordningen.

| m | Kritiskt H ≈ | Vanlig ordning | Vid roten med ν > 0 | Vid roten med ν = 0 |
|---:|---:|---:|---:|---:|
| 1 | 0,932209374805 | 4 | 5 | 6 |
| 2 | 1,263034816178 | 6 | 7 | 8 |
| 2 | 3,271309300428 | 6 | 7 | 8 |

För m = 1 är exempelvis det kritiska H den enda positiva roten till

```
480 H⁸ + 2076 H⁶ − 1159 H⁴ − 581 H² − 256 = 0.
```

För ν > 0 gäller tabellen för alla positiva A,B. För ν = 0 har vi verifierat den för A = 4/5, B = 7/20. Vi antar 0 < φ < π. Mycket nära en rot kan den senare termen dominera ett praktiskt tidsintervall även när den tidigare termen matematiskt är nollskild. Varken rotvärdena eller tidsordningen i sig förutsäger storleken på en avvikelse vid långa tider.

## Så kan beräkningarna granskas

* **Första termen.** leading.py följer de kortaste tillåtna produkterna. sweep.py räknar med exakta bråk för m = 1…16 och gör dessutom en kontroll modulo primtalet 1 000 000 007 för m = 1…256 vid H = 2. Alla berörda nämnare är inverterbara och samtliga 256 rester för Cₘ är nollskilda. En nollskild rest bevisar att det rationella talet är nollskilt. En nollrest hade krävt ytterligare undersökning.
* **Geometrin.** geometry.py räknar separat över kroppen av rationella funktioner i H. Den använder ordnade par och tillåter ett extra viskositetssteg. För m = 1,2 isoleras samtliga positiva rötter med rationella intervall. Efter att potenser av H tagits bort är täljarna för Cₘ och Jₘ relativt prima. Därmed är Jₘ skild från noll vid varje positiv rot till Cₘ.
* **Oberoende kontroll.** full.py följer alla Fouriermoder som alstras till den efterfrågade tidsordningen, med båda tecknen och utan urval utifrån kortaste vägen. För m = 1…4 testar den faserna 0°, 90° och 180° i en ändlig kropp där det finns en kvadratrot av −1. Den kontrollerar graden, nämnaren och första avvikelsens koefficient mot den kortare beräkningen. För m = 1,2 kontrolleras även nästa koefficient.
* **Exakt utsläckning.** critical.py verifierar att de återstående täljarpolynomen för C₁ och C₂ är irreducibla över de rationella talen. För vardera polynomet väljs ett primtal och en rot g modulo primtalet. I den fulla rekursionen kontrolleras att inga använda nämnare försvinner där. Om en rationell funktion med dessa nämnare vore noll i en av de algebraiska rötterna, måste dess täljare vara delbar med minimalpolynomet och ge noll även i denna reduktion. Den nollskilda resten för nästa term utesluter det. Vid ν = 0 ger tidsgrad 4m+3 ingen andra fasharmonisk term, eftersom en extra startfaktor inte kan bilda ett par. Vid grad 4m+4 räcker en kontroll av 90° eftersom tredje fasharmoniska termen kräver grad 6m+4.

| m | Primtal | g | Rest för ledande kvotavvikelse, ν = 0 | Rest vid ν = 1 |
|---:|---:|---:|---:|---:|
| 1 | 1 000 000 009 | 409 925 364 | 674 681 592 | 366 383 162 |
| 2 | 1 000 033 | 181 807 | 663 355 | 63 477 |

### Kör själv

Testat med Python 3.11.9 och SymPy 1.14.0. Kör från den uppackade katalogen. Behåll Pythons kontroller aktiva. För 256 fall tar svepet längre tid än de övriga kontrollerna. De sparade JSON-filerna innehåller samma resultat.

```
python -m pip install -r requirements.txt
python experiments/depth/geometry.py
python experiments/depth/full.py
python experiments/depth/critical.py
python experiments/depth/sweep.py
```

## Vad har vi lärt oss om vågor och flöden?

Vågens faslag kommer från två linjärt överlagrade spegelbilder. Flödets kvot får samma början därför att de två kortaste vägarna till det uppmätta mönstret ger samma interferens. Först när fler fasberoenden kan slutas i en produkt med total vågvektor noll finns möjlighet att lämna denna lag. Den möjligheten kan också släckas av kopplingarnas styrkor.

Detta ger en regel för när en viss fas kan synas i ett visst mått. Ett annat mått kan ha en annan första term. Resultatet klassificerar inte turbulens, härleder inga rumsliga dimensioner och visar inte att systemen har samma fysik.

### Förhållande till tidigare arbete

- [Bürgisser m.fl., proposition 3.1 om invarianta monom och heltalskärnor](https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.32/LIPIcs.CCC.2021.32.pdf) ger den etablerade algebraiska bakgrunden till heltalsvillkoret.
- [Pauls, Matsumoto, Frisch och Bec](https://arxiv.org/abs/nlin/0510059) använder korttidsrekursion för Fourierkoefficienter i 2D-Euler. [Worthington, Dullin och Marangell](https://arxiv.org/abs/1505.01667) beskriver Fourierstrukturen på torusen.
- [Triad phase dynamics determine cascade direction in two-dimensional turbulence](https://arxiv.org/abs/2605.03049) studerar faser och energitransport i ett annat sammanhang.
- [dot-product-checks](https://github.com/izaxon/dot-product-checks/) är utgångspunkten. Den aktuella härledningen gäller en specifik mätning och en specifik familj av startdata. Arbetet är inte sakkunniggranskat. Litteratursökningen fastställer inte vetenskaplig prioritet.
