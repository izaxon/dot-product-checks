# Faller alla vågpaket lika?

Nej. I den här nätmodellen räcker det att vrida ett inre fasmönster ett kvarts varv för att ändra startaccelerationen. Två paket med exakt samma intensitet, energi och starthastighet får då olika rörelse i samma fält.

## Ett test som bara ändrar fasen

Vi gör två separata släpp på samma plats. Vardera paketet täcker fem gånger fem platser. Amplitudens belopp är produkten av samma profil längs båda axlarna, med värden (1, 3, 4, 3, 1)/6. Alla startamplituder är reella. Ett minustecken betyder ett halvt varvs fasskillnad. Ingen kant har någon ström vid start.

- **A** får minustecken i yttersta vänster- och högerkolumnen.
- **B** får minustecken i översta och nedersta raden.

Paketen har samma intensitet på varje plats. Antalet och styrkan av fasskillnaderna är lika, och därmed också energin, eftersom de längsgående vikterna är lika vid släppet. Bara riktningen i förhållande till fältet ändras. I första försöket förbereder vi tvärförbindelserna så att tanh q = F x lokalt, med F = 0,015 och x mätt från mitten. Fältet verkar genom exakt samma vågekvation som i [försök 16](geometry-waves.md). Det finns ingen direkt kraft på ett pakets centrum.

| Storhet | Paket A | Paket B |
|---|---:|---:|
| Startenergi inklusive nätet | 3,423496 | 3,423496 |
| Starthastighet | 0 | 0 |
| Startacceleration | 0,015 | 0,025 |
| Förflyttning vid t = 3 med återkoppling | 0,05869 | 0,09168 |
| Förflyttning vid t = 3 med låst fält | 0,06749 | 0,11248 |

**A får 60 % av B:s startacceleration.** I ett andra test växlar tecknet vid varje steg längs x respektive y. Då blir startaccelerationerna −0,025 och +0,025. Att ett särskilt fasmönster reagerar åt motsatt håll visar hur mycket nätets vågdynamik spelar in. Det innebär ingen slutsats om negativa fysikaliska massor.

## Varför spelar orienteringen roll?

För ett normerat paket med amplituder z och enhetsvikt på de längsgående kanterna, låt X vara tyngdpunkten för intensiteten längs fältet. Då ger den lokala strömmen över alla kanter i x-led

```
X′ = 2 Σ Im(zⱼ* zⱼ₊ₓ)
Dₓ = 2 Σ Re(zⱼ* zⱼ₊ₓ)
```

Stjärna är komplexkonjugering. Summan går över alla platser, även i tvärled. Ge vågen en liten fasändring exp(i k x). Derivatan av X′ med avseende på k vid noll är Dₓ. I [försök 14](inertia.md) använde vi en besläktad mätning med en cirkulär centrumkoordinat. Här använder vi en rät axel. När Dₓ är positiv definierar vi ett lokalt tröghetsmått 1/Dₓ. Det är en egenskap hos tillståndet i en viss riktning. Vi kan därför inte justera detta mått oberoende av vågen.

Tidsderivera samma ström vid släppet. Så länge de längsgående vikterna är ett, deras rörelse är noll och paketet ligger borta från randen tar de translationssymmetriska bidragen till accelerationen ut varandra. Den linjära potentialen −F x ger då exakt

```
X″(0) = F Dₓ
Dₓ = 2 − Σ |zⱼ₊ₓ − zⱼ|²
```

För A är Dₓ = 1 och tröghetsmåttet 1. För B är Dₓ = 5/3 och tröghetsmåttet 3/5. Den totala energin begränsar summan av bidragen i olika riktningar. Den bestämmer inte hur stor del som ligger längs fältet. En omedelbar fasändring, en andra differens av tyngdpunkten och den analytiska formeln bekräftar samma samband.

När man ökar hela vågens amplitud med en gemensam faktor i ett föreskrivet fält ändras inte den normerade rörelsen. Faktorn försvinner ur täljare och nämnare. Förändrad intern fas kan däremot ändra rörelsen även vid oförändrad norm.

## Samma avståndslag, olika acceleration

I nästa kontroll skapar en källa på en plats ett tredimensionellt fält. Mottagaren har samma två fasmönster som ovan och ligger i ett plan i 3D-nätet. Både källa och mottagare påverkar geometrin. Vi använder försöket utan lokal återställning, med koppling κ = 4, g = 12 och q = 0 vid yttergränsen. Vi löser först det olinjära jämviktsproblemet för tvärförbindelserna. De längsgående kanterna är odeformerade vid släppet. Eftersom intensiteten är samma i A och B är geometrin exakt lika vid start.

Vi mäter accelerationen mot källan med och utan källan och subtraherar. Tabellen visar den extra accelerationen multiplicerad med avståndet i kvadrat. En horisontell serie skulle följa 1/r² exakt.

| Avstånd | A × r² | B × r² | A som andel av B |
|---:|---:|---:|---:|
| 8 | 0,1501 | 0,2811 | 53,4 % |
| 16 | 0,1558 | 0,2786 | 55,9 % |
| 32 | 0,1578 | 0,2789 | 56,6 % |
| 64 | 0,1586 | 0,2793 | 56,8 % |

Anpassning till C/rᵅ vid de tre avstånden 16, 32 och 64 ger α = 1,987 för A och 1,998 för B. Med endast tre punkter är detta en beskrivning av intervallet. **Nära samma exponent garanterar inte samma styrka.** Ett motexempel räcker för att utesluta universellt lika startacceleration för godtyckliga paket i modellen.

Även källstyrkan hos mottagaren spelar roll om den själv ändrar geometrin. För en endimensionell femplatsprofil i 3D vid avstånd 64 och yttergräns 256 blir r² gånger den extra accelerationen 0,294, 0,260 och 0,161 när mottagarens totala intensitet är 0,0001, 1 respektive 4. **Då varierar det totala fältet** mellan släppen. Detta är ett test av återkoppling, inte en jämförelse i exakt samma fält.

## Hur beter sig spontant bildade paket?

Vi började med jämn intensitet på två ringar med 32 platser, motfas mellan ringarna och fasbrus med standardavvikelse 0,01. Den här gången kan geometrin föra signaler vidare redan under bildningen, med κ = 4 och lokal återställning μ = 1. Av 64 nya starter (frön 400–463) uppfyllde sju samma urval som i försök 14. Ett sjufönster skulle innehålla minst halva intensiteten vid varje mätning från t = 280 till 300 och den cirkulära koncentrationen vara minst 0,35 vid t = 300.

För att jämföra i ett gemensamt fält flyttade vi profilerna till en längre linje, normerade dem, tog bort medelhastigheten med en faslutning och ersatte deras tidigare geometri med samma lokala fält som ovan. Vid släppet användes μ = 0 och återkopplingen fick fortsätta. De sju starkaste sammanhängande platserna testades först. Som kontroll tog vi också med elva platser kring samma mitt och hela den ursprungliga ringen, öppnad mitt emot toppen.

| Behållen profil | Minsta Dₓ | Största Dₓ | Spann delat med medelvärde |
|---|---:|---:|---:|
| Sju platser | 1,756 | 1,836 | 4,45 % |
| Elva platser | 1,838 | 1,906 | 3,60 % |
| Alla 32 platser | 1,827 | 1,919 | 4,86 % |

Profilerna uppstod spontant. Förberedelsen inför släppet ändrar dem och tar bort nätets tidigare deformation. Resultatet gäller därför de överförda profilerna. Det återstår att testa hela självbildade objekt med deras egen geometri intakt.

## Kan ett finare nät ge nästan lika fall?

Vi håller ett yttre fält fast och jämför två släta Gaussprofiler med intensitetsbredderna 0,75 och 1,5. Vi halverar steglängden h och skalar den kinetiska operatorn med 1/h² så att vi jämför samma profiler i samma längdenhet. För varje släpp beräknas startaccelerationen direkt ur vågekvationens första och andra tidsderivata. Tabellen visar absolut skillnad i acceleration delad med F. Båda värdena för varje profil närmar sig 2.

| Steglängd h | Bara närmaste grannar | Även nästa granne |
|---:|---:|---:|
| 1 | 0,290541 | 0,127637 |
| 1/2 | 0,080495 | 0,010512 |
| 1/4 | 0,020653 | 0,000706 |
| 1/8 | 0,005197 | 0,00004494 |
| 1/16 | 0,001301 | 0,00000282 |

Det andra alternativet är en ändrad regel för den kinetiska delen, med vikterna 4/3 på första avståndet och −1/12 på andra. Då blir svaret 2 minus en tredjedel av den summerade kvadraten av vågens andradifferens. För en slät profil blir felet av ordning h⁴ i stället för h². Den negativa vikten ligger utanför den ursprungliga modellen med positiva förbindelser. Vi provade enbart ändringen i ett föreskrivet fält.

Det går inte att ta bort detta fel för alla vågtal med en ändlig uppsättning positiva kopplingar i en translationssymmetrisk kedja. För ett vågtal k blir svaret en summa av cosinustermer. Om cₗ ≥ 0 är varje bidrag till skillnaden från värdet vid k = 0 proportionellt mot cₗ l² (1 − cos(l k h)), alltså aldrig negativt. För de avklippta sjupunktsprofilerna ökade dessutom spridningen av samma startmått från 4,45 till 5,33 % med den ändrade regeln. Jämförelsen använder samma fasförberedelse som tidigare. En förbättring för släta vågor löser inte det allmänna problemet.

## Kontroller och reproduktion

I det tvådimensionella släppet följer vi 49 × 49 platser i dubbla skikt. Fältet är linjärt i mitten och vänder nära randen så att det kan fortsätta periodiskt. Vi kör med båda fältriktningarna och tar halva skillnaden i tyngdpunktsförflyttning. Det isolerar fältets bidrag. Vi löser med Runge–Kutta av fjärde ordningen och tidssteg 0,01 och 0,005. I den finare körningen med återkoppling är energins variation under 8 × 10⁻⁹. Startsvaret extrapoleras från de första två tidsstegen och avviker från Dₓ med mindre än 1,6 × 10⁻⁷. Med låst fält är den beräknade förflyttningen Dₓ (1 − cos(Ft))/F. Skillnaden mot simuleringen är under 2,1 × 10⁻⁹ platser genom t = 3.

I 3D använder vi en låda med rand vid ±512 för huvudtabellen. Vi räknar bara startaccelerationen. En separat lösning i en hel låda med 31³ inre platser bekräftar accelerationen från den reducerade metoden i samma lilla låda vid avstånden 8 och 16 med absolut fel under 3 × 10⁻¹⁵. I studien av spontana paket ändrades Dₓ med mindre än 5 × 10⁻⁷ när vi halverade steget. Samma sju starter valdes båda gångerna.

Kör följande i projektets rot med Python 3.11, NumPy 2.4.6 och mistune 3. Bilden kräver matplotlib. Med de lagrade mätningarna räcker de tre sista kommandona för kontroller och rapport.

```
$env:OPENBLAS_NUM_THREADS = '1'
$d = 'experiments/free_fall'
foreach ($s in 48,96) { python "$d/prepare.py" $s }
foreach ($s in 10,20) { python "$d/orientation.py" $s }
python "$d/source.py"
python "$d/profiles.py"
python "$d/refine.py"
python "$d/figure.py"
python "$d/check.py"
python "$d/build.py"
node "$d/check-report.cjs"
```
