# Försök 24A · Kan vågen bära kopplingarna själv?

**Protokoll v1, 15 december 2026. Ej kört.** [Grundhypotes](foundation.md) · [Granskning](evidence-audit.md) · [Forskning](related-work.md)

Vi håller nätet från [13](particles.md) fast och tar bort alla självständiga kanttillstånd. Den primära frågan gäller långlivad koncentration efter en särskild beredning. Detta kan inte avgöra om en dimension uppstår, om vi har en partikel eller om 2D-Euler följer ur lagen. Det äldre förslaget om tomografi utan omstart ligger vilande.

## Två sätt att avlägsna en variabel

I [12](../experiments/feedback/model.py) är u = zᵢ − zⱼ, s = |u|², a = 1/2 och g > 0. En kant bidrar med

```text
Hₑ = (1 − a tanh q) s + (q² + p²)/(2g)
q̈ + Ω² q = Ω² g a sech²(q) s.
```

**Exakt omskrivning med minne.** Utan dämpning och med q̇ = Ωp ger lösningsformeln för en driven oscillator

```text
q(t) = q(0) cos(Ωt) + p(0) sin(Ωt)
     + Ω g a ∫₀ᵗ sin(Ω(t−τ)) sech²(q(τ)) s(τ) dτ.
```

Detta är en implicit integralekvation med samma information om startvärden och tidigare förlopp. Att flytta dem till en integral sparar i sig inga dynamiska frihetsgrader. [21](memory.md) visar dessutom att två passiva mätserier inte alltid innehåller denna information.

**Ny, minnesfri modell.** Sätt i stället F(s) till minsta möjliga kantenergi vid givet s. Då är p = 0 och q = Q(s) bestämd av

```text
Q cosh² Q = g a s
F(s) = (1 − a tanh Q) s + Q²/(2g).
```

För q < 0 är energiderivatan negativ. På q ≥ 0 växer q cosh²q strikt från noll till oändlighet. Lösningen är alltså unik och ger globalt minimum. Q är en hjälpfunktion som räknas om vid varje utvärdering. Samma slags jämvikt används för att förbereda tillstånd i [15](../experiments/interaction/model.py), där källan har skalats om för dubbelringen. Här används minimum under hela utvecklingen på den fulla grafen. Vi antar ingen bevisad snabboscillatorgräns.

## Den reducerade lagen R

När F deriveras försvinner termen från Q′ eftersom energin är stationär i Q. Med w(s) = F′(s) blir

```text
Hᵣ = Σ över oriktade kanter F(|zᵢ − zⱼ|²)
w(s) = 1 − a tanh Q(s)
i żᵢ = Σ över grannar j w(|zᵢ − zⱼ|²) (zᵢ − zⱼ).
```

Detta är en lokal, icke-linjär Schrödingerekvation på grafen. För g = 0 används gränsen F(s) = s. Vid s = 0 är w = 1 och w′ = −g a². För små s är därför F(s) = s − g a² s²/2 + O(s³). Det finns en linjär våggräns och en försvagning vid större amplitudskillnader. Sambandet med diskreta p-Schrödingerekvationer diskuteras i [litteraturgenomgången](related-work.md).

**Två exakta kontroller.** Sätt bᵢ till högerledet. Då är dHᵣ/dt = 2 Re Σ bᵢ* żᵢ = 0 eftersom żᵢ = −i bᵢ. Vidare är Σ zᵢ* bᵢ = Σ w(s)s reell, så normen M = Σ |zᵢ|² bevaras. I allmänhet är Σ w(s)s inte den bevarade energin. Vid full dubbelring räknar vi 64 komplexa nodvärden och 96 kanter. R tar bort 192 reella dynamiska kantvärden jämfört med full modell. Graf, hjälpräknare och integratorarbetsyta behövs fortfarande.

### Är vikten verkligen vad en våg mäter?

För en liten förändring v av den komplexa kantskillnaden u följer genom derivering

```text
δ[w(|u|²)u] = w(s) v + 2 w′(s) Re(u* v) u.
```

Parallellt med u är koefficienten w + 2s w′. Vinkelrätt, längs iu, är den w. Implicit derivering ger Q′ = g a sech²Q / (1 + 2Q tanh Q) och w′ = −a sech²Q Q′. För g > 0 och s > 0 är därför koefficienterna olika.

**Det ger redan en falsifierbar gräns.** En enda skalär kantvikt som hålls fast under avläsningen kan inte beskriva båda omedelbara störningssvaren i R vid en aktiv kant. Om vi kallar 1/√w ett avstånd måste vi säga vilken mätning det förutsäger. Detta gäller den lokala derivatan, inte alla tänkbara effektiva avstånd på större skala. Det kan testas direkt med två små fasval på två noder.

**En andra gräns.** Bryts alla kanter mellan två komponenter summeras Hᵣ som två oberoende funktioner. En påverkan på ena sidan ger då exakt noll respons på andra sidan för samma start där. I [16](geometry-waves.md) fanns en kvarvarande förbindelse mellan oscillatorerna. R kan inte återskapa den specifika signalen efter ett fullständigt snitt. På ett sammanhängande nät kan fältet fortfarande förmedla växelverkan.

## En förutsägelse före simuleringen

**Det fjärde mönstret kan skilja beredningarna åt.** I [13](particles.md) hade den dynamiska modellen med odeformerade kanter en positiv logaritmisk tillväxttakt även för fyra toppar runt ringen. I den minnesfria modellen ska motsvarande infinitesimala störning oscillera. De första tre bör däremot växa i båda fallen.

Härledning för exakt motfas. Skriv övre och undre radens fält som ±yⱼ/√2. Då är s på tvärkanten 2|yⱼ|². I den jämna vågen är |yⱼ|² = 1/N och jämvikten q₀ cosh²q₀ = g/N. Ta bort bakgrundens gemensamma fas och skriv den relativa störningen som x + i v. De längsgående vikterna är ett till första ordningen, eftersom deras argument är kvadratiskt i störningen. Tvärbidraget till frekvensen är 2 − tanh Q. Derivering med avseende på intensiteten ger för m vågperioder runt ringen

```text
λ = 4 sin²(πm/N),  B = 1 + 2 q₀ tanh q₀,  γ = q₀ sech²(q₀) / B
ẋ = λ v,  v̇ = (2γ − λ) x
r² = λ (2γ − λ).
```

Vid N = 32 och g = 12 är q₀ ≈ 0,335719 och 2γ ≈ 0,493798. Positivt r² ger exponentiell förstärkning i en riktning. Negativt r² ger svängning. Moden m = 0 avser homogena ändringar och ingår inte i testet. Moden N−m har samma λ.

| m | λ | Tillväxttakt i R, beräknad från formeln | Dynamiskt nät från vila i 13, rapporterad takt |
|---|---:|---:|---:|
| 1 | 0,03843 | 0,13229 | 0,132 |
| 2 | 0,15224 | 0,22803 | 0,226 |
| 3 | 0,33706 | 0,22985 | 0,231 |
| 4 | 0,58579 | 0, svängning | 0,103 |
| 5–16 | ≥ 0,88886 | 0, svängning | ≈ 0 |

**Vad händer om vi behåller minnet men startar oscillatorerna i jämvikt?** För den fulla modellen Dₑ nedan uppfyller tvärstörningen X ekvationerna Ẍ + Ω² B X = 2Ω² q₀ x och ẍ + λ² x = λ sech²(q₀) X. Därmed får vi

```text
(r² + λ²)(r² + Ω² B) − 2λΩ² q₀ sech²(q₀) = 0.
```

Rötterna i r² är reella eftersom diskriminanten är (λ² − Ω² B)² + 8λΩ² q₀ sech²(q₀). Deras summa är negativ. För λ > 0 blir en rot positiv precis när λ < 2γ. Dₑ och R har alltså **samma gräns för linjär instabilitet** i detta delrum, även om tillväxttakterna kan skilja sig. Skillnaden för m = 4 mellan 13 och R kan därför inte tillskrivas förekomsten av minne ensam. I 13 startar tvärkanterna utanför jämvikt och bakgrunden varierar periodiskt.

[Kontrollkoden](../experiments/audit/check.cjs) jämför den statiska linjäriseringen med centrerad differens av högerledet för alla 16 mönster. Steg 10⁻⁵ gav maximal avvikelse under 5 × 10⁻¹¹ i V8. Den kontrollerar även tecknet på den större roten i r² för Dₑ. Ingen tidsserie för 24A har simulerats.

Som separat kontroll före långtidskörning, använd en enda fasstörning 10⁻⁷ cos(2πmj/N) för m = 1, 2, 3, 4. Följ den signerade projektionen av den relativa täthetsändringen på samma cosinus. För ren fasstörning är x(0) = 0. I R ska x(t) följa λ v(0) sinh(rt)/r vid positivt r² och motsvarande sinus vid negativt r² i linjär regim. Jämför D₀ över hela bakgrundsperioder enligt 13 och Dₑ med ekvationerna ovan. En körning med ändligt fasbrus kan senare alstra m = 4 via andra moder. En sådan topp är inget motbevis mot det linjära resultatet. Denna kontroll säger inget om varaktigheten i huvudtestet.

## Låst test innan data tas fram

Detta är ett internt, versionshanterat protokoll. Gränserna nedan är metodval för nästa jämförelse. De är inte härledda naturkonstanter eller en extern förhandsregistrering.

- **Nät och starter.** Två periodiska ringar om 32 noder med motsvarande noder sammanbundna. Använd fulla 64 noder. Kör frön 240100–240163 med NumPy Generator(PCG64(seed)), 32 standardnormalvärden ξ i indexordning. Övre raden exp(i·0,01 ξ)/8, nedre dess negativa. M = 1. Samma start per frö i alla armar. Spara startvektorer och versionsnummer. Inga bortval.
- **Fyra armar.** L är fast nät med w = 1. D₀ är full modell med q = p = 0. Dₑ är full modell med q = Q(s) och p = 0 vid start. R är minnesfri. För alla tillämpliga armar gäller a = 1/2, g = 12, Ω = 2, ingen dämpning och ingen koppling mellan oscillatorer. Dₑ och R har samma startenergi och samma första vågderivata. D₀ knyter an till 13.
- **Numerik.** Klassisk RK4 till t = 400, prov varje 0,5. Kör steglängder 0,01 och 0,005. I R löses Q vid varje delsteg på [0, g a s] med absolut residual högst 10⁻¹² i den implicita ekvationen. Vid s = 0 sätts Q = 0. Jämför först med en exakt linjär lösning vid t = 1, fel i 2-norm under 10⁻⁷ för det fina steget. Testa också omnumrering av noder och kontrollera högerledet mot en ändlig differens av energin.
- **Primärt utfall.** Summera intensitet per tvärpar. M₇ är största andel i sju konsekutiva par med periodisk rand. Framgång per start betyder M₇ ≥ 0,50 vid minst 161 prov i följd, samma som 80 tidsenheter i 13. Mät i samtliga armar. Rapportera antal, parvis tabell R mot L och R mot Dₑ, och osäkerhet över frön. Jämförelsen R mot L är den enda primära statistiska jämförelsen.
- **Numerisk spärr.** På finaste steget ska största absoluta normdrift och största energidrift dividerad med max(1, |H(0)|) per bana båda understiga 10⁻⁶. Högst 3 av 64 klassificeringar per arm får ändras mellan de två stegen. Om gränsen överskrids, kör även 0,0025 för samtliga armar och tillämpa samma kontroll på de två finaste. Vid fortsatt avvikelse eller skilda beslut mellan de två finaste stegen blir resultatet numeriskt oavgjort. Redovisa också oenighet för enskilda frön. Långtidsbanor kan divergera trots låg energidrift.
- **Beslut.** Kräv minst 16/64 i D₀ och högst 3/64 i L som kontroll av att uppställningen skiljer mekanismerna. Annars är jämförelsen oavgjord. För att gå vidare med R krävs minst 16/64 i R och ensidigt exakt parat teckentest mot L med p ≤ 0,01. Om b frön lyckas endast i R och c endast i L, använd P(Bin(b+c, 1/2) ≥ b) under lika sannolikhet för riktning hos oeniga par, med oberoende frön. Gränsen 16 är en vald lägsta användbar frekvens på 25 %. Ett godkänt resultat visar inte likvärdighet med Dₑ eller D₀.
- **Sekundärt.** Redovisa också rörelsekriteriet från 13, formöverlapp, maximal varaktighet, startenergi, körtid och minnesåtgång. Kör samma frön med lika fas på båda ringarna som specificitetskontroll. Använd inget sekundärt mått för att ändra huvudbeslutet.

### Tolkning före utfall

| Utfall efter numeriska kontroller | Slutsats och nästa fråga |
|---|---|
| R klarar gränsen | Statisk återkoppling räcker för den valda koncentrationsfrekvensen i denna beredning. Pröva rörelse, impuls, respons i två fasriktningar och samverkan utan märkta fält var för sig. |
| R faller men Dₑ lyckas ofta | Skillnaden uppstår trots lika initial energi och första derivata. Undersök tidsfördröjning och lagrad kantenergi innan fler variabler införs. |
| R och Dₑ faller medan D₀ fungerar | Beredningens energi eller oscillatorernas transient kan spela stor roll. Påstå inte att minne ensamt är förklaringen. |
| Jämförelsen är oavgjord | Bevara rådata och dokumentera orsak. Ny tolerans, nytt nät eller nya frön kräver ny protokollversion. |

Ett positivt resultat avser en mekanism på ett givet nät. Först efter en separat prövning med andra nät, fasfamiljer och skalor kan vi diskutera robust uppkomst.
