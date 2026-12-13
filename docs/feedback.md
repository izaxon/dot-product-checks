# När vågen ändrar sitt eget nät

En våg går genom samma 29 noder som i förra försöket. Nu får den sträcka förbindelserna och själv påverkas av hur de sträcks. Två vågor med identiska sannolikheter och lika stor energi kan då få samma från början platta område att krökas åt motsatta håll.

## Hur fasen styr krökningen

I mitten ligger nod 7. Dess sex grannar bildar en ring. Sju noder får lika stor startamplitud, 1/√7, och alla övriga får noll. Vi väljer bara mellan två faser, plus och minus, som skiljer ett halvt varv. Alla förbindelser börjar i vila med längden ett.

- **A.** Mitten har plustecken och hela ringen minus. Alla sex ekrar har motsatt tecken i ändarna.
- **B.** Mitten har plustecken. Två motstående noder i ringen har minus, övriga plus. Två ekrar och fyra kanter längs ringen har motsatt tecken i ändarna.

Båda mönstren har sex teckenbyten. På samtliga kanter ut från de sju noderna är beloppet på skillnaden också lika i de två försöken. Den totala energin är 47/7 i båda fallen. Samtliga sannolikhetsströmmar är noll vid start eftersom amplituderna är reella.

| Tid | A · Vinkelunderskott | B · Vinkelunderskott |
|---:|---:|---:|
| 0 | 0° | 0° |
| 0,10 | +2,23° | −0,73° |
| 0,25 | +12,81° | −4,01° |
| 0,50 | +40,72° | −13,47° |
| 1,00 | +78,13° | −29,55° |

Krökningen vid en nod mäts som ett helt varv minus summan av de angränsande triangelvinklarna. Positivt värde betyder att vinklarna inte fyller varvet. Vid negativt värde får de inte plats. Detta är integrerad diskret krökning i en vald längdmodell. Inga yttre rumskoordinater används i rörelseekvationerna.

**Extra kontroll.** I grundparet skiljer sig summan av vågamplituderna. Vi lade därför till en åttonde nod tre steg bort och gav alla åtta samma belopp 1/√8. Vi satte minus på mitten och den avlägsna noden i A och på två motstående grannar i B. Båda fick summan 4/√8 och samma totalenergi inom varje jämförelse. Vid t = 0,25 fick vi mellan +11,23° och +11,27° i A och mellan −3,53° och −3,51° i B för alla fem möjliga avlägsna noder.

## Vilken regel har vi valt?

Vi behåller de 81 kanterna och de 54 trianglarna som återfanns i experiment 11. Varje kant e får en dimensionlös förskjutning q och en skalad rörelsevariabel p. Värdena q och p är båda noll i vila. D tar skillnaden mellan ändpunkter. Vi har själva valt den här kopplingen för att kunna följa både energi och tidssymmetri.

```
wₑ = 1 − a tanh(qₑ)             ℓₑ = 1/√wₑ
i dz/dt = Dᵀ diag(w) D z
dqₑ/dt = Ω pₑ
dpₑ/dt = Ω [g a (1 − tanh²(qₑ)) |(Dz)ₑ|² − qₑ] − γ pₑ
```

Här är a = ½, Ω = 2, g = 4 i huvudförsöket och γ = 0 utom i en särskild väntetidskontroll. Tiderna anges i modellenheter. När g = 0 och nätet startar i vila får vi exakt experiment 11:s fasta vågoperator. Kopplingsstyrka w och kantlängd ℓ är två sätt att beskriva samma tillstånd. Formeln för ℓ är ett modellval. Den definierar geometrin vi mäter på, inte en unik fysisk längd som följer av en graf.

Det är skillnaden mellan komplexa amplituder som driver nätet. I fas med lika amplitud blir bidraget noll. Motsatt fas ger maximal drivning för givna belopp. Positiv q försvagar och förlänger kanten, som sedan kan svänga förbi jämvikt. Eftersom ½ < w < 3/2 är förhållandet mellan längsta och kortaste möjliga kant mindre än √3. Därför uppfylls triangelolikheten vid alla tider. Nätet kan ändra längder och vinklar. Varken kanter eller hål skapas.

### Energi och sannolikhet

För g > 0 definierar vi den gemensamma energin som

```
H = Σₑ wₑ |(Dz)ₑ|² + Σₑ (qₑ²+pₑ²)/(2g).
```

Det första ledet är vågens energi och det andra tillhör förbindelserna. Vågens operator är reell och symmetrisk även när den ändras. Därför bevaras summan av sannolikheterna. Den konstanta komponenten av z bevaras också eftersom D tar bort konstanter. När vi deriverar H tar ändringen av w exakt ut kraftens bidrag till oscillatorenergin. Kvar blir dH/dt = −γ Σ pₑ²/g. Utan dämpning flyttas energi mellan systemen utan förlust. För g = 0 räknar vi endast den fasta vågens energi.

### Ett lokalt test som går att räkna ut i förväg

Låt Aₑ vara |(Dz)ₑ|² vid start. Med nätet i vila börjar längden som

```
ℓₑ(t) = 1 + (g a² Ω²/4) Aₑ t² + O(t³).
```

För en liksidig triangel med två ekrar och en motstående kant ger en första ordningens utveckling av cosinussatsen vinkeländringen (2 δℓ_mot − δℓ_1 − δℓ_2)/√3 vid mitten. Varje eker tillhör två trianglar. Sätt r lika med antalet teckenbyten på ekrarna och b antalet längs ringen. Då blir vinkelunderskottet vid mitten, i radianer, för de sju lika stora amplituderna

```
K(t) = 2 g a² Ω² (r − b) t² / (7√3) + O(t⁴).
```

Udda termer försvinner för de reella starterna genom tidssymmetrin. Energin i den lokala delen beror på r + b. Krökningens första ändring beror på r − b. För A och B är alltså koefficienterna +3,959 och −1,320 radianer per tidsenhet i kvadrat.

Vi gick igenom samtliga binära mönster med sex teckenbyten och positiv mitt vid alla fem noder med sex grannar. Vid t = 0,25 stämde tecknet i alla 80 fall. Vid t = 0,50 stämde 76 av 80. När vågen har rört sig en bit räcker inte längre startmönstret för att bestämma tecknet. Den totala krökningen förblir 4π eftersom varje plan triangel bidrar med vinkelsumman π och nätets topologi ligger fast.

## Ändras bara takten?

Om alla kanter samtidigt får samma tidsberoende faktor c(t), ersätts tiden av integralen av c(t). Alla egenmoder hos det fasta nätet behåller sina sannolikheter. Vi testade en sådan kontroll med c lika med medelvikten hos de rörliga kanterna. Dessutom mätte vi hur mycket sannolikhetsfördelningen i de ursprungliga egenmoderna faktiskt ändrades.

Vi startade hela pulsen vid nod 1 och följde den till t = 8. TV betecknar halva summan av de absoluta skillnaderna mellan två sannolikhetsfördelningar. TV = 0 betyder identiska fördelningar och TV = 1 att de inte överlappar. Maxima avser 161 sparade tidpunkter.

| Koppling g | Största TV mot fast nät | Största TV mot gemensam takt | Största andel energi i nätet |
|---:|---:|---:|---:|
| 0 | ≈ 0 | ≈ 0 | 0 % |
| 1 | 0,406 | 0,373 | 22,9 % |
| 4 | 0,657 | 0,654 | 41,2 % |
| 12 | 0,577 | 0,584 | 50,6 % |

Vid g = 4 ändrades fördelningen mellan de fasta egenmoderna med som mest TV = 0,492. Ingen gemensam ändring av klockan kan åstadkomma det. Längderna varierade mellan 0,828 och 1,376. Strecken på den vridbara bilden visar styrkeändringarna med färg och tjocklek. Den schematiska placeringen hålls fast för att samma noder ska gå att följa. Den verkliga längdberäkningen syns i de utvecklade trianglarna ovan.

**Fastnar vågen?** Vi upprepade försöket från alla 29 startnoder. Vid g = 4 blev medelsannolikheten på startnoden över de 160 tidpunkterna efter start högre i 13 fall och lägre i 16. Förändringen låg mellan −26,0 och +13,7 procentenheter. Effekten beror på var pulsen börjar. Detta ger inget belägg för universell infångning eller permanent lokalisering.

## Det andra försöket med samma nät

Vid t = 8 gjorde vi två separata experiment från samma tillstånd. Det ena testar tidsvändning och det andra om en ny puls kan upptäcka spår från den första.

### Tidsvändning

Vågen vänds genom komplexkonjugering, z → z*. För att vända hela systemet krävs även p → −p på varje kant, medan q hålls kvar. Detta följer genom insättning i ekvationerna med γ = 0. Vi lät sedan systemet gå ytterligare åtta tidsenheter.

| Åtgärd vid vändningen | Sannolikhet i startnoden efter återvägen |
|---|---:|
| Vänd bara vågen | 16,7361 % |
| Vänd även nätets rörelse | ≈ 100 % |

Det senare är en kontroll av den inbyggda reversibiliteten. Talet 16,7361 % gäller den valda startnoden, tiden och kopplingen. Skillnaden visar att två nät med identiska längder och samma våg vid vändningen kan utvecklas mycket olika om förbindelserna rör sig åt olika håll.

### Ett spår för nästa puls

Vi tog bort den första vågen vid t = 8 och satte in en ny enhetspuls vid nod 1. Detta är ett yttre ingrepp. Energibalansen gäller separat före och efter ingreppet. Vi jämförde återkopplade körningar under fyra nya tidsenheter.

| Den andra pulsen i det ursprungliga eftertillståndet jämfört med … | Största TV |
|---|---:|
| ett nät i ursprunglig vila | 0,168 |
| samma längder men stoppade rörelser | 0,174 |
| samma längder men omvända rörelser | 0,288 |

Vi lät även nätet svänga utan någon våg före nästa puls. En tidsenhet efter den nya starten varierade TV mot ett oanvänt nät mellan 0,065 och 0,258 över 65 valda väntetider. Utan dämpning upprepades signalen efter perioden π. Den gemensamma perioden kommer av att vi gett samtliga kanter samma egenfrekvens. Med γ = 0,5 endast under väntan sjönk avvikelsen från 0,117 utan väntan till 0,0178 efter två perioder. Minnet i den här modellen ligger i förbindelsernas tillstånd. Det kräver ingen permanent förändring av kantlistan.

## Kan en kort puls läsa nätets rörelse?

Vi känner kantlistan från experiment 11. På identiskt förberedda kopior tar vi bort den första vågen och startar en mätpuls vid i. Vid en direkt granne j är den tidiga sannolikheten

```
Pⱼ(t) = wᵢⱼ² t² + wᵢⱼ (dwᵢⱼ/dt) t³ + O(t⁴).
```

Här avser vikterna och deras derivator mätpulsens start. Den första amplitudtermen är i gånger w t, där i betecknar den imaginära enheten. Andra ordningens amplitud innehåller en reell term från den kvadrerade laplacianen och en imaginär term från viktens ändringshastighet. Bara den senare ger en korsprodukt av grad tre i sannolikheten. Mätpulsen kan ändra kantens acceleration, men den ändrar inte ögonblickligen dess hastighet.

**Metod A.** Vi läser av vid h, 2h, …, 6h och passar ett polynom av grad fem till Pⱼ(t)/t². Konstant och linjär koefficient ger w och dess derivata. Omvänd tanh ger q och sambandet dw/dt = −a Ω (1 − tanh² q) p ger p.

**Metod B.** Vi passar i stället ett andragradspolynom vid h, 2h och 3h för att skatta q. Nya kopior får svänga utan våg i π/(2Ω) före nästa serie med tre mättider. Då är q_ny = p_gammal exakt i den odämpade modellen. Vi kan alltså läsa av rörelse med samma metod som för läge. Båda protokollen har sex provtider per startnod. Metod B kräver också känd oscillatorfrekvens, extra väntan och reproducerbar start.

**Varför 19 startnoder?** Varje kant måste ha minst en ändpunkt bland startnoderna för att kunna avläsas direkt via dessa lokala koefficienter. I detta nät finns tio inbördes icke angränsande noder. Resten täcker alla kanter. Grafen kan dessutom delas i tio fullständigt sammanbundna grupper. Högst en nod per grupp kan lämnas utanför. Det bevisar minimum 29 − 10 = 19 för denna direkta avläsning. En metod med längre tidsförlopp eller andra startfält kan ha andra gränser.

### Ett test på en undanhållen startnod

Nod 1 ingick inte i de 19 mätstarterna. Med oavrundade sannolikheter och h = 0,002 gav metod A största absoluta fel 3,02 × 10⁻¹¹ i vikterna och 7,52 × 10⁻⁸ i p. Vi förutsade sedan den andra pulsen från nod 1 med de återvunna tillstånden. Största TV mot jämförelsekörningen med kända tillstånd blev 8,77 × 10⁻⁹ över de fyra tidsenheterna. Detta är en syntetisk kontroll inom samma modell och med samma integrator.

## Hur robust blev tidsvändningen?

Vi vände den ursprungliga vågens fas exakt och ändrade rörelsevariabeln med −2 gånger det uppskattade p. Det förutsätter kontroll över varje kant. Vi använde samma ursprungliga tillstånd för båda styrförsöken och simulerade mätningarna separat. En enstaka okänd våg har inte kopierats.

Vid h = 0,002 och nio decimaler i sannolikheterna gav direktmetoden 35,16 % tillbaka. Med en kvarts period mellan försöken blev det 99,99997 %. Tidssteget spelar stor roll. Redan vid h = 0,01 gav direktmetoden 99,9954 % med nio decimaler. Skillnaden mellan metoderna är alltså inte en fast prestandafaktor. Vi testade deterministisk avrundning, utan statistiskt mätbrus, fel i parametrarna eller osäkerhet i fasstyrningen.

## Numerisk kontroll och reproduktion

Huvudkörningen använde fjärde ordningens Runge–Kutta med steg 0,00125. Vid g = 4 var största relativa energifelet under 1,0 × 10⁻¹⁰ och största felet i sannolikhetssumman under 2,8 × 10⁻¹¹. Vid halvering från steg 0,0025 ändrades enskilda nodsannolikheter som mest med 2,37 × 10⁻⁸. De längre svepen med alla startnoder använde det grövre steget.

Vi kontrollerade återvägen med en oberoende metod som växlar mellan fri harmonisk rörelse och exakt vågutveckling med frysta q. Under vågsteget integreras kraften på p analytiskt i den frysta operatorns egenbas. Tre symmetriska delsteg med koefficienterna b, 1−2b, b och b = 1/(2−2^(1/3)) ger fjärde ordningen. Högsta skillnaden mellan metoderna i någon tillståndskomponent på framvägen var 1,33 × 10⁻⁷. Sannolikhetskurvorna för enbart fasvändning skilde sig som mest med 3,46 × 10⁻⁸. Hela återgången med den symmetriska metoden hade ett största tillståndsfel på 1,26 × 10⁻¹³.

Kör från paketets rot med Python 3.11 och NumPy, utan att stänga av assert-kontroller.

```
python experiments/feedback/study.py
python experiments/feedback/phase.py
python experiments/feedback/control.py
python experiments/feedback/probes.py
python experiments/feedback/quarter.py
```

Varje skript skriver resultaten till en JSON-fil med samma grundnamn. De två sista sparar även mätdata i sensors.npz respektive quarter.npz. model.py innehåller rörelseekvationerna. answer.json och geometry.json är indata från experiment 11. Nodnumreringen börjar vid noll i koden och vid ett i rapporten. Den sparade sfärbildens koordinater används endast för visningen.

## Bakgrund och gränser

Det finns etablerade modeller där en våg kopplas till svängningar hos ett material, exempelvis Peierlsmodellen i [A Reciprocal-Space Formulation of Mixed Quantum-Classical Dynamics](https://arxiv.org/abs/2103.06285). Här väljer vi själva hur kantsvängningarna påverkar graflaplacianen och hur de ger längder. För vinkelunderskott och total krökning, se [Discrete Gauss–Bonnet](https://brickisland.net/DDGSpring2016/wp-content/uploads/2016/02/DDG_CMUSpring2016_GeometricStructure.pdf#page=84).

Resultaten är syntetiska arbetsresultat för [dot-product-checks](https://github.com/izaxon/dot-product-checks/). De visar återkoppling i en vald matematisk modell. De ger ingen härledning av gravitation, ingen mätning av fysisk rumtid och ingen unik lag för hur geometri måste reagera på en våg.
