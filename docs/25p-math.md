# 25P · En ny cykel och ett beständigt pulspar

[Resultat](loop.md) · [Förhandsprotokoll](25p-protocol.md) · [25O:s bevis](25o-math.md) · [Lokala val](../experiments/loop/rule.cjs)

## 1. Vad en slutning tillför

Fysiska grannar är alla noder som delar en länk, oavsett bit. Den aktiva grafen innehåller endast tända länkar och deras ändnoder. Alla grader i resonemanget avser den aktiva grafen. En mörk nod har grad noll, ett löv grad ett.

Skriv $E$ för antalet tända länkar, $V$ för antalet noder med positiv grad och $C$ för antalet aktiva komponenter. Cykelrangen är

$$\beta=E-V+C.$$

Vid starten är $E=1$, $V=2$, $C=1$. Alla gamla val i 25O håller $C$ och $\beta$ konstanta. En vanlig tändning ansluter en mörk nod till en positiv nod. En gallring tar bort ett löv. Ett framsteg delar en tänd länk och flyttar två sidogrenar med fria ändar. Ett möte byter fästpunkter för sidogrenarna. Inget av dessa steg kan dela upp den aktiva komponenten.

Därför är två valda löv alltid förbundna i den aktiva grafen i vårt försök. Den lokala regeln vet inte detta. Med två separata aktiva komponenter skulle samma val också kunna förena komponenterna utan att skapa en cykel.

| Operation | Förändring i E | Förändring i V | Förändring i fysisk nodmängd | Förändring i β för en aktiv komponent |
|---|---:|---:|---:|---:|
| Vanlig tändning | 1 | 1 | 0 | 0 |
| Gallring | −1 | −1 | 0 | 0 |
| Framsteg | 1 | 1 | 2 | 0 |
| Vändning | 0 | 0 | 0 | 0 |
| Slutning på en befintlig länk | 1 | 0 | 0 | 1 |
| Ny bro | 3 | 2 | 2 | 1 |

För en bro är $u,v$ två löv utan direkt fysisk länk, med en gemensam mörk granne $w$. Låt $x,y$ vara deras respektive andra grannar längs släckta länkar. Dela länkarna $ux$ och $vy$ med nya noder $a,b$. Behåll $ax$ och $by$ släckta. Tänd $ua,ab,bv$. Länkarna till $w$ förblir släckta. Alla gamla fysiska förbindelser finns kvar som vägar. Alla noder har fortfarande tre grannar. Eftersom $a,b$ är nya skapas varken självöglor eller dubbla länkar, även om $x=y$.

Eftersom det före första slutningen finns en unik aktiv väg mellan löven uppstår exakt en aktiv cykel. Är vägen $d$ länkar lång blir cykellängden $d+1$ vid en tändning och $d+3$ vid en bro. Villkoret om minst sex noder används bara i bedömningen.

## 2. Varför de nya valen kan förbli avstängda av geometrin

Anta att tillståndet uppfyller [25O:s tillräckliga villkor](25o-math.md). Alla positiva noder bildar en ring med minst sex ringnoder och precis två motriktade pulser. Varje mörk nod har en positiv granne som inte är någon av de två mellannoderna på de långa grenarna. Anta också att inget extra slutningsval är tillåtet i den aktuella varianten.

**Sats.** Under fortsatt utveckling med samma regler förblir de enda möjliga händelserna framsteg och gemensamma vändningar.

**Bevis.** Enligt 25O kan inga gamla tändningar eller gallringar ske. Framstegen och vändningarna bevarar 25O:s villkor. Det återstår att visa att ett nytt slutningsval aldrig tillkommer.

De fyra löven behåller sina identiteter. Vändningen ändrar enbart deras grenars fästen på ringen. Vid ett framsteg flyttas en släckt kontakt från en positiv ringnod till en annan positiv ringnod. En annan släckt kontakt delas av en ny mörk nod. Den förra kontakten gick till en mellannod på en lång gren. Därmed ändras inga fysiska länkar mellan två löv. Detta bevarar frånvaron av möjliga direkta slutningar.

Ingen gammal mörk nod får en ny granne som är ett löv. Den nya mörka noden har som grannar en ny ringnod, en mellannod på en lång gren och högst en ytterligare nod som kan vara ett löv. Om den släckta länken som delas gick direkt till den framförvarande ringnoden blir även den tredje grannen en ringnod. Alltså kan inget par av löv få en ny gemensam mörk granne. Inte heller kan två tidigare angränsande löv förlora sin direkta kontakt. Det finns därför ingen ny bro att bygga. Induktion ger påståendet.

Med $m$ ringnoder vid slutningen och $s$ framsteg på ringen fram till första mötet finns då $L=m+s-4$ lediga platser. Mellan varje möte och nästa passerar paret samtliga lediga platser och lägger till lika många bakom sig. De följande intervallen i antalet framsteg blir

$$L,\;2L,\;4L,\;8L,\ldots$$

Räknas även vändningsoperationen tillkommer ett steg per intervall. Lagen gäller för varje fortsatt laglig händelseföljd. Det extra mätkravet att båda pulserna ska förflytta sig mellan möte ett och sju är separat. Vid ensidig förtur kan samma puls gå varje gång.

## 3. Exakt efteranalys av graf 52003864

Grafen valdes efter att den enda helt nakna ringen bland de 27 träffarna upptäckts. Beräkningen gäller denna graf, med idealiskt likformiga val vid varje steg. Vi undersöker en snävare klass av förlopp än huvudförsöket.

1. Börja med en av de 30 länkarna tänd. Förläng en enkel väg i endera änden. Tillåt inga grenar före slutningen.
2. Slut en ring med minst sex noder med det prövade valet.
3. Gör exakt sex vanliga tändningar. Kräv därefter det utökade villkoret i avsnitt 2. Inga andra operationer tillåts i denna räknade följd.

[Uppräkningen](../experiments/loop/exact.cjs) sparar delresultat för varje fysisk graf med samtliga bitar och nodnamn. Före slutning bestämmer vägens storlek hur långt vi har kommit. Efter slutning är ringlängden och antalet anslutna grennoder bestämda av grafen. Alla tillåtna fortsättningar i klassen ökar antalet tända länkar, så ingen rekursion kan återvända till samma tillstånd. Vi kan avbryta om färre än sex mörka noder skulle återstå vid slutningen.

Låt $D(G)$ vara antalet lagliga händelser i den fullständiga simuleringen och $B(G)$ de händelser som fortfarande följer den snäva klassen. För terminala träffar sätts sannolikheten till ett och för missar till noll. I övrigt gäller

$$P(G)=\frac{1}{D(G)}\sum_{e\in B(G)} P(eG).$$

Nämnaren omfattar alltså även alla andra val, inklusive rörelse, gallring och för tidig förgrening. Samma rekursion utan division räknar följder. Bråken räknas med heltal. [Resultattabellen](../experiments/loop/exact.csv) anger täljare och nämnare per startlänk.

| Variant | Möjliga startlänkar | Antal lyckade följder, summerat över startlänkar | Sannolikhet vid likformig startlänk |
|---|---:|---:|---:|
| Befintlig länk | 16 av 30 | 23 440 | cirka 1 på 1 910 192 |
| Ny bro | 28 av 30 | 92 744 | cirka 1 på 74 674 |

För just startlänken 4–17 finns 2 880 sådana följder med bro. Deras sammanlagda sannolikhet är $453809065019/21956126976000000$, cirka 1 på 48 382. Den enskilda följd som visas i webbsidan hade 4, 4, 4, 5, 7, 6, 7, 8, 7, 5 och 4 möjliga val i respektive steg. Just den följden har därför sannolikheten 1 på 105 369 600 givet startlänken. Den låga sannolikheten för ett i efterhand valt enskilt förlopp är inget signifikanstest.

Sannolikheterna här gäller att nå villkoret för fortsatt rytm. Ingen ytterligare slump krävs för att mötena ska fortsätta. Om båda pulserna dessutom måste gå mellan möte ett och sju blir sannolikheten för det tilläggskravet $1-2^{1-63L}$ givet $L$, eftersom varje framsteg har två likvärdiga val och det sker $63L$ framsteg. Detta tillägg ingår inte i tabellen.
