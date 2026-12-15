# Kartlägg den dolda geometrin

Vi kunde uppskatta **32 okända deformationer** från vågens nettoflöde i en känd ring. På 96 slumpade kartor blev det samlade felet 0,0126 när värdena låg mellan −0,4 och +0,4. I ett annat, mer avgränsat test räckte som mest **sju adaptiva pulser** för att hitta två dolda förändringar bland 16 platser utan brus.

## Vad vet vi i förväg?

Vi känner till vilka platser som är grannar, modellens ekvationer och vågen vi skickar in. Vi söker tvärlänkarnas initiala deformationer q. Övriga länkar är från början odeformerade och alla länkar är i vila. Nätet rör sig och påverkas av vågen under mätningen. En avläsning ger bara ett tal, det sammanlagda flödet J.

**Varje puls kräver en ny start med samma dolda nät.** Vi kan förbereda olika vågor och styra många platser samtidigt. Resultaten gäller de villkoren. Att följa ett enda nät som aldrig återställs är en fortsatt öppen fråga.

## Hela kartan med två avläsningar per start

Vi drog 96 kartor med 32 oberoende tal ur en jämn fördelning mellan −0,4 och +0,4. Vi lade till oberoende normalfördelat mätbrus med standardavvikelse 0,000001 i J. Felet nedan är roten ur medelvärdet av de kvadrerade avvikelserna, RMSE.

| Metod för 32 okända q | Starter | Avläsningar | Extra förkunskap | Fel |
|---|---:|---:|---|---:|
| Två stående vågor, tidig avläsning | 64 | 64 | q på plats 0 | 0,32878 |
| Lokal våg, tidig avläsning | 64 | 64 | q på plats 0 | 0,02012 |
| Lokal våg, tidig avläsning | 64 | 64 | Antar noll medelvärde för tanh(q) | 0,04267 |
| Lokal våg, tidig och sen avläsning | 64 | 128 | Ingen känd nivå | **0,01259** |

För den sista metoden var 95 procent av de 3 072 absoluta platsfelen mindre än eller lika med 0,02487. Den svåraste enskilda kartan fick RMSE 0,02492. Resultaten visar vad som gick att uppnå med 64 starter. Minsta möjliga antal för 32 kontinuerliga värden är inte fastställt.

### Varför gick det bättre lokalt?

Sätt fⱼ = tanh(qⱼ). I första metoden börjar vi med en stående våg som är noll på varannan plats. Vi använder 16 ortogonala teckenmönster från en Hadamardmatris och deras motsatser. För varje tecken styrs överföringen mellan en fylld plats och den tomma grannen av en vinkel ±0,001 radianer. Vi byter sedan vilka platser som är tomma. Det ger sammanlagt 64 starter.

Flödets derivata i starten är en viktad summa av uttryck av formen

**fⱼ − (fⱼ₋₁ + fⱼ₊₁)/2.**

Detta är en diskret andraskillnad upp till tecken och skala. Långsamma variationer runt ringen ger mycket svaga signaler. När vi försöker återskapa dem förstärks bruset. Om bara de 16 tomma platserna är okända och de övriga har q = 0 går det bättre. Då gav 16 teckenmönster ett fel på 0,02184. Lika många enskilda pulser med samma överförda intensitet gav 0,02201.

I den lokala metoden förbereder vi i stället en våg på en plats i taget och roterar en liten del till nästa plats. Amplituderna på kanten blir cos θ och ±sin θ. Vi mäter med båda tecknen, vilket kräver två starter per kant. Vid start gäller exakt

**J̇(0) = ±sin(2θ) (fⱼ₊₁ − fⱼ).**

Det följer av att bara en grannprodukt är skild från noll och att den jämna delen av vågekvationen bevarar det totala flödet. Vi mäter vid tiden 0,05 och använder halva skillnaden mellan de två tecknens avläsningar. När vi dividerar med 0,05 sin(2θ) får vi en approximation till grannskillnaden. Vi löser sedan samtliga grannskillnader samtidigt med minsta kvadratmetoden. En förstaskillnad dämpar långa våglängder mindre än en andraskillnad.

### Vad avslöjar den andra tidpunkten?

Alla grannskillnader förblir identiska om vi lägger samma konstant till varje f. Den tidiga formeln ger därför 31 oberoende tal. Vi börjar med medelvärdet noll. Vid tiden 0,35 har nätet reagerat på vågen. Länkarnas respons beror bland annat på 1 − tanh²(q) och på återställningskraften. Nu kan två olika nivåer ge olika signaler.

Vi simulerar två närliggande nivåer, ±0,01 kring uppskattningen i f, och jämför med den senare avläsningen. Vi justerar nivån två gånger och korrigerar formen en gång från det tidiga svaret. Korrigeringarna använder bara de uppmätta flödena och den kända modellen. Dessa interna beräkningar kräver inga nya avläsningar. De tar beräkningstid.

**Ett svårare test** omfattade 24 kartor i fyra grupper kring −0,35, −0,20, +0,20 och +0,35. Ett nät i varje grupp var helt konstant. Gruppfelen efter båda avläsningarna blev 0,03555, 0,01394, 0,01144 och 0,01233. Vid konstant −0,35 uppskattades medelnivån till −0,3155. Den iterativa metoden är känslig för startgissningen. Vi har inte visat att varje tänkbar karta har en unik lösning.

## Två dolda förändringar och en skarp gräns

Här återgår vi till den stående vågen från [försök 22](weak-probe.md). Av de 16 tomma platserna har exakt två deformationen +0,3 eller −0,3. Placering och tecken är okända. Det ger 120 möjliga par gånger fyra teckenkombinationer, totalt 480 kartor.

Varje puls är en **samtidig rotation av 16 par** med samma vinkelbelopp och valfri riktning på varje par. Det är alltså en mätomgång med 16 styrda ingrepp. Flödets startderivata är proportionell mot skalärprodukten mellan pulsens tecken och kartans två tecken. Efter skalning finns tre möjliga svar, −1, 0 och +1. Vi använder den modellen för att planera nästa puls och kontrollerar sedan besluten med den fullständiga simuleringen vid tiden 0,05.

Den adaptiva algoritmen provar alla 32 768 mönster upp till ett gemensamt teckenbyte. Den väljer det mönster som minimerar summan av kvadraterna av de tre kvarvarande gruppstorlekarna. Vid lika sannolika kartor minimerar det hur många kandidater som i genomsnitt återstår efter nästa puls. Den fasta jämförelsen väljer samma mönster för samtliga ännu olösta grenar på varje nivå. Båda metoderna slutar när bara en kandidat återstår.

| Strategi | Medel utan brus | Max utan brus | Rätt vid σ = 0,000001 | Rätt vid σ = 0,000002 |
|---|---:|---:|---:|---:|
| Adaptiv | 6,179 | **7** | 99,827 % | 70,859 % |
| Fast ordning med tidigt stopp | 6,288 | 8 | 99,830 % | 70,398 % |

Vinsten i medeltal är liten. Fördelen här är främst att den längsta mätserien blir kortare. Vi har inte visat att åtta är optimalt för fasta mönster.

### Varför räcker aldrig sex i värsta fall?

Följ grenen där de två första svaren båda är noll. Varje plats har då fått ett par pulstecken. Bortsett från ett gemensamt teckenbyte finns bara två sorters teckenpar, lika eller olika. Två platser av samma sort kan ge noll i båda mätningarna på precis två sätt genom valet av de dolda tecknen. Antalet sådana fall är minst när grupperna är lika stora.

**Minst 2 × (28 + 28) = 112 kartor återstår.** Fyra ytterligare svar med tre alternativ vardera ger högst 3⁴ = 81 olika svarsserier. Det räcker inte. Därför behövs minst sju i värsta fall. Vårt adaptiva träd når sju och identifierar samtliga 480 kartor utan brus.

Beviset gäller binära pulsval med samma vinkelbelopp och tre svarsklasser. Det omfattar inte instrument som utnyttjar fler nivåer eller väljer kontinuerliga vikter fritt.

### Vad kostar mätningen?

Vi behåller samma pulsbelopp θ = 0,001. Den överförda andelen intensitet per start är sin²θ, ungefär en miljondel. Därmed minimerar den adaptiva strategin också den största sammanlagda överförda andelen i just den brusfria klassen med lika starka pulser. Andelarna avser separata starter. De beskriver inte ackumulerad störning i ett enda nät.

För att mäta påverkan jämförde vi med identiskt förberedda vågor utan rotation. Vid tiden 0,05 var den största uppmätta avvikelsen i intensitet cirka 1,03 × 10⁻⁶ för de adaptiva pulserna och 2,58 × 10⁻⁶ för de lokala. Vid tiden 0,35 nådde den lokala avvikelsen 4,48 × 10⁻⁵. Måttet är halva summan av de absoluta skillnaderna i platsintensitet. Vi provade en puls längs varje brusfri väg och en lokal start per slumpkarta. Kostnaden för att förbereda själva vågen och återställa nätet ingår inte.

## Kontroller och reproduktion

Vi använder RK4 med steg 0,005 och 0,0025. Halveringen ändrade inget uppskattat platsvärde på de 96 kartorna med mer än 5 × 10⁻⁹. Med samma mätbrus i jämförelsen kan vi isolera tidsstegsfelet.

Vi kontrollerade alla 480 beslutsvägar för vardera strategin. Gränserna för att tolka ett svar som negativt, noll eller positivt sätts mitt emellan de tre idealvärdena från startderivatan. Vi räknar sannolikheten för rätt svar med oberoende normalbrus kring varje simulerat flöde. Ett felaktigt val utesluter den sanna kartan. Därför är sannolikheten att hitta rätt exakt produkten av sannolikheterna för rätt vägval i denna modell. Tabellen visar medelvärdet över 480 lika sannolika fall. Pulsantalet gäller de brusfria vägarna.

Kör från projektets rot med Python 3.11, NumPy, matplotlib, mistune 3 och Node. Med lagrade mätningar räcker de fyra sista kommandona.

```
$d = 'experiments/tomography'
$env:OPENBLAS_NUM_THREADS = '1'
foreach ($s in 10,20) {
    python "$d/sparse.py" $s
    python "$d/dense.py" $s
    python "$d/edges.py" $s
    python "$d/offset.py" $s 2301 96
    python "$d/bias.py" $s
    python "$d/disturb.py" $s
}
python "$d/check.py"
python "$d/figure.py"
python "$d/build.py"
node "$d/check-report.cjs"
```
