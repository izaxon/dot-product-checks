# Rätt våg, rätt flöde, rätt energi — hur mycket behöver sparas?

## Resultatet av nästa steg

10 december 2026. Vi har nu en reproducerbar undersökning av **fel som funktion av
lagringsbudget**. Den skiljer mellan att koda ett redan beräknat tillstånd och
att självständigt förutsäga framtiden med färre frihetsgrader.

[Utforska resultat och felgränser](https://izaxon.github.io/dot-product-checks/structure-budget.html)
eller [öppna 3D-labbet](https://izaxon.github.io/dot-product-checks/quantum3d.html?compare&probe=symmetric).

Tre slutsatser har konkret stöd i experimenten:

1. Släta och symmetriska vågtillstånd kan beskrivas med betydligt färre
   koefficienter än antalet cellvärden, om ett angivet kodningsfel tillåts.
2. En representation som beskriver startläget exakt kan ändå vara otillräcklig
   för framtiden: dynamiken kan skapa nya strukturer utanför representationen.
3. Små fel i täthet, hastighet eller total energi garanterar inte små fel i
   ström eller viskös dissipationshastighet. Gradienter måste ingå i kvalitetskravet.

Detta är kända typer av modellreduktion. Vårt bidrag här är en konkret,
granskningsbar mätning för dessa försök, inte en ny naturlag eller ett bevis på
minsta möjliga representation.

## Vad menar vi med en struktur?

I denna etapp är en struktur ett bestämt rumsligt sinus- eller Fouriermönster.
En koefficient anger hur mycket av mönstret som finns och dess fas. Flera
mönster adderas för att återge ett fält.

För vågen skriver vi schematiskt

\[
\psi(\mathbf x)\approx\sum_{j=1}^{K}c_j\phi_j(\mathbf x).
\]

Det byter cellvärden mot mönsterkoefficienter. I ett allmänt komplext vågfält
behöver varje koefficient fortfarande två reella tal. Informationen om fasen
har alltså inte försvunnit. Vinsten kommer när K kan vara mycket mindre än
antalet celler, eller när en känd symmetri gör några koefficienter överflödiga.

Basformeln, geometrin och ekvationen måste vara kända vid avkodning. Vi räknar
explicit med koefficienternas byte och med lagrade modindex eller basgränser.
En godtycklig inlärd bas skulle behöva en egen lagringspost; någon sådan bas
används inte här.

## 1. Den verkliga dubbelspaltsmodellens ögonblicksbilder

[Kod och full vågrapport](../experiments/results/wave-structure-budget.md) ·
[Alla mätvärden](../experiments/results/wave-structure-budget.json) ·
[Experimentkod](../experiments/wave-structure-budget.py).

Vi kör repots befintliga komplexa CPU-modell på 32³ celler med våglängd 12,
tidssteg 0,06 och absorberande kanter. Vi tar förutbestämda bilder vid
t = 0, 24, 48 och 72. Två källor provas: symmetrisk respektive förskjuten
8 längdenheter och faslutad 0,14 radianer per längdenhet i z.

En ortonormal tredimensionell sinustransform, DST-I, ger koefficienterna.
Vi behåller olika antal moder i två förutbestämda sorteringsordningar:
störst amplitudbidrag eller störst energibidrag i den fulla kubens sinusbasis.
Efter avkodningen återställs den interna hårdväggen. **Alla fel mäts på det
återställda fältet.** Energisorteringen är därför en heuristik; masken gör inte
de maskerade mönstren till en ortogonal egenbas för hela spaltproblemet.

### Godkänt betyder att fem kodningsfel klarar gränsen

| Storhet | Felmått |
|---|---|
| Hela komplexa vågen | Relativ L2, utan omnormalisering |
| Kvarvarande sannolikhet | Relativ skillnad i total normkvadrat |
| Sannolikhetstäthet | Relativ L1, utan att dölja massförlust |
| Sannolikhetsström | Relativ L2 över alla öppna gitterkanter |
| Kinetisk energi | Relativ skillnad i positiv gitterenergi |

Ett globalfasjusterat vågfel, normaliserad täthets-TV och energi per kvarvarande
sannolikhet redovisas också. De ersätter inte de fem kraven ovan.

### Minsta provade gemensamma budget vid 1 procents kodningsfel

Här används amplitudsorteringen. Samma kapacitet måste klara **samtliga fyra
ögonblicksbilder**, men vilka modindex som sparas väljs om från varje full bild.

| Källa | Komplexa moder | Reella amplitudvärden | Byte inklusive index | Andel av fulla amplituder |
|---|---:|---:|---:|---:|
| Symmetrisk dubbelspalt | 2 048 | 4 096 | 40 960 | 7,8125 % |
| Förskjuten och faslutad källa | 6 144 | 12 288 | 122 880 | 23,4375 % |
| Fulla cellamplituder | 32 768 | 65 536 | 524 288 | 100 % |

Varje komplex koefficient är 16 byte och varje UInt32-index 4 byte. Det motsvarar
12,8 respektive cirka 4,27 gånger mindre **kodad amplitudpayload** i dessa två
fall. Den delade masken, modellen och förlusthistoriken ingår inte i tabellen.
En fullständig simulering som också behöver tidigare detektorregistreringar
måste behålla eller återskapa dem separat.

Vid 0,1 procent kräver samma amplitudordning som mest 8 192 respektive 12 288
moder bland de testade budgetarna. Bättre precision kostar alltså fler värden.
Resultatet säger inget om huruvida en annan bas eller algoritm kunde göra bättre.

**Denna del är en kodning av färdiga tillstånd.** Den läser hela referensbilden
för att välja de viktigaste koefficienterna. Den implementerar ingen sluten
reducerad dubbelspaltssimulator. Avkodning och felmätning använder dessutom
täta arbetsarrayer. Varken GPU-minne, bildfrekvens eller körtid har förbättrats
och mätts av detta försök.

### Referensens noggrannhet

Halvering av tidssteget till 0,03 ger högst 0,03325 procents skillnad över de
fem storheterna och de åtta referensbilderna. Kodningsgränserna gäller mot den
angivna numeriska referensen. De är inte ett totalfel mot kontinuumets
Schrödingerekvation; rumslig konvergens har inte undersökts i denna etapp.

Energin beräknas med Hkin = 6J I − J A, J = 1/h². Den konstanta energiförskjutning
som inte behövs för labbets tidsutveckling måste väljas konsekvent när relativa
energifel jämförs. Vi kontrollerar energin både direkt och genom en oberoende
summa av kantbidrag inklusive saknade grannar, samt gränsen
0 ≤ Ekin ≤ 12J‖ψ‖². Absorption av sannolikhet är fortfarande inte viskös värme.

## 2. Nästan osynlig information kan bära mycket energi

Ett separat analytiskt kontrollfall är en fri periodisk våg i en dimension:

\[
\psi(x,t)=\sqrt{1-\epsilon^2}\,e^{i(x-t)}
  +\epsilon e^{i(64x-4096t)},\qquad\epsilon=0,009.
\]

Här gäller kontinuumets fria ekvation i ∂tψ = −∂xxψ. Det är en egen kontroll,
inte samma dispersion eller geometri som i 3D-gittret.

Den svaga moden bidrar med bara **0,0081 procent av sannolikheten**, men
**24,91 procent av den kinetiska energin**. Om den slängs blir vågens relativa
L2-fel 0,9 procent, täthetens normaliserade TV cirka 0,573 procent och strömmens
relativa L2-fel cirka **38,06 procent**. Täthetens masskänsliga relativa L1-fel
är cirka 1,146 procent; de två täthetsmåtten ska inte förväxlas.

Orsaken syns i E = Σk²|ck|²: snabbt varierande mönster får stor energivikt.
En liten sannolikhetsandel behöver därför inte betyda liten fysisk betydelse.

Med **båda** moderna behållna är tidsutvecklingen exakt inom denna ansats.
Två complex128-värden och två UInt32-index kräver 40 byte, jämfört med 8 192 byte
för 512 komplexa sampel. Full FFT-utveckling och den direkta tvåmodsformeln
överensstämmer till maximalt komponentfel 4,62e−15 i kontrollen. Den kända
modellen och tiden ingår som gemensam information; detta är ingen nedre
informationsgräns för det analytiskt kända exemplet.

Ytterligare ett exakt motexempel finns direkt i dubbelspaltsbilderna. Byt ψ
mot ψ*. Då är täthet och kinetisk energi oförändrade, medan strömmen byter
riktning. Strömmens relativa fel blir 200 procent. Att spara endast tätheten
kan alltså kasta bort avgörande information för nästa tidssteg.

## 3. Få strukturer som faktiskt utvecklas framåt i tiden

[Full flödesrapport](../experiments/results/flow-structure-budget.md) ·
[Alla mätvärden](../experiments/results/flow-structure-budget.json) ·
[Experimentkod](../experiments/flow-structure-budget.py).

Här löser vi periodisk inkompressibel Navier–Stokes i **två dimensioner**,
utan yttre drivning, på området [0,2π)². Referensen har 64² FFT-punkter,
viskositet ν = 0,03, tidssteg 0,005 och sluttid 3. Vi använder virvelfältet
plus en separat medelhastighet. Den icke-linjära produkten beräknas med
avaliaserad Fouriermetod och tidsintegreras med RK4.

De reducerade modellerna utvecklas självständigt från sina egna initialvillkor.
De får inte titta på referensens framtid. Vi mäter största felen i hastighet,
fluktuationsenergi och momentan viskös dissipation vid 31 förutbestämda tider.
Dessutom kontrolleras felet i den integrerade viskösa värmen vid sluttiden.

### Ett slutet skjuvflöde

Ett enda sinusmönster med fast vågtal har noll självadvektion. Det kan dämpas
och förflyttas utan att några andra moder uppstår. Ett konjugatpar, alltså
två reella virvelkoefficienter, räcker. Med medelhastighet, värmeintegral och
modkoordinater är den kodade representationen **44 byte**.

Den bevarar de relevanta storheterna och jämförs också med den analytiska
lösningen. Det är ett konkret exempel på att få strukturer räcker för hela
framtiden inom de angivna villkoren.

### Två initiala mönster som skapar fler

Startfältet ω = 1,6 cos(x) + 1,4 cos(x+2y) är exakt två konjugatpar. Modellen
som endast behåller dessa par är alltså exakt vid t = 0. Senare producerar
advektionen nya vågtal. Som mest ligger **8,80 procent av fluktuationsenergin
utanför startstödet**. Den modell som förbjuder de nya moderna når
**47,38 procents hastighetsfel** under testintervallet.

De minsta provade kvadratbaserna som klarar samtliga krav är:

| Felgräns | Högsta vågtal per axel | Reella virvelkoefficienter | Byte inklusive medelhastighet, värme och bas |
|---|---:|---:|---:|
| 1 % | 7 | 224 | 1 820 |
| 0,1 % | 10 | 440 | 3 548 |

Vid 1-procentsvalet är största hastighetsfelet 0,637 procent, energifelet
0,00180 procent, dissipationsfelet 0,0412 procent och felet i slutlig värme
0,00675 procent. En full 64²-bild med två Float64-hastighetskomponenter är
65 536 byte. Ett virvelfält på samma nät med separat medelhastighet är
32 784 byte. Den andra jämförelsen visar att en del av vinsten redan kommer
från den kända inkompressibla 2D-strukturen, innan vi reducerar antalet moder.

Den använda FFT-tidsintegratorn allokerar fortfarande täta arrayer. De 1 820
byten ovan är en faktiskt allokerad och återläst **kodning av det behållna
dynamiska tillståndet**, inte hela processens minne. Vi jämför också med den
fulla spektrala referensens eget koefficientformat i JSON.

Skillnaden mellan bild och framtidsmodell är mätbar även nära gränsen: basen
med högsta vågtal 6 återger referensens ögonblicksbilder med högst 0,938 procents
hastighetsfel. När samma bas utvecklas självständigt blir felet 1,418 procent.

### Nästan rätt rörelse, fel dissipationshastighet

Ett annat skjuvfall innehåller en fin mod med endast 0,8 procent av den grova
modens hastighetsamplitud, men 20 gånger högre vågtal. Om vi kastar den får vi:

| Storhet | Största relativa fel |
|---|---:|
| Hastighet | 0,800 % |
| Kinetisk fluktuationsenergi | 0,00640 % |
| Momentan viskös dissipation | **2,496 %** |

En representation på 44 byte klarar alltså hastighet och energi vid
1 procent, men behöver utökas till 64 byte för att även klara dissipation.
Den finare moden dämpas snabbt; felet i slutlig integrerad värme är därför
mindre, cirka 0,0388 procent. Momentan energiförlust och totalt förlorad energi
är olika kvalitetskrav.

För dessa periodiska inkompressibla 2D-flöden gäller

\[
E=\tfrac12\sum_{\mathbf k\ne0}
  \frac{|\omega_{\mathbf k}|^2}{|\mathbf k|^2},\qquad
D=\nu\sum_{\mathbf k\ne0}|\omega_{\mathbf k}|^2,
\qquad\dot E=-D.
\]

Småskaliga hastighetsvariationer kan därför vara viktigare för D än för E.
Vi integrerar värmen som en separat ekvation H′ = D och kontrollerar att
E(0) − E(t) − H(t) är nära noll. Värmen sätts inte i efterhand till
energidifferensen. Detta är energibokföring per massa, ingen temperatursimulering.

## 4. Gränsen handlar om dynamisk slutenhet

För en linjär våg med generator G, en ortonormal vald bas U och projektorn
P = UU* är den centrala frågan om

\[
(I-P)GU=0.
\]

Om starttillståndet ligger i basen och detta villkor gäller, skapar utvecklingen
inga komponenter utanför den. För ett slutet Schrödingersystem är G = −iH/ℏ.
Absorption måste också ingå i G när den finns. Den fria periodiska tvåmodsvågen
är ett exempel på ett sådant slutet delrum.

För ett icke-linjärt flöde med högerled F blir en motsvarande indikator

\[
r=(I-P)F(Ua).
\]

Den mäter den del av den omedelbara förändringen som basen inte kan uttrycka.
I tvåmodsflödet uppstår denna residual redan vid start, trots exakt startfält.
Vi kontrollerar de första nybildade moderna mot en separat analytisk
härledning av den icke-linjära termen.

Liten residual under ett enskilt steg är inte en garanti för litet framtida
fel. Den måste kombineras med tidsintervall, stabilitet, ackumulerat fel och
de storheter vi faktiskt vill bevara.

## 5. Konkreta beslut för nästa algoritm

Resultaten motiverar följande nästa experiment, som **ännu inte är implementerat**:

1. Börja med en liten fysisk bas, med de modpar och symmetrier som måste
   bevaras för ett giltigt tillstånd.
2. Utveckla koefficienterna och uppskatta vilken förändring som hamnar
   utanför basen. Utvärdera även ström- och gradientkänsliga krav.
3. Lägg till moder när dessa indikatorer passerar i förväg bestämda gränser.
4. Ta bort moder först när borttagningen klarar alla valda felkrav.
5. Håll fysisk viskös omvandling, absorberad sannolikhet och numerisk
   projektionsförlust i separata bokföringar.
6. Mät hela kostnaden: bas/index, koefficienter, historik, arbetsminne,
   urval, uppdatering och eventuell återuppbyggnad till celler.

Att kasta bort en mod ger inte automatiskt fysisk viskositet. Om energi
försvinner vid komprimeringen är det först en representationsförlust. En
eventuell fysisk modell för de utelämnade skalornas återverkan måste härledas
eller valideras för sig. Vi har testat viskös omvandling och global
energiöverföringsbalans; ett korrekt energiflöde mellan varje par av skalor
har inte validerats separat.

## Validering och reproduktion

- Vågen: sex separata kontroller av energistencil, sinusegenmoder, faktisk
  indexpayload, full återvinning, fas/ström, norm och analytiskt högvågtalsfall.
- Varje vågbild: full modmängd återger referensen inom 2e−12 i felmåtten.
- Vågreferensen: halvt tidssteg; största skillnad 0,03325 procent. Samma
  rumsliga gitter och mask används.
- Flödet: halvt tidssteg och större nät 96²; största hastighetsskillnader
  är cirka 4,03e−10 respektive 1,76e−8 som relativa bråk.
- Divergens, konjugatsymmetri, energi- och enstrofibalans samt analytisk
  modbildning kontrolleras. En ν = 0-körning ger exakt noll viskös värme och
  relativ energidrift cirka 3,06e−13.
- Oberoende granskning jämförde dessutom FFT-högerledet med direkt
  modkonvolution och vågens ström med kontinuitetsekvationen.

```sh
python tests/wave-structure-budget.py
python experiments/wave-structure-budget.py
python experiments/flow-structure-budget.py
python scripts/build-structure-report.py
node scripts/inline-quantum-styles.mjs --check
```

Node behövs för att exportera den befintliga vågmodellens tillstånd; Python
behöver NumPy och SciPy. Tillfälliga binära vågbilder rensas automatiskt.
Fullständiga JSON-resultat och Markdown-rapporter sparas i experiments/results.
Rapportsidans data och stil bäddas in i HTML och kräver ingen WebGL.

Kontrollerna gäller dessa förutbestämda fall och mättider. De visar inget
allmänt felbevis för alla mellanliggande tidpunkter, ingen långtidsturbulens,
ingen 3D-Navier–Stokes-lösning och ingen universell kompressionsgräns.

## Vetenskaplig bakgrund

- [Kumar & Sarovar: On Model Reduction for Quantum Dynamics: Symmetries and
  Invariant Subspaces (2014)](https://arxiv.org/abs/1406.7069) skiljer exakt
  reduktion i invarianta delrum från approximativ projektion.
- [Smith, Moehlis & Holmes: Low-Dimensional Modelling of Turbulence Using the
  Proper Orthogonal Decomposition (2005)](https://sites.me.ucsb.edu/~moehlis/moehlis_papers/tutorial_pub.pdf)
  beskriver känd reduktion med få moder, vald energinorm och icke-linjär koppling.
- [Schlatter & Rezaeiravesh, KTH: Pseudo-spectral method and aliasing
  errors](https://kth-nek5000.github.io/kthNekBook/_md/spectral/pseudo.html)
  beskriver Fourierprodukternas konvolution och avaliasering.
- [Hesthaven, Pagliantini & Ripamonti: Rank-adaptive structure-preserving
  model order reduction of Hamiltonian systems (2022)](https://arxiv.org/abs/2007.13153)
  visar etablerad forskning om att ändra reducerad dimension med felindikatorer
  samtidigt som Hamiltonsk struktur bevaras. Deras metod är inte implementerad
  här, och deras prestandaresultat överförs inte till vår kod.
