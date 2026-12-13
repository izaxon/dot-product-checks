# 06 · Kan flödet självt ge vågens kopplingar?

**I ett särskilt valt startläge får vi en approximation till en fri gittervåg.**
Vi låter ett tvådimensionellt flöde utvecklas fritt och läser av en liten störning i dess frekvensspektrum.
Den sprids ungefär som vågen i [försök 05](birth.md). Kopplingar och rotationsvinklar matas aldrig in i flödessolvern.
En passiv markör som bara följer det ursprungliga hastighetsfältet ger nästan samma resultat.
Transport räcker alltså för att förklara mycket av likheten i dessa fall.

I [04](local.md) bestämde vågmodellen vilka par som skulle roteras och med vilken vinkel.
Här väljer vi i stället bakgrund, störning, tidsskala och hur vi avläser flödet.
Det är en avsiktlig konstruktion. Vi undersöker hur väl den fungerar och var den slutar fungera.

## Ett försök som går att upprepa

Kör från projektets rot med Python och NumPy. Testat med Python 3.12.16 och NumPy 2.3.5.

```sh
python experiments/unified/probe.py
python experiments/unified/check.py
```

[Simuleringen](../experiments/unified/probe.py) skriver över [mätningarna](../experiments/unified/results.json).
[Kontrollen](../experiments/unified/check.py) testar kopplingsformeln mot flödets numeriska derivata, granskar 19 körningar, jämför med en större vågreferens och kör om ett fall.
Kör med vanliga Python-inställningar så att assert är aktivt.

## Vad vi lade in

Vi använder samma [FFT-baserade flödessolver](../experiments/flow-structure-budget.py) som i 05, nu utan viskositet, medelflöde eller drivning.
Det ger periodisk 2D-Euler. Både bakgrund och störning får utvecklas. Alla negativa frekvenser har komplexkonjugerade värden.

- För en våg längs en rad sätter vi bakgrundens virvelkoefficient vid (0, 1) till i och störningens centrum till (m, 0).
- För en våg i ett plan lägger vi till −i vid (1, 0) och väljer centrum (m, m).
- En ensam startpuls har virvelamplitud ε = 0,01 vid centrum. För två pulser väljer vi punkterna ett steg till höger och vänster med amplituder ε/√2 och samma eller motsatt tecken.

Båda bakgrunderna är stationära på egen hand eftersom alla deras vågvektorer har längd ett.
Vågens koordinater är heltalsförskjutningar från störningens centrum i **frekvensplanet**.
Det vi kallar mittlinje ligger därför vid kₓ = m. Den är varken en vägg i vätskan eller linjen kₓ = 0 från 05.

## Varför uppstår grannkopplingen?

Använd den dimensionslösa tiden τ = mt. Betrakta en störning vid q = (x,y) nära centrum.
För ett oordnat Fourierpar p och q är koefficienten i virvelekvationen
det(p,q) (1/|q|² − 1/|p|²). Sätt in bakgrundens amplituder, inklusive de konjugerade.
I den del av derivatan som är linjär i störningen bidrar q till sina grannar med följande faktorer per enhet τ.

| Mål | Faktor gånger amplituden vid q |
|---|---|
| q ± (0,1) | i (x/m) (1 − 1/\|q\|²) |
| q ± (1,0) i planförsöket | i (y/m) (1 − 1/\|q\|²) |

För fasta förskjutningar från centrum går båda faktorerna mot i när m växer.
Det är samma lokala regel som för den fria vågen i 05, vars tidsderivata är i gånger summan av grannarnas amplituder.
Genom att enbart transportera en markör med bakgrundens hastighet försvinner faktorn (1 − 1/|q|²).
I radfallet är x = m längs hela raden. Där får den passiva markören exakt vågens grannregel före numerisk avskärning.
I planet varierar x/m och y/m när störningen sprids. Detta ger en konkret felkälla.

Formeln gäller linjäriseringen. Den fulla körningen behåller även störningens återverkan och alla upplösta icke-linjära termer.
Att enskilda koefficienter närmar sig i bevisar ingen generell felgräns för hela lösningen.

## Mätningar vid τ = 1

Vi jämför de komplexa amplituderna för en ensam puls, inklusive fas. Flödet är tvådimensionellt i båda kolumnerna.
Varje rad med större m följer flödet under kortare fysisk tid t = 1/m.

| m | Fel för våg längs en rad | Fel för våg i planet |
|---:|---:|---:|
| 8 | 2,1980 % | 17,635 % |
| 16 | 0,5517 % | 8,834 % |
| 32 | 0,1381 % | 4,419 % |
| 64 | 0,0345 % | 2,210 % |

Vid m = 64 i planet är avståndet mellan hela flödets störning och den passiva markören **0,0244 %**.
Den passiva markörens eget fel mot vågen är 2,2096 %. Längs en rad är markörens fel ungefär 0,0000025 %.
Utan bakgrund vid m = 32 i planet blir felet mot vågen 137,8 %. Ett normfel kan överstiga 100 %.

### Kan vi också få utsläckning?

Vid m = 64 och två pulser i planet mäter vi summan av amplitudkvadrater på mittlinjen i läsfönstret, relativt startpulsernas sammanlagda kvadratsumma.

| Starttecken | Fri våg | Flöde |
|---|---:|---:|
| Motsatta | 0 % genom symmetri | 0,00812 % |
| Lika | 66,5223 % | 66,4963 % |

Utsläckningen blir alltså nära men ofullständig. För båda startfallen är hela fältfelet cirka 3,12 %.
Ett litet fel på mittlinjen kan alltså sammanfalla med ett större fel i hela fältet.

### Var slutar jämförelsen fungera?

Vid m = 64 i planet ökar felet för en ensam puls till **8,83 % vid τ = 2**.
Den längre körningen använder ett större nät och samma steg i τ. Vid τ = 1 i denna körning är felet fortfarande cirka 2,21 %.
Det är ett korttidsförsök med en svag störning. Vi har varken visat en generell ekvivalens med kvantmekanik eller återskapat dubbelspaltens väggar, detektor och absorption.

## Så räknas felet

1. Beräkna den fria vågen på ett periodiskt 64 × 64-gitter med exakt tidsutveckling i Fourierbasen.
   Referensen är normaliserad till ett. Ingen amplitud eller fas anpassas i efterhand.
2. Subtrahera den ursprungliga bakgrunden från flödets virvelkoefficienter och dela med ε.
   Läs ett kvadratiskt fönster med radie min(16, m−2, ⌊(N−1)/3⌋−m) kring den positiva bärfrekvensen.
3. Summera kvadrerade komplexa skillnader i fönstret. Lägg till vågens kvadratsumma utanför fönstret
   och halva flödets kvadratsumma utanför båda speglade fönstren. Halveringen undviker dubbelräkning av konjugat.
   Ta kvadratroten. På detta sätt räknas bidrag från andra frekvenser som fel även när den inte syns i avläsningen.
   Måttet gäller virvelamplitud och skiljer sig från hastighetsnormen i 05.

Flödet använder RK4 med 48 steg per enhet τ, N = 3(m+12) per riktning och 2/3-regeln om inget annat anges.
Vid m = 32 i planet ändrade dubbelt antal tidssteg, N = 240 respektive tio gånger svagare puls
slutfelet med mindre än 10⁻⁷ i absoluta normtal var för sig. Största relativa driften i energi eller enstrofi
vid mätpunkterna var under 2,2 × 10⁻¹². Det begränsar numeriska felkällor i de testade fallen.

Nästa test är att hålla den fysiska tiden fast när m ökar och mäta hur länge både fas och utsläckning följer den fria vågen.
Det skiljer effekten av kortare observationstid från effekten av högre bärfrekvens.
