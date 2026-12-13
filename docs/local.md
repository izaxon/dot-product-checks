# Kan kopplingarna räknas fram?

Ja, i båda försöken. Vi kan gå ännu ett steg. En av flödets egna tripplar kan utföra vågens rotationer. Den tredje komponenten håller då takten medan de andra två växlar amplitud.

## En trippel som blir en vågrotation

Välj tre vågvektorer ur försöket med 100 komponenter. De anger hur snabbt ett mönster varierar i två riktningar.

`p = (1, 2)    q = (−1, 2)    k = (0, 4) = p + q`

Vektorerna har kvadrerade längder 5, 5 och 16. Kalla deras reella amplituder X, Y och Z. För just den här isolerade trippeln ger flödeskoden

```
dX/dt = −2,2 Y Z
dY/dt =  2,2 X Z
dZ/dt =  0
```

Därför rör sig (X, Y) på en cirkel med konstant vinkelhastighet 2,2 Z. När Z = 1 kan vi använda samma trippel för varje par av reella tal i vågsimuleringen. Ett negativt Z vänder rotationen. I ett helt flöde kan andra tripplar samtidigt påverka Z.

**Så testades det.** För en vågkoppling mellan i och j roteras först (Reᵢ, Imⱼ), sedan (Reⱼ, Imᵢ). Vi bytte ut båda mot flödets implicita mittpunktssteg med samma fasta tredje värde. Mittpunktsmetoden vrider med vinkeln 2 atan(2,2 Δt / 2). Därför måste vi välja Δt = 2 tan(θ/2) / 2,2 för att exakt få den begärda vinkeln θ i exakt aritmetik. Det är en kalibrering av ett numeriskt steg.

| Dubbelspalt 32³ | Största relativa L²-fel i fältet | Största absoluta L¹-fel i förlusterna |
|---|---:|---:|
| Centrerad | 1,317 × 10⁻¹² | 1,411 × 10⁻¹² |
| Förskjuten och lutad | 1,316 × 10⁻¹² | 1,347 × 10⁻¹² |

Maxima över samtliga 1 200 steg per fall mot vanliga rotationer. Förlustfelet summerar avvikelser i både detektor och utflöde. Spalterna, ordningen, absorptionen och valet av θ kommer fortfarande från vågmodellen. Resultatet visar en gemensam lokal beräkning. Vi har varken härlett vågekvationen ur Navier–Stokes eller simulerat ett fritt flöde som självt bildar en dubbelspalt.

## Hur ett par hittar sin tredje komponent

Vågen lägger en enhetsvektor till en position och kontrollerar att båda cellerna är öppna. Flödet lägger ihop två vågvektorer och kontrollerar att summan finns i den valda mängden. I båda fallen gör vi ett steg i ett heltalsgitter. Vad en adress betyder skiljer sig mellan rumskoordinater och frekvenser.

I flödet får vi en koppling när k = p + q finns och D = pₓqᵧ − pᵧqₓ är skild från noll. Vi räknar varje oordnat par en gång i det valda halvplanet. För reella fält representerar varje sådan komponent även sin negativa frekvens genom komplexkonjugering. En lagrad komponent med amplitud noll kan väckas. En utelämnad komponent ingår över huvud taget inte i modellen.

### Vad bestämmer lagen?

För en translationssymmetrisk bilinjär operation på Fourierfunktioner måste två ingångar med fasfaktorer exp(i p·a) och exp(i q·a) ge en utgång med deras produkt för varje förskjutning a. Den enda möjliga utgående frekvensen är p + q, om uttrycket är skilt från noll.

Anta dessutom att operationen är antisymmetrisk och följer produktregeln i båda argumenten på hela Fourieralgebran. Då gäller c(p,q+r) = c(p,q)+c(p,r) för koefficienten framför den utgående Fourierfunktionen. Samma sak gäller första argumentet. Expansion i basen (1,0), (0,1) ger då exakt c(p,q) = α D. En enda konstant α återstår. Detta gäller före projektionen på en ändlig mängd. Produktregeln behöver inte överleva när frekvenser tas bort.

För 2D-flödet använder vi virvelfunktionen i Fourierform, amplituder normaliserade som ωₚ / |p| och den tidigare modellens tecken och tidsskala. Med u = |p|², v = |q|², w = |k|² blir den reella delen av beräkningen för en reell trippel

```
g = D / √(uvw)
(A, B, C) = g (v−w, w−u, u−v)
(dX/dt, dY/dt, dZ/dt) = (A YZ, B ZX, C XY)
```

Energin X²+Y²+Z² och enstrofin uX²+vY²+wZ² bevaras i den odämpade trippeln eftersom A+B+C = uA+vB+wC = 0. När vikterna inte alla är lika bestämmer dessa två krav en riktning för (A,B,C). Skalan g kräver mer information. För komplexa amplituder använder koden den tidigare uppdelningen i tre reella projektioner per trippel.

**Ett motexempel.** Med p = (1,0) och q = (1,2) har både (2,2) och (−2,2) vikten 8. Bara (2,2) är summan. Energi och enstrofi ser exakt samma vikter i båda fallen. Det är alltså riktningen, symmetrin och den tillåtna mängden som kompletterar bevarandelagarna. En ensam amplitud kan inte avgöra vilka andra komponenter som finns.

## Sju rader ersätter 1 677 tripplar

I det tidigare urvalet med 100 komponenter är alla heltal mellan respektive rads gränser med.

| y | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Minsta x | 1 | −6 | −9 | −8 | −10 | −8 | 1 |
| Största x | 7 | 5 | 10 | 8 | 10 | 6 | 8 |
| Startindex | 0 | 7 | 19 | 39 | 56 | 77 | 92 |

Om p = (x,y) och q = (s,t) ligger summan på rad y+t. Skär intervallet för s på rad t med intervallet på rad y+t förskjutet med −x. Hoppa över parallella par och dubbletter. För varje kvarvarande s är indexet för summan direkt start[y+t] + x + s − min[y+t].

Två gränser och ett startindex per rad tar **21 byte** i tre typade arrayer. Startindex kan också beräknas ur radlängderna. Då räcker 14 byte för gränserna. Den körda varianten använder 21. Dessa tal avser enbart geometrin. Tillstånd, vikter, dämpning, temporära variabler och JavaScripts objektkostnader tillkommer. Som jämförelse skulle en rak tabell med tre enbytesindex per trippel ta 5 031 byte före koefficienter. Det är en beräknad jämförelse och ingen mätning av processens minne. Rader med inre hål avvisas av koden.

För vågen genereras alla 91 414 grannpar från axel, paritet, vägg och öppningar. Tidigare indexarrayer tog 365 656 byte, nu finns inga lagrade par. Koden är specialiserad för standardspalterna på 32³. Förberedelsen av starttillstånd och förluster använder fortfarande den ursprungliga geometrin.

## Ett exakt optimum när ordningen måste bevaras

Om vi vill behålla det gamla indexet för varje komponent kan vi i stället ge varje vågvektor en adress i en ändlig grupp. Sökningen gäller alla additiva avbildningar av heltalsplanet med ändlig bild. Vi kräver olika adresser för olika valda vektorer. Den strikta varianten kräver dessutom att varje icke-parallellt par med en upptagen summaadress verkligen har den vektorn som summa. Den kontrollerade varianten får jämföra koordinater vid en träff.

| Komponenter | Tripplar | Minst antal adresser, strikt | Minst antal, med kontroll | Strikt adressformel |
|---|---:|---:|---:|---|
| 19 | 50 | 55 | 19 | (x − 17y) mod 55 |
| 47 | 363 | 139 | 50 | (x + 15y) mod 139 |
| 100 | 1 677 | 330 | 121 | (x + 28y) mod 330 |

För 100 komponenter fungerar (x − 19y) mod 121 med koordinatkontroll. De två adresstabellerna med koordinater och förberäknade adresser tar 730 respektive 421 byte. Tabellen över minsta antal adresser gäller dessa exakta urval, även när de används med andra amplituder. Radmetoden ovan arbetar på ett annat sätt och omfattas inte av gränsen.

### Varför sökningen är fullständig

Kärnan hos varje sådan avbildning är ett delgitter. Ta minsta positiva horisontella steg a och minsta positiva höjd d i gittret. Reducera x-koordinaten vid höjd d modulo a till b. Då är (a,0) och (b,d) en entydig bas av denna form. Subtrahera först multipler av (b,d), sedan av (a,0). Kvar blir exakt ad möjliga rester. Därmed räcker det att pröva varje faktorisering av adressantalet ad och varje heltal 0 ≤ b < a. Adressantal under antalet komponenter är omöjliga genom lådprincipen.

Vi förbjuder att någon icke-noll skillnad p−q hamnar i kärnan. I strikt läge förbjuder vi även varje icke-noll p+q−k för undersökta par och valda k. Detta är nödvändigt och tillräckligt. Den strikta sökningen för 100 komponenter prövade 81 780 kärnor från 100 till och med 330 adresser. Precis en fungerade. Entydigheten gäller kärnan, adresserna kan döpas om. En andra implementation kontrollerade resultaten genom att faktiskt slå upp summorna. Förberedelsen är en separat sökning som kan bli dyr för stora urval.

## Vad kostar det att räkna fram kopplingarna?

Median i mikrosekunder per tidssteg, nio mätningar efter två uppvärmningsomgångar i Node.js 26.5.1 på Windows x64. Varje kolumn mäter själva stegen. Anpassning av ordning och sökning efter adresser ligger utanför tiden.

| Fall | Lagrad lista | Strikt | Kontroll | Sju eller färre rader | Lagrad i radordning |
|---|---:|---:|---:|---:|---:|
| 19 reella | 2,28 | 4,82 | 5,01 | 3,54 | 2,28 |
| 47 reella | 12,87 | 30,72 | 31,72 | 21,46 | 12,95 |
| 100 reella | 65,46 | 185,96 | 203,22 | 108,30 | 62,27 |
| 100 komplexa | 479,23 | 684,28 | 708,90 | 569,94 | 460,58 |

Vid samma ordning gav alla tre metoder bitidentiska tillstånd efter varje steg samt identisk förlustbokföring, 600 steg med Δt = 0,005 och viskositet 0,03. Radmetoden ändrar ordningen i 100-fallen. Jämfört med den gamla ordningen blev det största relativa L²-felet då 2,33 × 10⁻⁶ eller mindre efter återställning av index. Vid noll viskositet var den största relativa driften i energi eller enstrofi under 200 steg framåt och 200 bakåt mindre än 6,60 × 10⁻¹⁴. Det relativa återgångsfelet låg under 3,55 × 10⁻¹⁴.

Vågens lagrade lista tog 786 µs per steg, genererade par 1 121 µs. Båda gav bitidentiska tillstånd under 1 200 steg med Δt = 0,06 i vardera testet. Den separata körningen med flödestrippeln ingår bara i noggrannhetstestet. Tiderna är lokala och kan variera. Jämförelsen gäller den tidigare rotationsmetoden, inte en exakt lösning av den kontinuerliga fysiken.

## Reproducera

Packa upp och kör från rotkatalogen med Node.js 26. Inga externa paket behövs.

```
node experiments/local/test.mjs
node experiments/local/run.mjs
node experiments/local/bridge.mjs
```

Testet verifierar minimisökningen, alla kopplingar i de tre urvalen, motexemplet och 150 extra radgeometrier. Nästa kommando skriver om experiments/local/results.json med lokala tider i millisekunder per steg. Flödets tidsserier följer tabellens kolumnordning, de tre geometrimåtten följer ordningen strikt, kontroll, rad. Det sista kommandot skriver om experiments/local/bridge.json.

## Matematisk bakgrund

Fourierformen av Eulers ekvationer och Hermites normalform är etablerade verktyg. De numeriska försöken och de ändliga minimisökningarna ovan gäller detta projekt. Ingen allmän nyhetsprioritet görs gällande.

- [Dullin, Marangell och Worthington, om Poissonstrukturen för 2D-Euler, avsnitt 2](https://arxiv.org/pdf/1505.01667)
- [Hermites normalform och uppräkning av delgitter](https://arminstraub.com/downloads/math/hermitenormalform.pdf)
- [Projektets källkod på GitHub](https://github.com/izaxon/dot-product-checks/)
