# 26A–G · Kan vågen själv skapa sina förutsättningar?

**20 december 2026** · [Interaktiv jämförelse](utan-motfas.html) · [Två matematiska gränser](26-math.md) · [Grundhypotes](foundation.md) · [Föregående försök](25z-result.md)

**Vågen skapade tillfälliga koncentrationer och förmedlade påverkan åt båda håll. Inga långlivade paket uppstod i de nya oförberedda starterna.** De tidigare tre träffarna återkom när vi återställde det dubbla nätet och fasordningen från 25Z. Samma startenergi, totalfält och intensitet per nod gav inga träffar med andra fasplaceringar i vår kontroll.

För den större frågan om rum finns en exakt begränsning. R kan inte skapa en länk eller ta bort en befintlig. Den kan ändra länkvärden och därmed vågens respons. På ett nät där alla har kontakt med alla räcker variationen i vikter inte för att koncentrera huvuddelen av en nods kopplingsstyrka till ett fåtal grannar.

För att se jämförelsen, spara [HTML-filen](utan-motfas.html) som råfil och öppna lokalt. Kurvorna visar en av de tre tidigare träffarna och sju valbara kontroller. Tabellen innehåller alla 64 fall i E och G.

## Vad tog vi bort?

Vi använde [samma R som i 25Z](25z-math.md) och startade med lika intensitet överallt, utan paket. I A–D slumpades faserna oberoende över hela cirkeln. Ingen position, riktning, kopierad halva eller föreskriven fasrelation användes. Ett komplext tal per nod utvecklades i kontinuerlig tid. Grannlistan var fast. Vi testade både alla-till-alla och glesa slumpnät för att skilja avsaknad av favoriserade grannar från avsaknad av regelbunden form.

[Plan A–D](26-protocol.md) och [svarsmåtten](26-response.md) låstes före respektive prov. [E–F](26-extension.md) följde på de korta topparna. [G](26-energy.md) lades till när vi såg att energin också ändrades. De två senare försöksplanerna är uppföljningar på redan observerade resultat.

## 26A–B · Samling från lika intensitet

Vi följde varje körning från tid 0 till 400 i 801 avläsningar. Målet var minst halva intensiteten på sju av 32 platser under 161 mätningar i rad, alltså 80 tidsenheter. På de glesa näten fylldes fönstret utåt från en nod i stigande hoppavstånd. Vid lika avstånd på det sista skalet fick de starkaste noderna förtur. Centrum fick flytta mellan mätningarna. Det är ett generöst test. Vi räknade också de starkaste sju helt oberoende av avstånd.

| Nät och lag | Starter | Högsta andel uppmätt | Längsta följd | Varaktiga träffar |
|---|---:|---:|---:|---:|
| Alla till alla, R | 8 | 44,39 % | 0 | 0 |
| Alla till alla, lika vikter L | 8 | 42,97 % | 0 | 0 |
| Alla till alla, frysta startvikter F | 8 | 77,50 % | 28 | 0 |
| Glesa nät, R | 32 | 70,07 % | 8 | 0 |
| Glesa nät, L | 32 | 65,45 % | 8 | 0 |
| Glesa nät, F | 32 | 66,25 % | 9 | 0 |

I A avser andelen de sju starkaste noderna. I B avser den en nod och dess sex närmaste grannar enligt hoppavstånd. Tabellen använder finaste tidssteg för R. Maxvärdena för andel och varaktighet kan komma från olika starter.

**26A.** Med fullständigt likvärdiga startlänkar fanns inga avlägsna platser i hoppavstånd. Frysta startvikter gav större tillfälliga toppar än den levande återkopplingen i vårt urval. Med helt tom grannlista eller exakt enhetligt fält blir högerledet noll direkt. [Beviset](26-math.md) skiljer mellan länkstyrka och vågintensitet.

**26B.** Vi parade 16 slumpnät med tre grannar per nod med 16 nät där hälften hade två grannar och hälften fyra. Samtliga hade 48 länkar. Paren fick samma startfält och matchades på spektralgap före simulering. Största gapskillnaden var 0,00502 avrundat uppåt. Vi återanvände inte tillväxtgränsen från 25Z, som härleddes i ett annat symmetriskt tillstånd.

Alla 32 glesa R-starter nådde någon gång hälften lokalt. Längsta följden på åtta mätningar spänner över 3,5 tidsenheter. Även med valfria sju noder var längsta följden bara 44 vid det finare steget. Medianandelen av tiden med en lokal träff, beräknad på provpunkterna, var 4,87 procent för R, 4,00 för L och 4,31 för F. Skillnaderna är beskrivande. Toppvärdet ensamt hade även gett en positiv berättelse om de linjära kontrollerna.

[Grafer och faser](../experiments/unpaired/graphs.json) · [Alla mätvärden A–B](../experiments/unpaired/free.csv)

## 26C · En knuff på en tillfällig topp

Eftersom ingen lång följd bildades kunde vi inte mäta en bestående koncentrations spontana färd. I stället använde vi den i förväg angivna reservmätningen vid första tillfälliga träffen i varje gles R-körning.

Vi knuffade fasen med motsatta tecken mellan centrum och dess starkaste granne. Startintensiteterna var oförändrade. Vi mätte ändringen i lokal ström jämfört med en motsatt knuff. I kontroll P spelades den ostörda vågens vikter upp vid varje delsteg. De knuffade kopiorna i P kan således inte ändra sina vikter.

| Villkor vid finare steg | R | Uppspelning P |
|---|---:|---:|
| Positivt omedelbart svar | 12/32 | 15/32 |
| Dessutom minst en fjärdedel kvar i snitt vid tid 8–10 | 4/32 | 1/32 |
| Alla strömkrav, inklusive positiv nettotransport | 0/32 | 1/32 |
| Fortsatt koncentration i alla tre kopior till tid 10 | 0/32 | 0/32 |

Det går alltså att framkalla en kortvarig riktad respons. Vi har inget positivt belägg för transport av ett sammanhållet paket i dessa försök. Det vore också fel att tolka frånvaron av en testbar långlivad topp som ett generellt motbevis mot rörelse.

## 26D · Ett fält kan svara åt två håll utan att innehålla två föremål

Vi sökte alla par av sammanhängande trenodsgrupper med minst tre hopp mellan gruppernas närmaste noder. Varje grupp skulle bära minst 25 procent vid 41 avläsningar i följd. I 30 av 32 glesa R-körningar hittades korta samtidiga toppar vid finaste steg. Längsta följden var två avläsningar. **Inget varaktigt par bildades.** I de två övriga fallen användes det ögonblick då den svagare gruppens andel var störst.

Vi vred fasen i A och mätte ändringen i B, sedan tvärtom. Måttet är största absoluta skillnaden mellan R:s och uppspelningens centrala fassvar i mottagargruppens totala intensitet under tio tidsenheter. Kravet var minst 0,01 per radian i båda riktningarna, också efter halverad knuff och halverat steg.

| Start för ingreppet | Klarar båda riktningarna | Median över 64 riktningar |
|---|---:|---:|
| Valda grupper vid mätögonblicket | 32/32 | 0,1104 per radian |
| Samma grupper vid ursprunglig jämn intensitet | 32/32 | 0,0738 per radian |

Största relativa ändringen i toppskillnad vid förfining var under 0,024 procent. Det är ett påvisbart bidrag från återkopplingen till signalöverföringen. Samma test gav utslag redan när ingen koncentration fanns. Vi kan därför inte tillskriva signalen någon särskild kraft mellan två objekt. Urvalet av toppar gör också medianerna olämpliga för en slutsats om orsaken till storleksskillnaden.

[Exakt mätdefinition](26-response.md) · [Mätvärden C–D](../experiments/unpaired/response.csv)

## 26E och 26G · Vad gjorde de gamla träffarna möjliga?

Vi återgick till 64 noder och fyra grannar per nod. Varje frö fick dels det tidigare dubbla nätet, dels ett nät slumpat utan kopior. Vi räknade de 14 starkaste noderna oberoende av avstånd. Ett uteblivet resultat utesluter därmed även alla sammanhängande fönster med 14 noder under samma observationsperiod. Vid exakt motfas i dubbelnätet motsvarar detta de sju starkaste nodparen i 25Z.

| Startfaser | Dubbelt nät | Slumpnät | Längsta följd på respektive nätfamilj |
|---|---:|---:|---:|
| 25Z:s ordning på samma nodnummer | 3/8 | 0/8 | 752 och 85 |
| Exakt samma fasvärden, omblandade | 0/8 | 0/8 | 82 och 65 |
| Oberoende faser över hela cirkeln | 0/8 | 0/8 | 63 och 69 |
| Justerade till samma energi och fältsumma som 25Z | 0/8 | 0/8 | 44 och 67 |

Tabellen visar finaste steg 0,0025. Alla tre referensträffarna återkom för frö 250903, 250904 och 250908. Hela följden av åtta uppmätta varaktigheter i den positiva kontrollen överensstämde med 25Z. De andra 56 fallen missade gränsen. De är kontroller på delvis samma nät och ska inte behandlas som 56 oberoende stickprov ur en gemensam population.

**Varför den fjärde raden behövdes.** På dubbelnätet höjde omblandningen medianenergin från 1,827 till 3,539. I G justerade vi därför faserna före starten tills både den komplexa summan och energin stämde med referensens värden. Alla 16 lösningar hittades vid första försöket. Största avvikelsen i något villkor var under $4,1\cdot10^{-12}$. På dubbelnätet blev normen av summan av de två halvornas fält 1,12–1,30, långt från noll vid exakt motfas. Faserna har här konstruerats med hjälp av grafen. Detta är en kontroll av globala startvärden, inte ett exempel på spontan uppkomst.

För de tre lyckade fröna har vi alltså ett direkt jämförelsefall på samma graf med samma intensitet överallt och samma globala bevarade tal inom numerisk precision, men en annan utveckling. Vi har stöd för att fasernas placering i förhållande till länkarna spelar roll. Vi har inte visat att exakt motfas är nödvändig. Redan [25Z](25z-result.md) gav träffar med en liten störning av motfasen.

[26E](../experiments/unpaired/ablation.csv) · [Matchning](../experiments/unpaired/fit.csv) · [26G](../experiments/unpaired/matched.csv)

## 26F · Två begränsningar som gäller för all tid

- **Kopplingarna.** Varje befintlig vikt ligger över ½ och högst på ett. På ett fullständigt 32-nodsnät kan sju av en nods grannar aldrig bära ens 37 procent av dess totala länkstyrka. Med invers vikt som längd ändras varje avstånd med mindre än en faktor två från hoppavståndet. En asymptotisk dimension definierad genom bollarnas tillväxt kan då inte ändras.
- **Faserna.** Den komplexa fältsumman bevaras. Startar alla med samma intensitet och inom ±15° från en gemensam fas kan 7 av 32 eller 14 av 64 noder aldrig samla mer än 46,32 procent. Det gäller på varje graf och för varje tid. Det är en annan startklass än de breda slumpfaserna i A–E.

[Härledningar och tillämpningsområde](26-math.md)

## Beslut mot H1

R klarar informationsöverföring, interferens och mätbar återkoppling. Vi har nu ett tydligt skäl att avsluta sökningen efter spontant bildade grannskap genom att bara vänta längre i R. Stödet för kopplingarna ligger redan i indata. Vi lämnar frågan om andra oparade starter kan ge paket öppen.

För att pröva den starkare idén om självskapat rum krävs att en ny lag kan ändra vilka relationer som är aktiva. Ett avgränsat nästa mål är en energibevarande lokal förändring av grannskapet som kan skapa stora avståndsskillnader från en jämförbar start, utan en utpekad ring eller två kopior. Behåll R som kontroll. Kräv därefter att samma lag faktiskt ger lokalisering före nya tester av rörelse och möten. Effektiv dimension och virveltransport återstår också för [H1](foundation.md). Ingen observation här identifierar en fysisk partikel.

## Reproduktion och felkontroller

[Kod och data](../experiments/unpaired/) finns på grenen `research/wave-flow`. Testat med Python 3.11.9, NumPy 2.4.6, NetworkX 3.6.1 och MSVC 14.44. Kör i `experiments/unpaired`. `python audit.py` granskar sparade resultat utan att behöva körningarnas binärfiler. Full körning i Developer PowerShell med C++17 följer nedan.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
python graphs.py
cl /nologo /O2 /EHsc /std:c++17 wave.cpp
.\wave.exe
python measure.py
python response.py
python ablation.py prepare
cl /nologo /O2 /EHsc /std:c++17 /DABLATION /Fe:ab.exe wave.cpp
.\ab.exe
python ablation.py
python energy.py prepare
.\ab.exe matched
python energy.py
python audit.py
python verify.py
python build.py
```

Med Node, Playwright och Chromium testar `node ui.cjs` den fristående sidan i 360 och 1080 pixlars bredd. `CHROME_BIN` kan ange webbläsarens sökväg. De stora mellanliggande binärfilerna skapas lokalt. Grafer, startvinklar, resultat per körning och jämförelsesidans kurvor ligger i repot.

- R integreras med RK4. L och F utvecklas via egenvärden och exakt fasrotation upp till avrundningsfel. Vikterna för R beräknas i tidsstegen med kubisk interpolation av en tabell. Största avvikelse i ett stickprov på 200 001 värden var $2,23\cdot10^{-16}$ avrundat uppåt. Mätningarna av energin använder den direkta Newtonlösningen. På den fullständiga grafen tar vi bort den konstanta medelkomponenten och en gemensam rotation av resten, och återställer båda före mätning. [Separat kontroll](../experiments/unpaired/verify.py) jämför sju banor vid tid ett med direkt Python-integration utan rotationsbytet. Största nodfel var under $1,47\cdot10^{-10}$.
- I A användes tidssteg 0,005 och 0,0025. I B användes 0,01 och 0,005. I alla fria A–B-körningar låg största drift i energi respektive norm under $3,68\cdot10^{-6}$ och $2,33\cdot10^{-6}$. I C–D låg normdriften under $5,02\cdot10^{-8}$ och energidriften för de autonoma kopiorna under $4,0\cdot10^{-9}$. Energin jämförs med värdet direkt efter respektive ingrepp. Drift i energi avser absolut ändring dividerad med det större av ett och startenergin.
- Tio av 48 grova körningar i E överskred $10^{-5}$ i energidrift vid steg 0,01. Den största var $1,214\cdot10^{-5}$ avrundat uppåt. Därför körde vi alla 48 även vid 0,0025. För E och G var största drift under $3,88\cdot10^{-7}$ vid steg 0,005 och under $1,25\cdot10^{-8}$ vid 0,0025. Klassificeringen av långvarig koncentration var identisk vid alla prövade steg. Enskilda toppar, längden på korta följder och tidpunkter varierar. Låg energidrift garanterar inte en exakt långtidsbana.
