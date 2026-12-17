# 25G · Två avståndslagar och en bit som kan läsas ur grafen

[Försöket](single.md) · [Förhandsprotokoll](25g-protocol.md) · [Lokal regel](../experiments/single/law.cjs)

En enkel sammanhängande trevalent graf bär en enda riktad etta u→v. Varje steg ersätter v med tre sammanbundna hörn, ett för varje gammal granne. En port betyder här förbindelsen till en viss granne. En permutation av v:s portar bestämmer vart ettan går längs en ärvd kant. Vid varje delning följer den ärvda kanten med sitt nya hörn. De tre inre kanterna är nya. Alla avstånd nedan är längder på kortaste vägar i respektive ögonblicksbild.

## 1. Den senaste delningen kan återställas lokalt

Regeln väljer en transposition eller identiteten på portarna. Det framgår av [definitionen](25g-protocol.md). Valet görs på den gamla grafen oberoende av vilken port som bär ankomsten. Inga namn eller relativa vinklar förekommer. Det räcker att se inom tre kantsteg från v, eftersom vi som längst frågar om en nod två steg bort ingår i en triangel.

Ettans nya källa ligger i den nytillkomna triangeln. Den tillhör bara den triangeln. Varje hörn har precis en yttre granne, och de tre yttre grannarna är olika eftersom ursprungsgrafen var enkel. En annan triangel genom ett hörn skulle kräva att två av hörnen delade yttre granne.

Dra ihop den entydiga triangeln vid källan. På den återställda grafen är utgångsporten känd eftersom ettans mål är kvar. Beräkna samma permutation och använd den på utgångsporten. Den är sin egen invers och ger därför exakt den gamla ingången. Sätt ettan från den grannen till den återställda noden. Inga tidsstämplar, gamla id:n eller sparade steg behövs. Det gäller upp till omnumrering. Uppdateringen är injektiv och har en invers på sin bild. Den är inte surjektiv på hela tillståndsrummet, exempelvis kan K₄ inte ha en mindre enkel trevalent föregångare.

Efter t steg är antalet noder $N_0+2t$, antalet kanter $E_0+3t$ och antalet tända riktningar exakt ett. Antalet riktade bitplatser är $3N_t$. Ettans position kan generellt kräva upp till $\lceil\log_2(3N_t)\rceil$ bitar givet en numrerad graf. Grafen behöver också beskrivas. På den bestämda banan räcker frö, regel och stegtal för att rekonstruera allt.

## 2. Symmetrin som tvingar fram en vändning

Antag att en symmetri i det aktuella tillståndet fixerar u och v men byter de två andra grannarna till v. Om en deterministisk, namnoberoende regel väljer en av dessa skulle omnumreringen tvinga den att välja den andra i samma tillstånd. Det enda möjliga valet bland de tre ärvda kanterna är därför returporten.

I K₄ med A→B ger bytet av C och D den symmetrin. I prismat med en puls mellan två motsvarande hörn, exempelvis B′→B, kan vi samtidigt spegla båda trianglarna så att deras övriga hörn byter plats. I båda fallen byter speglingen sidogrenarna i **båda** ändar av pulskanten. Efter delning fixeras hörnet mot föregående sändare, de två andra byts och samma spegling fungerar igen. Induktion ger vändning i varje steg.

Detta hinder gäller alla regler med de angivna villkoren, ett enda val på en ärvd kant och samma symmetriska delning. Det hindrar varken andra delningsoperationer eller regler med en extra markering eller slump. En rättvis slantsingling skulle kosta en slumpbit för ett likformigt val mellan två grenar. Vi använder ingen sådan källa.

## 3. En ring som fördubblas

Skriv prismat som två trianglar ABD och A′B′D′ med kanter AA′, BB′ och DD′. En T-nod är en nod som ingår i en triangel. Börja med A→B. Första varvets mottagare blir i ordning **B, D, D′, B′**.

- Vid B har både A och D en yttre granne som är T. De två inre portarna byts, så pulsen går till D.
- Vid D har den första triangeln brutits upp. Den nyss skapade grannen mot B och grannen D′ är T, medan A är utanför trianglar. Pulsen går till D′.
- Vid D′ ligger den andra triangeln kvar. B′ har en yttre granne i den nya B-triangeln. A′:s yttre granne A är utanför trianglar. Valet blir B′.
- Vid B′ fungerar samma resonemang som vid D. Pulsen går in i den nya triangeln som ersatte B, från sidan som vetter mot B′.

Efter detta består ytterkanten av fyra block. Varje block har två hörn längs ringen och ett tredje, inre hörn som ansluter till föregående nivå. Det finns en kant mellan de två ringhörnen, och båda är förbundna med det inre hörnet. Det inre hörnets granne mot föregående nivå ligger utanför trianglar. I första varvet utgör A och A′ den föregående nivån. De förblir förbundna med varandra.

**Induktionssteg.** När pulsen når ett intakt blocks första ringhörn kommer den från föregående block. Det andra ringhörnets yttre granne är T eftersom nästa block är intakt eller redan utbytt mot nya trianglar. Det inre hörnets yttre granne är utanför trianglar. Därmed går pulsen vidare till det andra ringhörnet.

När det första ringhörnet delats ligger det andra inte längre i en triangel. Dess grannar på ringen är nu båda T och det gamla inre hörnet är utanför trianglar. Pulsen går till nästa block. Det gamla inre hörnet har efter båda delningarna fått två nya grannar som inte är sammanbundna med varandra och inte heller med dess gamla förälder. Det blir därmed en nod utanför trianglar på nästa inre nivå. De båda delade ringhörnen har blivit två nya block. När varvet sluts gäller åter induktionsantagandet med dubbelt så många block.

Detta bevisar de uteblivna vändningarna. Vid slutet av varv r, för $r\ge1$, gäller

$$
t_r=4(2^r-1),\qquad N_r=8\cdot 2^r-2,\qquad L_{r+1}=4\cdot2^r.
$$

Här är L längden på nästa varv. Utgångarna under ett varv använder alla dess ringkanter en gång. Varje gammal ringkant ärvs och varje delat ringhörn lägger till en ringkant. Antalet olika använda utgångskanter till och med varv r är därför $4\cdot2^{r-1}$. Den första ingången A→B ligger utanför ringen. Räkning av ankomster och utsändningar har därför olika ändpunkter och kan skilja med en kant.

K₄ är den enda enkla trevalenta grafen på fyra noder. En sådan graf behöver minst fyra noder och antalet måste vara jämnt eftersom gradsumman är jämn. Prismat visar att sex noder räcker. Det är alltså ett **minsta frö i denna modell för rörelse utan vändning**. Alla tolv riktade starter längs en triangelsida är ekvivalenta under omnumrering. De sex återstående är ekvivalenta med B′→B.

## 4. Två olika avståndslagar

**Ringen.** Låt A och A′ ha nivå noll. Efter r varv ligger de senaste blockens inre hörn på nivå r och ringhörnen på nivå r+1. Varje nod på positiv nivå har en granne inåt. Ingen kant hoppar över en nivå. Pulsen har vid en varvgräns sitt nästa mål ovanför A. Kortaste avståndet till A är därför exakt r+1. Även mellan varv ligger nästa mål minst lika många nivåer ut som vid varvets början. Det går alltså obegränsat långt från A, trots att detta avstånd växer mycket långsammare än antalet steg.

Vägen via A och A′ ger diameter högst $2r+3$ vid varvgränserna. Under ett pågående varv tillkommer högst en ny nivå. En trevalent graf har högst $1+3(2^k-1)$ noder i en boll med radie k. För $k=\lfloor\log_2(N/6)\rfloor$ ligger minst hälften av noderna utanför varje sådan boll. Därmed växer medelavståndet minst som en positiv konstant gånger $\log N$. Tillsammans med den övre gränsen ger det $D=\Theta(\log N)$.

**Vändningarna.** Följ den ärvda pulskanten. Vid delning av ena änden blir hörnet som vetter mot motsatta änden ny ändpunkt. De övriga två bildar ett tvärpar med var sin länk till tidigare sidogrenar. Varje ny delning fogar därmed ett tvärpar till en av två växande stegar. De har längder som skiljer högst ett. Deras inre ändar möts vid pulskanten och deras yttre ändar sitter kvar i resterna av fröet.

För att se en undre gräns kan vi välja två grupper på samma stege av längd m. Ta alla tvärpar med index mellan m/8 och m/4 i den ena gruppen och mellan m/2 och 5m/8 i den andra, avrundat inåt. Båda grupperna har storlek proportionell mot N. En väg som stannar i stegen måste gå minst m/4 nivåer. Den som lämnar stegen måste först nå en av dess ändar, minst m/8 nivåer från första gruppen upp till avrundning. En positiv andel av alla nodpar har alltså avstånd proportionellt mot N. Ingen kortaste väg behöver fler än N−1 steg. Därför är $D=\Theta(N)$.

Skillnaden är asymptotisk. Den gäller grafavstånd, inte en uppmätt fysisk dimension eller signalens restid mellan godtyckliga punkter.

## 5. Efterresultat · en avläsbar bit i geometrin

Prismat har två trianglar. En delning förstör alla trianglar genom mottagaren och skapar exakt en ny. I vändningsfallet ligger mottagaren alltid i exakt en triangel. I ringfallet ligger första mottagaren i varje par i exakt en triangel och den andra i ingen. Detta gäller även första varvet enligt avsnitt 3. Antalet trianglar vid steg t blir därför

$$
T_{\rm mellan}(t)=2,\qquad T_{\rm sida}(t)=2+\lfloor t/2\rfloor.
$$

Från steg 2 kan man avgöra vilken av de båda startklasserna som användes genom att enbart fråga om det finns fler än två trianglar. Man behöver varken se pulsen, namnen, startkartan eller klockan förutsatt att man känner till modellen, de två alternativen och att minst två steg gått. Avläsningen är global. Den ger ett binärt val mellan två klasser, inte exakt vilken av de 18 riktade kanterna som valdes. Vid lika sannolika klasser motsvarar detta en bit.
