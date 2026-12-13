# Kan en våg bli en partikel?

Vi ger varje nod exakt lika mycket våg. Vi väljer ingen plats för en partikel och lägger inte in någon regel för hur den ska röra sig. Ändå bildas ibland en tät klunga som rör sig runt nätet. När vi fryser nätet under den kan den bli kvar på plats.

## Vad skulle räknas som ett fynd?

På det tidigare nätet med 29 noder blev topparna lite högre med återkoppling. Vid 16 olika starter med jämn intensitet och slumpmässig fas steg den typiska toppandelen från 12,8 till 15,4 procent när kopplingen g gick från 0 till 12. Det är medianen av körningarnas tidsmedel under t = 20–40. Platserna på den ytan har olika grannskap, så själva nätet kan gynna vissa toppar.

Därför valde jag två ringar med 32 noder vardera. Varje nod har två grannar i sin ring och en tvärförbindelse till den andra ringen. Alla noder är likvärdiga. Ett par tvärs över ringarna kallas en plats. Geometrin beskrivs här av förbindelsernas föränderliga vikter, med effektiv längd 1/√w. Vilka noder som är grannar är givet. Beräkningen använder inga koordinater i ett omgivande rum.

Varje nod börjar med intensiteten 1/64. På ena ringen varierar fasen slumpmässigt med en standardavvikelse på 0,01 radianer. På den andra ringen har vågen motsatt tecken vid varje plats. Alla kanter börjar identiska och i vila. Det är ett avsiktligt valt vågmönster med energi i tvärförbindelserna. Starten är rumsligt jämn i intensitet men har små fasvariationer som bryter symmetrin.

Efter inledande försök med olika kopplingar, storlekar och faser valde jag g = 12 och följande mått för en ny serie med 32 slumpfrön (100–131). Alla jämförelser i serien löper till t = 400, med avläsning varje halv tidsenhet.

- **Koncentration.** M₇ är den största andelen av vågens totala intensitet i sju intilliggande platser. Startvärdet är 7/32 = 21,875 procent. Vi kräver minst 50 procent under minst 80 sammanhängande tidsenheter, alltså 161 mätpunkter. Fönstret får flytta sig.
- **Rörelse.** Under ett sådant intervall ska mittpunkten för det starkaste fönstret dessutom täcka ett spann på minst åtta platser utan att hoppa mer än två platser per mätning. Vi räknar över skarven i ringen. Detta kan inkludera en vändning eller ett byte mellan toppar. Det bevisar ingen bestående identitet.

| Start och nät | Koncentration | Även rörelse | Typiskt M₇ |
|:--|--:|--:|--:|
| Motfas, fast nät | 0/32 | 0/32 | 22,1 % |
| Motfas, dynamiskt nät | **20/32** | **15/32** | **57,9 %** |
| Nära motfas, dynamiskt nät | 14/32 | 13/32 | 56,0 % |
| Samma fas på båda ringarna, dynamiskt nät | 0/32 | 0/32 | 22,1 % |
| Fassteg längs ringarna, dynamiskt nät | 0/32 | 0/32 | 22,3 % |

Typiskt M₇ är medianen av tidsmedlen för t > 200. Nära motfas har oberoende extra fasbrus på den andra ringen med samma standardavvikelse och frö ökat med 1 000. De två sista raderna är uppföljande kontroller. Den sista lägger till ett kvarts varvs fas per steg på båda ringarna. Då är startenergin ungefär lika hög som i motfasfallet, omkring 2 i modellens enheter. Det spelar alltså roll var fasskillnaden ligger. Siffrorna gäller de undersökta starterna och tidsgränserna.

## Vad håller ihop paketet?

I ett utvalt pilotfall (frö 0, utanför serien) ligger M₇ över gränsen vid varje avläsning från t = 124,5 till 1 200. Vid t = 300 kopierade jag tillståndet och lät kopiorna utvecklas under ytterligare 100 tidsenheter.

| Ingrepp vid t = 300 | Medel M₇ | Lägst M₇ | Förflyttning i platser |
|:--|--:|--:|--:|
| Fortsatt återkoppling | 82,4 % | 74,7 % | −16,70 |
| Frys alla vikter där de är | 80,1 % | 72,0 % | −0,57 |
| Sätt alla vikter till 1 och lås | 44,3 % | 28,0 % | — |
| Nollställ nätet och låt det reagera igen | 54,1 % | 39,5 % | — |
| Öka vågens fas ett varv längs ringen | 82,8 % | 76,1 % | +22,01 |
| Minska vågens fas ett varv längs ringen | 82,2 % | 77,0 % | −39,66 |

I det här fallet kan den deformation som redan byggts upp hålla kvar vågen. När våg och nät får fortsätta att påverka varandra kan koncentrationen förflytta sig. Fasändringarna görs först när paketet finns och påverkar rörelseriktningen. Ingreppen kan ändra totalenergin.

Förflyttningen mäts här med vinkeln för summan av Pⱼ exp(2πij/N), omräknad till platser och följd över varvgränser. Pⱼ är den sammanlagda intensiteten på plats j. Måttet blir opålitligt när summans belopp närmar sig noll, därav de två utelämnade värdena. För oavbruten återkoppling är beloppet minst 0,68 under intervallet. Efter förskjutning till närmaste hela plats är överlappet mellan start- och slutprofilernas kvadratrötter 0,894 av 1. Formen varierar.

## Två paket och ett styrt möte

På 64 platser höjde jag g till 24 för att behålla g/N. För varje tidpunkt letar vi efter två sjufönster med mittpunkterna minst tolv platser från varandra runt ringen. Måttet B är den största möjliga andelen i det svagare av de två fönstren. I 3 av 16 försök (frön 204, 205 och 211 av 200–215) låg B på minst 25 procent i minst 80 tidsenheter. I det längsta fallet, frö 211, varade det från t = 250 till 400.

I en kopia av det fallet styrde jag vågorna mot plats 45 vid t = 300. Jag multiplicerade vågen med exp(−2πikd/64), där d är kortaste antalet steg till plats 45. Jag testade k från 0 till 6. Vid k = 3 ser förloppet ut så här.

| Tid | Starkaste sjufönstret M₇ | Svagare av två B |
|--:|--:|--:|
| 300 | 35,7 % | 27,3 % |
| 327,5 | 67,9 % | 11,2 % |
| 340 | 41,6 % | 34,4 % |
| 430 | 43,4 % | 38,4 % |

Utan styrning låg B kvar över 26 procent under de första 80 tidsenheterna. Med k = 3 ser vi två koncentrationer, en gemensam topp och sedan två koncentrationer igen. Med k = 4 eller 5 är B under 25 procent vid slutet. Vi kan ännu inte avgöra om samma paket överlevde mötet, om de studsade eller om nya toppar bildades. Att kalla dem solitoner vore för tidigt.

## Varför spelar fasen så stor roll?

Det finns en exakt spärr i modellen. Kalla den helt jämna normerade vågen e och låt A = |⟨e, ψ⟩|² vara andelen i den. Varje kant bidrar med lika stora och motsatta termer till sina två noder. Därför är summan av amplituderna konstant, även när vikterna rör sig. Normen är också konstant. Alltså är A bevarad.

Låt ett område omfatta andelen b av noderna och innehålla andelen M av vågintensiteten. Tillämpa Cauchy–Schwarz separat på området och resten.

```
√A ≤ √(b M) + √((1 − b)(1 − M))
```

För b = 7/32 och M ≥ 1/2 är högerledet störst vid M = 1/2. Därmed måste **minst 8,66 procent** av normen i kvadrat ligga utanför den helt jämna vågen för att en sådan topp ens ska vara möjlig. I kontrollen med samma fas på båda ringarna är den andelen högst 0,0173 procent. I exakt motfas är den 100 procent. Spärren är ett nödvändigt villkor. Den förutsäger inte vilka tillåtna fall som lyckas.

### Vilket mönster börjar växa?

Utan fasbrus förblir fördelningen exakt jämn av symmetri, medan tvärförbindelserna svänger tillsammans. När vi stör den jämna lösningen mycket svagt kan vi beräkna vilka mönster som förstärks. Vi följer små störningar under en period av nätets svängning, cirka 2,874 tidsenheter. Beräkningen ger följande tillväxthastigheter för antalet toppar runt ringen.

| Antal toppar | 1 | 2 | 3 | 4 | 5–16 |
|---|---:|---:|---:|---:|---:|
| Tillväxt per tidsenhet, logaritmisk | 0,132 | 0,226 | **0,231** | 0,103 | ≈ 0 |

I ett test med mycket svagare fasbrus (10⁻⁷ radianer, frön 100–131) dominerade tre toppar i 26 av 32 fall och två i resterande sex efter åtta perioder. Det förklarar hur ojämnheterna börjar växa. Vad som sedan överlever beror på den fortsatta olinjära utvecklingen.

## Modell och numeriska kontroller

Samma lokala lag som i försöket med dynamisk geometri. D tar skillnaden mellan ändarna på varje kant. ψ är vågen, q är kantens deformation och p dess rörelsevariabel. Alla storheter är dimensionslösa. För g > 0 gäller

```
i ψ′ = Dᵀ diag(w) D ψ
w = 1 − ½ tanh q
q′ = 2 p
p′ = 2 [(g/2) sech²(q) |Dψ|² − q]
H = Σ w |Dψ|² + Σ (q² + p²)/(2g)
```

Derivatan av vågens energi som beror på ändringen i w tar exakt ut ändringen i kantenergin. Inga förluster, ingen omnormering och inga yttre signaler under den spontana utvecklingen. För fast nät använder vi w = 1. I det exakt antisymmetriska fallet räcker det att följa en ring, med amplitud gånger √2 och en global fasrotation exp(2it). På de första 80 tidsenheterna av tre testfall avviker de reducerade variablerna efter expansion från hela systemet med mindre än 2 × 10⁻¹². Testet nära motfas följer alla 64 noder.

För att reproducera tillväxtanalysen, sätt c = g/N. Låt Q vara tvärförbindelsernas gemensamma deformation i det jämna fallet med Q(0) = Q′(0) = 0. Skriv s = sech² Q, f = tanh Q och ℓ = 4 sin²(πm/N). För en relativ vågstörning u + iv och störningar X och Y i tvärförbindelsernas q och p ger linjäriseringen

```
Q″ = 4(c s − Q)
u′ = ℓ v             v′ = −ℓ u + s X
X′ = 2 Y             Y′ = 2 [2 c s u − (1 + 2 c s f) X]
```

Följ fyra enhetsvektorer under en period T. Den största logaritmen av egenvärdenas belopp delad med T ger tillväxttakten. Testet med en ensam cosinusstörning i snabbaste moden ger ett relativt fel under 5,1 × 10⁻⁹ under de första åtta perioderna vid periodsluten.

- **Tidssteg.** Klassisk Runge–Kutta av ordning fyra. Vid steg 0,5/24 gav motfas 18 träffar och nära motfas 13. Vid 0,5/48 och 0,5/96 blev klassificeringen densamma per frö för båda måtten. Energins största variation vid det finaste steget i dessa serier var 2,26 × 10⁻⁹. Den fasta ringen löses med Fouriermoder.
- **Lång tid.** För pilotfallet skiljer sig intensiteten på en plats som mest med 0,00163 fram till t = 400 mellan de två finare stegen. Under t = 500–600 blir skillnaden upp till 0,185 och under t = 1 100–1 200 upp till 0,357. Båda beräkningarna behåller koncentrationen till t = 1 200. Den exakta sena banan är osäker trots att energin varierar mindre än 9 × 10⁻⁹ i den finare körningen.
- **Mötet.** För k = 3 är största skillnaden i en enskild platsandel mellan de två finare stegen 0,00324 eller mindre under de första 40 tidsenheterna efter styrningen. Mötet är ett utvalt exempel. Styrningen ändrar energin från cirka 2,000 till 2,083.

## Vad skulle ge starkare belägg?

Nästa test är att märka paketen genom deras uppmätta rörelseriktning, fas och deformation före mötet. Jämför dem med de utgående paketen över många olika relativa faser och hastigheter. Mät även hur mycket energi som blir kvar i utspridda vågor och i nätet. Det skulle pröva om paketen bevarar några egna egenskaper genom ett möte.

Besläktad forskning om lokaliserade svängningar finns i [Experimental and numerical exploration of intrinsic localized modes in an atomic lattice](https://pmc.ncbi.nlm.nih.gov/articles/PMC2660401/). Försöket visar en mekanism i en vald matematisk modell. Det fastställer ingen ny elementarpartikel eller universell naturlag.

## Kör om experimentet

I det uppackade kodpaketets rot, med Python och NumPy (testat med Python 3.11 och NumPy 2.4.6), kör följande i PowerShell. Varje program skriver sin egen JSON-fil bredvid koden. Den interaktiva sidan visar sparade resultat. För att bygga om sidan efter ändringar behövs även paketet mistune.

```
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
foreach ($name in 'shell','survey','flight','longrun','growth','double','meet','control') {
    python "experiments/particles/$name.py"
    if ($LASTEXITCODE -ne 0) { throw $name }
}
python build_particles.py
```
