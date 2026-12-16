# 24B · Sitter en knuff kvar utan kantminne?

16 december 2026 · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/07e10450dca54b8526c31a23934a705c6dadfc99/docs/impulse-protocol.md) · [Interaktiv HTML att spara och öppna lokalt](https://raw.githubusercontent.com/izaxon/dot-product-checks/research/wave-flow/docs/knuff-utan-minne.html) · [Mätvärden](../experiments/impulse/cases.csv) · [Grundhypotes](foundation.md)

**Ja, i den undersökta dubbelringen.** 31 av 64 nya starter bildade ett paket enligt urvalet. Alla 31 hade ett kvarvarande riktat strömsvar utan kantminne. 28 höll sig också samlade och klarade därmed hela testet. När samma kantvikter som i den ostörda vågen spelades upp oavsett knuffen klarade bara ett paket testet.

Den avgörande skillnaden i denna jämförelse är att vågen får påverka sina kopplingar efter knuffen. Det räckte att vikterna beräknades från vågens aktuella tillstånd. Resultatet visar en form av kvarvarande rörelse på en bestämd tidsskala. Det etablerar ingen universell trög massa.

![Jämförelse av fyra modeller med samma vågpaket](knuff-utan-minne.png)

## Vad mätte vi?

I [24A](reduction.md) frågade vi om intensiteten kunde samlas. Nu tog vi nya frön 240200–240263 och valde, för varje start, det första tillfälle då minst halva intensiteten hade legat i ett flyttbart sjufönster under 80 tidsenheter och cirkelmomentets belopp var minst 0,35 vid sista provet. Det gav 31 paket och 33 övriga starter. Vi gjorde urvalet före knuffen. Andelar nedan gäller dessa 31 paket.

Vi kopierade varje våg och ändrade fasen lika mycket åt motsatta håll med den periodiska profilen från [14](inertia.md). En tredje kopia fick ingen knuff. Vid start var alla intensiteter identiska. Fasändringen var den enda knuffen. Vi använde fyra sätt att fortsätta.

| Modell | Vad händer efter knuffen? |
|---|---|
| R, utan kantminne | Varje kant följer den knuffade vågen direkt genom sin jämviktsvikt. |
| Dₑ, svängande | Varje kant börjar i den ostörda vågens jämvikt med noll hastighet. Sedan får den svänga. |
| F, fryst | Vikterna förblir vad de var omedelbart före knuffen. |
| P, uppspelning | Vikterna följer R:s ostörda kopia vid varje delsteg. Knuffen får alltså ingen återverkan på vikterna. |

Den ostörda R-kopian och den ostörda P-kopian följer samma bana. F och P är styrda kontroller. Den givna grafen och motfasen mellan ringarna finns kvar i alla fyra modeller.

### Ett försprång kan finnas kvar även när rörelsen har vänt

J är summan av de riktade intensitetsströmmarna längs båda ringarna. Vi sätter A(t) = (J₊(t) − J₋(t))/(2h) med h = 0,01. Knuffens riktade bidrag framträder även om det ostörda paketet redan var på väg någonstans. B är medelvärdet av A från tid 8 till 10. Vi integrerar strömmen vid alla RK4-delsteg.

För godkänt krävs positivt omedelbart svar A(0), minst 25 % av detta svar kvar i B, positiv sammanlagd transportskillnad från 0 till 10 och minst 50 % koncentration i ett sjufönster i alla tre kopior vid varje prov till och med 10. Samtliga villkor var [låsta före körning](impulse-protocol.md).

| Modell | Klarar transporten | Håller ihop | Klarar båda | Median av B/A(0) | Skillnad mellan centrum vid 10 |
|---|---:|---:|---:|---:|---:|
| R | 31 | 28 | **28/31** | +104,3 % | +0,703 platser |
| Dₑ | 31 | 28 | **28/31** | +103,3 % | +0,707 platser |
| F | 1 | 29 | 1/31 | −42,9 % | +0,069 platser |
| P | 1 | 28 | 1/31 | −137,9 % | −0,201 platser |

Sista kolumnen är medianen av pluskopians position minus minuskopians, följd kontinuerligt över ringens skarv. Den frysta modellen visar varför vi mätte sen ström. Medianen för försprånget är fortfarande positiv fast medianen för strömsvaret är negativ. Över 100 % betyder att den riktade strömskillnaden vid mättillfället är större än vid start. Det är ingen ökning av total energi.

**Huvudbeslutet är godkänt.** I R blev andelen 90,3 % med ett 95-procentigt Wilsonintervall på 75,1–96,7 % under antagandet om oberoende starter ur samma fördelning. Kravet var minst hälften av minst 16 kvalificerade paket. Fröna 240227, 240235 och 240259 föll på koncentrationskravet i både R och Dₑ. Samma klassificering innebär ingen bevisad likvärdighet mellan modellerna.

**Återkopplingstestet är också godkänt.** För varje enskilt paket var B större i R än i P. Det ger ett ensidigt exakt teckentest med p = 2⁻³¹ ≈ 4,66 × 10⁻¹⁰ vid lika sannolik riktning och oberoende frön. Medianen av de parade skillnaderna i B var 4,503. Detta är en annan fråga än hur många som klarar hela paketkriteriet.

## Håller resultatet längre?

| Tid och knuffstyrka | R | Dₑ | F | P | B större i R än P |
|---|---:|---:|---:|---:|---:|
| 10, h = 0,01 | 28 | 28 | 1 | 1 | 31/31 |
| 10, h = 0,005 | 28 | 28 | 1 | 1 | 31/31 |
| 20, h = 0,01 | 25 | 24 | 9 | 7 | 20/31 |
| 20, h = 0,005 | 24 | 22 | 9 | 7 | 20/31 |

Vid tid 20 används den sista tvåtidsperioden 18–20 för B och hela intervallet 0–20 för koncentration och sammanlagd transport. I R klarar 30 av 31 transporten, 26 håller sig samlade och 25 uppfyller båda villkoren vid h = 0,01. Ett motsvarande teckentest mot P vid 20 ger p ≈ 0,075. Fördelen i sen ström är alltså tidsberoende. Påståendet att återkoppling alltid ger större strömsvar än uppspelning motsägs av 11 fall redan då.

### Transport och form

Nettotransporten är integralen av J, i ringsteg vid norm ett. Den följer även svag intensitet långt från paketet. Ett geometriskt centrum från första cirkelmomentet och den integrerade strömmen kan därför ge olika tal. Samtliga cirkelmoment klarade gränsen r ≥ 0,20 till tid 10. Vi jämför också kvadratrötterna av intensitetsprofilerna efter bästa heltalsförskjutning mot ostörd kopia och tar det lägre överlappet för de två knuffriktningarna.

| Median vid 10 | Ostörd nettotransport | Transportskillnad plus mot minus | Formöverlapp |
|---|---:|---:|---:|
| R | +0,014 | +0,377 | 0,9944 |
| Dₑ | +0,012 | +0,367 | 0,9949 |
| F | −0,102 | +0,040 | 0,9995 |
| P | +0,014 | −0,179 | 0,9993 |

Halverad knuff minskade transportskillnaden i R från 0,377 till 0,188. Ett stort formöverlapp kan också uppstå hos en topp som sitter still.

### Går strömmen genom själva paketet?

Den här efteranalysen ingick inte i beslutet. Vi återberäknade R med integratorn från 24A. Vid varje tidpunkt från 8 till 10 valde vi de sju starkaste sammanhängande platserna i den **ostörda** vågen. Samma fönster användes för båda knuffriktningarna. Vi delade strömsvaret mellan kanter inuti fönstret, kanter över gränsen och övriga kanter.

- Den inre delen av B var positiv för alla 31 paket och större än halva nettosvaret i 27 fall. I 26 fall var den större än summan av absolutbeloppen av gränsens och utsidans bidrag.
- För fem respektive nio platser var den inre delen positiv i 29 respektive 31 fall. Den översteg halva nettot i 22 respektive 30 fall.
- [De tre delarna](../experiments/impulse/regions.csv) kan ha motsatta tecken. En del kan därför vara större än nettot. Summan med separat trapetsintegrering avvek som mest 1,58 × 10⁻⁷ från huvudkörningens B.

Det talar emot att svaret helt kommer från en avlägsen svag våg. Mätningen avser ström på utvalda kanter. Den spårar ingen individuell materiell partikel, och ett rörligt fönster kan byta vilken topp det följer.

## Varför den första responsen skiljer sig lite

Före knuffen har R och Dₑ samma våg och vikter. Under själva fasändringen hinner R följa med omedelbart. Sätt b = zᵢ* zⱼ längs en ringkant, s = |zᵢ − zⱼ|² och Δf = fⱼ − fᵢ för den valda fasprofilen. Då blir kantens svar

```text
s′(0) = 2 Im(b) Δf
J(h) = 2 w(s(h)) Im(b exp(i h Δf))
J′(0) = [2 w Re(b) + 4 w′(s) Im(b)²] Δf.
```

Här avser primtecknet på J och s derivatan efter h. I [24A](reduction-protocol.md) är w′(s) = −3 sech⁴(q)/(1 + 2 q tanh q) för g = 12. För den omedelbara **centrumhastigheten** tillkommer ytterligare en faktor Δf vid summering enligt [14](inertia.md). Därmed gäller

```text
D_R − D_fryst = 4 Σ w′(s) Im(b)² (Δf)² ≤ 0.
```

Detta är en analytisk gräns vid knuffögonblicket för denna fasprofil. Den avser ett annat mått än den summerade strömmens A. I de 31 fallen sänkte den omedelbara anpassningen centrumresponsen med i median 0,41 %. Att R får ett mycket större sent rörelsesvar än fryst nät kan alltså inte förklaras med en starkare första centrumknuff.

## Kontroller och reproduktion

[Resultat per frö](../experiments/impulse/cases.csv) · [Sammanställning](../experiments/impulse/summary.json) · [Tidsserier](../experiments/impulse/traces.npz) · [Kod](../experiments/impulse/)

- Den fulla grafen med 64 noder följdes med RK4, först med tidssteg 0,005 och sedan 0,0025. Alla 64 beredningar gjordes om. Samma 31 frön valdes vid samma tider. Ingen av de 64 klassificeringarna för R ändrades. Vid det finare steget var största normdriften under 3,11 × 10⁻¹¹ och största normaliserade energidriften under 5,92 × 10⁻¹¹. P har pålagda vikter och undantas från energikravet.
- Första centrumresponsen kontrollerades med symmetriska differenser genom 24A-koden. Maximal avvikelse var under 2,08 × 10⁻⁹. För första paketet jämfördes R och Dₑ för alla fem knuffstyrkor mot 24A:s integrator, med avvikelse under 2 × 10⁻¹⁶ i platsintensitet. Koderna delar lösare för jämviktsvikten. Det är en implementationskontroll inom projektet.
- Totalt gjordes 128 beredningar och 1 240 fortsättningar, varav 248 utan knuff, före kompletterande kontroller. Variabeln sub i filerna är antalet steg per halv tidsenhet. I traces.npz är A den momentana teckenberoende strömskillnaden dividerad med 2h, X dess integral. Axlarna är frö, modell (R, Dₑ, F, P) och 81 prov från 0 till 20. CSV-filen har en rad per frö, modell, tidssteg, horisont och positiv knuffstyrka.

Kör från projektroten med Python 3.11 och NumPy 2.4.6. För HTML-test och skärmbild används Playwright för Node med Chromium. De arkiverade tabellerna och tidsserierna kan verifieras utan kompilator.

```text
python experiments/impulse/verify.py
python experiments/impulse/build.py
node experiments/impulse/check-report.cjs
```

För att simulera på nytt, kompilera först [24A:s kernel.cpp](reduction.md) och därefter den nya integratorn. I en x64-utvecklarterminal för Visual Studio körs följande. Under Linux kan motsvarande bibliotek kompileras med `c++ -O3 -std=c++17 -fPIC -shared` och filnamnen kernel.so respektive impulse.so i samma kataloger som källorna.

```text
cl /std:c++17 /O2 /fp:precise /EHsc /LD experiments/reduction/kernel.cpp /Fe:experiments/reduction/kernel.dll
cl /std:c++17 /O2 /fp:precise /EHsc /LD experiments/impulse/dynamics.cpp /Fe:experiments/impulse/impulse.dll
python experiments/impulse/prepare.py
python experiments/impulse/experiment.py
python experiments/impulse/analyse.py
python experiments/impulse/local.py
python experiments/impulse/verify.py
```

Fulla arbetsarrayer och kompilerade bibliotek sparas lokalt utanför Git. En omkörning uppdaterar rapportdata. Kontrollerna i verify.py jämför mot de här redovisade resultaten.

## Nästa prövning

Kan en andra våg påverka den första även i R? En lokal ändring av ena paketets fas är ett sätt att skilja vanlig interferens från återkoppling. Jämför samma våg med fria kopplingar och med uppspelning från den ostörda banan, vid flera avstånd och faser. Följ den andra koncentrationens ström i ett på förhand valt område. Utan självständiga kantvariabler kan R inte bära en signal mellan helt frånkopplade komponenter.
