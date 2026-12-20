# Slutrapport 25V–Z · När kan en våg samla sig?

**20 december 2026** · [Grundhypotes H1](foundation.md) · [Läget efter 25U](25u-status.md) · [Interaktiv sida](energi-och-rum.html) · [Bitbevis](25v-result.md) · [Vågbevis](25z-math.md)

**Vi avslutar försöksserie 25 och behåller vågregeln R som huvudkandidat.** En ring behövs inte för att vågen ska kunna samlas. Däremot spelar nätets kopplingar så stor roll att man i vissa fall kan bevisa att en stark koncentration är omöjlig för all framtid. Vi har fortfarande byggt in mycket av nätets struktur. H1 är öppen.

För att prova själv, ladda ned [energi-och-rum.html](energi-och-rum.html) som råfil och öppna lokalt. Den fungerar utan nätanslutning. Första vyn kör två bitregler steg för steg. Andra vyn återger elva mätningar på ett nät. Sista vyn jämför alla 32 förberedda starter. Där visas toppvärden, medan tabellen nedan också kräver varaktighet.

## Från bitar till vågor

| Försök | Vad prövades? | Vad fick vi veta? |
|---|---|---|
| [25V](25v-result.md) | Räcker fri rörelse och energibevarande för att två pulser ska skiljas åt gång på gång? | 0 av 125 kombinationer klarade kravet. I 110 fall finns ett nåbart stopp. Övriga 15 kan fastna i en lokal växling. |
| [25W](25v-result.md) | Går det att konstruera en lösning? | Ja. På ringar från 13 platser räcker två bitar per plats, läsradie fem och en bitändring per händelse. Vi lade in vändningen som designkrav. |
| [25X](25v-result.md) | Kan någon regel med samma energi och en bitändring sprida pulsen på förgrenade nät? | Ingen tredje plats kan tändas från en länk på triangelfria nät med minst tre grannar per nod. Alla 3 200 riktade starter på 16 nät bekräftade hindret. |
| [25Y](25xy-protocol.md) | Vad klarar vågfältet på samma 16 nät? | Vi återfann varje granne och varje hoppavstånd ur responsen. Ingen start samlade halva intensiteten kring en nod. |
| [25Z](25z-protocol.md) | Vad händer om vi återinför två kopior i motfas men varierar kopplingarna? | Tre av åtta förgrenade basnät med grad tre gav långlivad koncentration. För samtliga 16 starter med grad fyra eller sex gäller en bevisad övre gräns under 31 procent på sju nodpar. |

Vi frös [25V:s plan](25v-protocol.md) och sedan kandidaterna före mötesprovet. 25W är en efterhandskonstruktion. X–Y och Z har separata försöksplaner. Det skärpta energibeviset och det rumsliga kontrollprovet i Z är uppföljningar. Vi har varken sökt igenom alla tänkbara regler eller bevisat minimalitet.

## 25Y · Ett nät kan avslöjas utan att ett paket bildas

Vi tog åtta triangelfria nät med 64 noder och tre grannar per nod samt en variant av varje med åtta extra länkar. Vi använde samma slumpfaser inom varje par och lika startintensitet överallt. R från [24A](reduction.md) har två reella tal per nod. Varje länks styrka beror på skillnaden mellan grannarnas fält. Ingen separat länkhistorik sparas.

- **Ny förutsägelse.** Mät två riktningar per nod med återställning och full avläsning. På ett separat störningsfält blev det relativa felet högst $2.33\cdot10^{-11}$. Med ett enda tal per länk i stället för en matris på 2 × 2 blev medianfelet 6,87 procent. Runt tom bakgrund räckte ett tal med fel under $1.83\cdot10^{-11}$. Vi mäter den momentana responsen. Vi har inte visat att en passiv observatör kan läsa ut nätet ur en enda våg.
- **Interferens.** Två små pulser från grannar till samma mottagare gav vid tid 0,1 en normaliserad korsterm över 0,9987 i fas och under −0,9987 i motfas. Vi dividerar mottagen intensitet med summan av intensiteterna från separata pulser och drar av ett. Avvikelsen från den linjära kontrollen var under $5.55\cdot10^{-10}$.
- **Koncentration.** Under tid 0–100 fick den starkaste noden med sina direkta grannar som mest 27,92 procent med R och 29,89 procent med fasta enhetsvikter L, avrundat. Kravet var minst hälften under 41 avläsningar i följd var 0,5 tidsenhet. Inget nät nådde ens hälften en gång. Energi- och normdriften låg under $10^{-5}$ med båda tidsstegen.
- **Flöde.** Vi projicerade normströmmen $J_{ij}=2w\operatorname{Im}(\bar z_i z_j)$ på cykelrummet med $I-D(D^\mathsf{T}D)^+D^\mathsf{T}$ för kant–nod-incidensmatrisen D. Medianen av nätens tidsmedianer för andelen kvadrerad ström var 37,3 procent med R och 37,6 med L vid finaste tidssteget. En cykelkomponent finns även i kontrollen. Den visar i sig ingen självständig virveltransport.

[Mätningar](../experiments/bridgefield/probes.csv) · [Tidsförloppens mått](../experiments/bridgefield/field.csv) · [Ekvationer](25z-math.md)

## 25Z · Kopplingarna avgör om små störningar kan växa

Vi bytte till två kopior av en basgraf med 32 noder. Varje nod är förbunden med sin motsvarighet i den andra kopian. Paret börjar med motsatta fältvärden. Små slumpmässiga fasvariationer med standardavvikelse 0,01 radianer läggs på den första kopian och följer med till den andra. Alla 64 noder börjar lika starkt. Basgraden i tabellen räknar inte tvärlänken. Cykeln har åtta starter på samma graf. Övriga familjer har ett slumpat nät per frö.

Spektralgapet mäter här minsta möjliga kostnad i kvadrerade grannskillnader för en variation med medelvärde noll och norm ett. Under 0,493798 kan vissa små störningar växa exponentiellt i den linjäriserade modellen. Över gränsen saknas sådan tillväxt i motfasdelrummet. På alla 32 fall stämde förutsägelsen för en liten separat teststörning till tid 12 med högst $6.14\cdot10^{-7}$ fel i normaliserad projektion. Kravet var under 0,001.

| Basgrad | Spektralgap | Största andel på sju valfria par, spann över starter | Minst 50 % under 161 mätningar | Bevisad spärr |
|---|---:|---:|---:|---:|
| 2, cykel | 0,038 | 83,5–90,5 % | 7/8 | 0/8 |
| 3 | 0,251–0,461 | 54,6–95,8 % | 3/8 | 0/8 |
| 4 | 0,729–1,097 | 22,4–22,7 % | 0/8 | 8/8 |
| 6 | 1,986–2,343 | 22,4–22,6 % | 0/8 | 8/8 |

Vi följde varje start till tid 400. Avläsning var 0,5 ger 80 tidsenheter mellan den första och sista av 161 mätningar. Alla utfall för varaktighet blev lika vid tidsstegen 0,005 och 0,01. Vid finare steg var största normfel $2.10\cdot10^{-9}$ och största energidrift $1.03\cdot10^{-8}$. Vid grövre steg var motsvarande övre gränser $6.70\cdot10^{-8}$ och $3.29\cdot10^{-7}$. Energidrift mäts som absolut ändring dividerad med det större av ett och startenergin. Enighet i utfall garanterar inte identiska banor.

**Varför är det starkare än en lång simulering?** I de 16 fallen med spärr kostar det mer energi att ta sig bort från det nästan jämna tillståndet än vad vågen har tillgängligt. [Beviset](25z-math.md) gäller för alla tider och tillåter att man väljer om de sju starkaste paren hur ofta man vill. Det gäller exakt motfas, angivna startvinklar och grafer. Det gäller inte alla nät av samma grad. Den linjära gränsen ensam avgör heller inte om ett paket bildas.

### Kontroll i efterhand · Ligger de sju paren tillsammans?

På cykeln klarade 5 av 8 starter kravet med ett rörligt sammanhängande fönster. På varje basgraf med grad tre gick vi igenom alla sammanhängande mängder med sju noder och krävde att **samma mängd** skulle behålla minst hälften vid 161 avläsningar i följd. Vi körde hela 64-nodssystemet utan symmetrireduktion vid steg 0,01.

| Frö | Längsta följd, exakt motfas | Med extra fasbrus på andra kopian |
|---|---:|---:|
| 250903 | 616 | 616 |
| 250904 | 365 | 226 |
| 250907 | 39 | 410 |
| 250908 | 751 | 751 |
| Övriga fyra, som mest | 36 | 41 |

De ursprungliga tre träffarna kvarstod. En extra fick vi med en liten oberoende fasstörning med standardavvikelse 0,001 radianer på den ena kopian. Det är ett stickprov per graf. Det räcker varken för en generell robusthetsutsaga eller för att tolka en stationär koncentration som en partikel med tröghet. Y och Z har dessutom olika nät, starter, mätområden och uppföljningstider. Skillnaden mellan dem isolerar ingen enskild orsak.

[Spektrum](../experiments/spectralgap/spectrum.csv) · [Fin körning](../experiments/spectralgap/fine.csv) · [Grov körning](../experiments/spectralgap/coarse.csv) · [Rumslig kontroll](../experiments/spectralgap/locality.csv) · [Exakta villkor med avrundade marginaler](../experiments/spectralgap/certificate.csv)

## Beslut mot grundhypotesen

**Avsluta sökningen efter fler vändningar på ringen.** Det avgränsade existensproblemet är löst. Spärren i 25X gör att samma lösning inte når vidare från en länk på de prövade näten. Det finns inget visat steg från bitregeln till R. Vi räknar inte ihop prestationer från två olika lagar.

**Behåll R för en eventuell nästa etapp.** Vi har en lokal energibevarande lag med interferens, mätbara ändringar i responsen och koncentration även utanför den dubbla ringen. [24B](impulse.md) och [24D](spontaneous.md) gav stöd för knuffrespons och samverkan på den tidigare valda strukturen. Här har vi ännu inte visat motsvarande transport och möten på de förgrenade näten.

Det avgörande återstående provet är att ta bort kopieringen och motfasen utan att byta lag. Pröva oparade nät med liknande spektralgap men olika lokal struktur, håll mätområde och tid lika och jämför med fasta vikter. Testa om samma fält då kan ge varaktig lokalisering, rörelse efter en knuff och mätbar påverkan vid möten. Oberoende därav kräver [H1](foundation.md) en effektiv rumsdimension och transport av virvlar ur samma dynamik. Att också skapa själva grannskapet och tiden går längre. Vi har fortfarande en given graf och en tidsparameter. Någon slutsats om naturens minsta beståndsdelar följer inte ännu.

## Reproduktion

Kör från projektroten på grenen `research/wave-flow` med Python 3.11.9, NumPy 2.4.6, NetworkX 3.6.1 och Node 26.5.1 som i försöket. Sparade kantlistor finns i respektive experiments `graphs.json`. Tidigare försök i samma repo tillhandahåller generatorer och regeltabeller. För en snabb kontroll av sparade resultat räcker följande.

```sh
python experiments/conserve/audit.py
python experiments/reflection/verify.py
python experiments/spectralgap/certificate.py
python experiments/spectralgap/audit.py
```

För full omkörning, inklusive de längre RK4-integreringarna, kör följande i ordning. Filer med mätdata skrivs om. Använd normalläge med Pythons kontroller aktiverade.

```sh
python experiments/conserve/exchange.py
node experiments/conserve/select.cjs
node experiments/conserve/pairs.cjs
python experiments/conserve/audit.py
python experiments/reflection/design.py
python experiments/reflection/verify.py
node experiments/bridgefield/graphs.cjs
python experiments/bridgefield/probes.py
python experiments/bridgefield/field.py
python experiments/spectralgap/test.py
python experiments/spectralgap/certificate.py
python experiments/spectralgap/locality.py
python experiments/spectralgap/audit.py
python experiments/spectralgap/build.py
```

Med Playwright och Chromium tillgängliga testar `node experiments/spectralgap/ui.cjs` sidan utan internetanslutning i 360 och 1080 pixlars bredd. Variabeln `CHROME_BIN` kan ange en befintlig Chromium-installation.
