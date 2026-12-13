# Ett rum ur sju tripplar

**Åtta Fourierpar räcker för att bestämma en plan geometri ur en komplett lista över vilka tripplar som har tre nollskilda kopplingskoefficienter.** Vi behöver veta vilka namn som ingår i varje trippel. Vi behöver varken rangordna namnen, peka ut summan eller ange en enda koefficient. För den exakta observationsregel som används här är åtta också det minsta möjliga antalet komponenter i ett system med minst en sådan trippel.

## Vad innehåller en observation?

Vi antar den periodiska, tvådimensionella flödesmodellens kopplingslag. En komponent är ett oordnat par {p, −p} av motsatta, nollskilda vågvektorer. Paren har namn och är olika. Tre namn kommer med på listan precis när följande villkor gäller samtidigt.

1. Det går att välja tecken så att p + q = k.
2. Vektorerna är inte parallella.
3. De tre längderna är parvis olika.

Vi kallar en sådan trippel **fullt kopplad**. I den reella modellen med amplituder normaliserade som virvelstyrka delad med vågtalets längd har en isolerad trippel koefficienterna

```
u = |p|²,   v = |q|²,   w = |k|²
g = det(p,q) / √(uvw)
(A, B, C) = g (v−w, w−u, u−v)
```

Därför räcker det att veta om alla tre koefficienterna är nollskilda. Om två längder är lika kan de andra två leden fortfarande överföra energi. En frånvarande trippel betyder heller inte att en amplitud är noll i ett visst ögonblick. Listan handlar om de isolerade kopplingslagarna, oberoende av startvärdena.

Med bestämd geometri menas att alla relativa längder och vinklar mellan oorienterade vektorer är bestämda. Gemensam rotation, spegling, skala och byte av representant p ↔ −p för varje namn saknar betydelse. Vi tillåter godtyckliga reella plana vektorer och kräver ingen förutbestämd kvadratisk låda.

## Beviset för åtta komponenter

All indata är de åtta namnen och den här listan, där bokstävernas ordning inom varje trippel saknar betydelse.

```
ABG    BCG    CDG    CEH    DEG    DFH    EFG
```

### 1 · Återskapa additionen

B och G är oberoende, eftersom de ingår i ABG. När två vektorer p och q är kända finns bara två möjliga tredje par, representerade av p + q och p − q. Vi kan välja tecknen så att A = B + G. Då måste C = B − G eftersom A och C är olika. Nästa steg ger D = B − 2G, sedan E = B − 3G och F = B − 4G. Varje gång är det andra alternativet redan upptaget.

Genom CEH måste H vara antingen 2G eller 2B − 4G upp till tecken. DFH tillåter 2G eller 2B − 6G. Endast 2G är gemensamt. Alla åtta ligger därmed i samma tvådimensionella spann. Detta gäller även om vi från början tillåter fler dimensioner för additionen och kräver att en observerad trippel är icke-parallell.

Additionerna överlever varje inverterbar linjär avbildning. De bestämmer alltså ännu inga vinklar. Detta visar också varför informationen om vilka andra tripplar som saknas är avgörande.

### 2 · Använd de två luckorna

När vi räknar upp samtliga icke-parallella additionsmöjligheter hittar vi nio. Två saknas i den kompletta inlistan, ACH och BDH. Båda måste innehålla minst två lika långa vektorer. Skriv |G| = 1 så att |H| = 2.

- I ACH kan C och H inte ha samma längd, eftersom CEH finns med. Alltså är |A| = |C| eller |A| = |H|.
- I BDH kan D och H inte ha samma längd, eftersom DFH finns med. Alltså är |B| = |D| eller |B| = |H|.

Anta |A| = |H|. Om |B| = |H| skulle ABG falla bort. Då måste |B| = |D|, vilket för D = B − 2G ger B·G = 1. Men |A|² = |B+G|² = 4 ger då |B|² = 1. Det motsäger BCG och oberoendet.

Alltså är |A| = |C|. Identiteten

```
|B + G|² − |B − G|² = 4 B·G
```

ger **B·G = 0**. Nu är |D|² = |B|² + 4, så bara |B| = |H| återstår. Därför är **|B| = 2 |G|**.

Vi har återfått en rät vinkel och ett längdförhållande på 2 till 1. I basen B,G blir matrisen av skalärprodukter diagonal med värdena 4 och 1.

| Namn | A | B | C | D | E | F | G | H |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| x | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 0 |
| y | 1 | 0 | −1 | −2 | −3 | −4 | 1 | 2 |
| Längd² | 5 | 4 | 5 | 8 | 13 | 20 | 1 | 4 |

Insättning ger precis de sju angivna tripplarna. Alternativa basval i koden kan ge andra koordinater och andra matriser för samma geometri.

## Varför sju komponenter inte räcker

Detta är ett datorassisterat bevis inom den angivna modellen. Övre gränsen ovan kan kontrolleras för hand. Den undre gränsen använder en ändlig uppräkning med heltal. Den gäller antalet komponenter, inte minsta antal mätningar eller bitar.

**Första reduktionen.** Om listan är osammanhängande kan en del skalas relativt resten. En generisk liten ändring undviker nya exakta summor mellan delarna. Vi behöver därför bara undersöka sammanhängande listor.

Välj för varje synlig trippel de tecken som gäller i en tänkt realisering. Varje ekvation ger en rad med tre tecknade ettor. Om raderna har rang r på n namn är det formella vektorrummets dimension d = n−r. En realisering i planet fås genom en linjär avbildning av de formella vektorerna. Här krävs d ≥ 2. Minst en trippel har oberoende bilder.

Låt T vara alla icke-parallella tecknade additionsmöjligheter som redan är tvingade i detta formella rum, räknade en gång per oordnad trippel. Den observerade listan E är en delmängd av T. För entydighet krävs

```
r ≤ antal(E) ≤ antal(T) − 2.
```

Den första olikheten följer av rang. För den andra, anta att högst en tvingad trippel saknas. Om d = 2 kan vi variera den positiva matrisen av skalärprodukter, efter skalnormalisering i två parametrar. Högst ett villkor om lika längder måste bevaras. En enda sådan linjär ekvation lämnar en kontinuerlig familj. Om d > 2 kan vi hålla de två oberoende formella vektorerna i den eventuella saknade trippeln fasta och variera avbildningen på ett komplement. Detta bevarar luckan även om bilderna är parallella. Alla synliga tripplar förblir synliga vid små ändringar. Oavsiktliga summor som inte är tvingade kan undvikas, eftersom det bara finns ändligt många tecknade summor och vi börjar med en giltig realisering. Formellt parallella tripplar förblir parallella. Det finns därför en variation som ändrar den relativa geometrin.

### Den ändliga sökningen

Skriptet lower.py använder följande steg.

1. Börja med två formella basvektorer och deras summa. Varje sammanhängande lista med minst en trippel medger detta val efter teckenbyten och omnumrering.
2. En ny observation som träffar två kända namn kan föra in deras summa eller differens. Om den bara träffar ett känt namn inför vi en ny fri basvektor och dess summa med det kända namnet. De två nya namnen kan teckenväljas så att detta räcker. Upprepa till högst sju namn. Övriga ekvationer mellan redan kända namn kan vänta.
3. Lägg till oberoende ekvationer mellan befintliga namn genom att ta kvoten med varje möjlig tecknad trerelation. Koden eliminerar en koordinat genom heltalsmultiplikation. Den stannar före dimension ett. En nollvektor eller två identiska par kan inte repareras av ytterligare kvoter. De grenarna förkastas.
4. Räkna upp alla delmängder av T som uppfyller olikheten och täcker namnen. Det gör inget om detta inkluderar extra fall. Sortera om namnen efter grad och pröva alla permutationer inom varje gradgrupp.

Antalet startkonfigurationer är 2 908. Sökningen besöker 52 288 fall inklusive upprepningar. För tre till sex namn överlever inget efter gallringen. För sju namn återstår 17 olika listor upp till omnumrering.

| Utfall för de 17 listorna | Antal |
|---|---:|
| Ingen tillåten plan realisering | 5 |
| En kontinuerlig familj av geometrier | 8 |
| Två explicit verifierade alternativ med olika längdförhållanden | 4 |

För de fyra sista finns heltalskoordinater i witnesses.json. Dessa räcker som motexempel oavsett om ännu fler lösningar finns. I övriga 13 fall går det att generera alla namn ur ett par. Då kan vi gå igenom alla summor och differenser och lösa det återstående problemet exakt enligt nästa avsnitt.

### Hur sökningen efter längder fungerar

Fixera ett startpar som formell bas och välj tecken så att det tredje namnet är summan. Detta tar bort friheten att byta tecken på en enskild representant och att göra ett gemensamt linjärt basbyte. För varje följande namn prövas alla tillåtna summor och differenser som ännu inte är upptagna. Krav från flera tripplar skärs med varandra. Denna del av lösaren kräver att ett startpar kan nå alla namn. De fyra explicita motexemplen ovan täcker de återstående fallen i minimibeviset.

För varje möjlig konfiguration blir kvadrerade längder linjära uttryck i tre okända tal.

```
|p|² = a x² + 2b xy + c y²,    a > 0,    ac > b².
```

Varje synlig trippel förbjuder tre likheter. Varje lucka bland tvingade tripplar kräver minst en av tre likheter. Efter skalnormalisering är varje likhet en linje. En isolerad lösning måste vara skärningen mellan minst två olika linjer. Vi prövar samtliga sådana skärningar och kontrollerar även om en hel linje eller ett öppet område fungerar. Samma lucka räknas bara en gång även om alla tre längderna är lika. Besluten kräver bara heltalsaritmetik.

## Återspelning av de tidigare försöken

Vi slumpade om namnen med frö 422 i tre av projektets tidigare urval. Den separata lösaren fick bara antalet namn och den kompletta oordnade listan över fullt kopplade tripplar. Koefficienterna beräknades från den tidigare modellen för att skapa testdata. Det är ett syntetiskt test med känd kopplingslag.

| Fourierpar | Visade tripplar | Dolda additionsmöjligheter | Luckor förklarade av bästa alternativa geometri med samma additionsstruktur | Återskapade reella koefficienter |
|---|---:|---:|---:|---:|
| 19 | 46 | 4 | 2 | 150 |
| 47 | 336 | 27 | 15 | 1 089 |
| 100 | 1 565 | 112 | 46 | 5 031 |

I alla tre fallen blev additionsstrukturen entydig redan innan luckorna användes. Geometrin förklarade sedan alla luckor. Efter en enda längdkalibrering stämde alla längder och absolutbeloppen av samtliga parvisa skalärprodukter. Detta omfattar 4 950 parvisa kontroller i det största fallet.

För att återspela **den reella modellen** använde vi dessutom tecknet på en nollskild kopplingskoefficient för att välja orientering. Den gamla modellen gav startamplituderna. Båda fick samma viskositet 0,03, steglängd 0,005 och sortering av tripplar. Alla koefficienter inklusive nollorna stämde exakt. Största relativa skillnad i tillstånden var noll i alla tre fallen över 600 tidssteg. Det är en reproduktion av den diskreta modellen. Orientering, fysisk skala och starttillstånd ingick inte i den blinda återvinningen. En godtycklig komplex fas per komponent skulle kräva ytterligare information.

### Vad hände med bevarandelagarna?

För odämpade reella amplituder är en diagonal kvadratisk summa med vikter h bevarad för alla tillstånd precis när varje trippel uppfyller

```
(v−w) hᵢ + (w−u) hⱼ + (u−v) hₖ = 0.
```

Det följer genom att derivera summan. Olika oordnade tripplar ger olika kubiska monom. Konstanta vikter och kvadrerade vågtalslängder uppfyller båda villkoret. I åttafallet och de tre större fallen är rangtalen 6, 17, 45 respektive 98. En nollskild minor modulo ett primtal ger en undre gräns för rangen. De två kända oberoende lösningarna ger samma övre gräns. Inom denna klass är alltså alla bevarade summor linjärkombinationer av energi och enstrofi. Tecknade additionsrader och rader för bevarandelagar är olika matriser.

## Ett enda fel kan ändra slutsatsen

Om CEH saknas i den lilla listan finns en annan konstruktion. Välj s = 2 eller 3 och låt A, B, C, D, E, F, G, H ha följande representanter i ordning.

```
(s,3) (s,2) (s,1) (s,0) (−s,1) (−s,2) (0,1) (−2s,2)
```

Båda ger exakt de sex återstående tripplarna, medan |D|/|G| skiljer sig. Om en koppling bara är för svag för att synas är frånvaron alltså ett osäkert villkor. Även en godtyckligt liten förändring av exakta längdlikheter kan ändra listan. Ingen robusthet mot mätbrus följer av beviset.

## Reproducera

Kör från den uppackade katalogen. Testat med Python 3.11 och Node.js 26. Inga externa paket behövs. Behåll Pythons kontroller aktiva.

```
python experiments/recover/minimum.py
python experiments/recover/lower.py
python experiments/recover/tests.py
python experiments/recover/generate.py
python experiments/recover/recover.py
node experiments/recover/check.mjs
```

Skriptet minimum.py söker ett litet exempel som kan genereras från ett par. lower.py testar den undre gränsen även för listor som kräver fler startnamn. tests.py varierar namnen 100 gånger och kontrollerar motexempel. generate.py skiljer den synliga listan input.json från facit truth.json. recover.py läser bara den synliga listan. check.mjs jämför med den tidigare rotationskoden efteråt.

### Avgränsning och bakgrund

Att analysera triader och bevarandelagar med linjär algebra är etablerat. Se [Harper, Bustamante och Nazarenko](https://arxiv.org/abs/1212.3156). För den tvådimensionella virvelekvationen och när ett par saknar överföring, se [Elgindi, Hu och Šverák, avsnitt 5](https://arxiv.org/abs/1511.02530). [Projektet på GitHub](https://github.com/izaxon/dot-product-checks/) är utgångspunkten för testfallen.

Det särskilda resultatet här gäller en fullständig binär observation per oordnad trippel av märkta Fourierpar. Det säger inget om minsta antal komponenter i naturen, rumtidens dimension eller hur man återställer geometri ur godtyckliga nätverk. Beviset har inte granskats oberoende och litteratursökningen fastställer inte vetenskaplig prioritet.
