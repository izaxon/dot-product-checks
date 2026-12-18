# 25Q · Vad kan lokala ändringar garantera?

[Resultat](gradient.md) · [Lokal regel](../experiments/gradient/rule.cjs) · [25P:s villkor](25p-math.md)

Vi studerar en tänd ring med minst sex noder och precis två motriktade pulser. Varje puls har två intilliggande förgreningar med varsin sidogren, en lång och en kort. Vi antar 25P:s tillräckliga villkor. Bland annat är extra tändningar, gallring och slutningar uteslutna vid den första kontakten. Villkoren efter en ändring måste prövas på nytt.

Skriv $l_i$ för sidogrenens längd och $c_i$ för antalet angränsande förgreningar längs tända länkar. Indexet $i$ används av observatören. Vid mötet får de fyra fästena, lästa i ordning längs vägen,

$$l=(2,1,1,2),\qquad c=(1,2,2,1).$$

Målet är $l=(1,2,2,1)$. Utfallet bedöms utifrån riktningen hos grenparen. Omformningen av en gren kan ändra vilken nod som är dess yttersta spets.

## 1. Två lokala byten är exakt likvärdiga med den gamla vändningen

Betrakta summan $F=\sum_i c_i l_i$ när fästena ligger stilla. Om två angränsande fästen med $c_i<c_j$ har $l_i>l_j$, ökar ett byte summan med

$$\Delta F=(c_j-c_i)(l_i-l_j)>0.$$

Regeln behöver bara känna till de två jämförelserna. Summan används inte av programmet. Den är heller ingen bevarad energi. Fästenas grannskap kan ändras vid rörelse.

I startläget kan endast det vänstra eller det högra ytterparet byta plats. De två mittersta fästena har samma täthet. Efter första bytet har vi antingen $l=(1,2,1,2)$ eller dess spegelbild. Bara det återstående ytterparet får nu byta plats. Båda bytena ger tillsammans $F=10$ från ursprungliga $F=8$.

De två bytena använder åtskilda fästen och sidogrenar. Därför kan de göras i valfri ordning med exakt samma slutliga fysiska länkar, nodnamn och bitar som i 25N:s gemensamma vändning. Inget löv får en ny mörk granne och inga släckta länkar ändras. De förgreningar som bär löv förblir tätt intill andra förgreningar. Det finns därför ingen ny tändning, gallring eller slutning under mellansteget. Likheten avser grafens tillstånd. Den inre lagringsordningen i simulatorns tabeller behöver inte vara identisk.

**Varför är det andra bytet inte redan säkert?** I mellanläget $1,2,1,2$ kan den första korta grenen läsa den långa bredvid sig och gå utåt enligt den gamla rörelseregeln. Den långa grenen har däremot två korta grannar. Med ömsesidig entydighet måste även den långa ha en enda kort granne för att paret ska kunna gå. Därmed blockeras det tidiga framsteget. De inre fästena har ingen ledig plats att röra sig till. Endast det andra bytet återstår.

Efter båda bytena har varje lång gren en enda kort granne. När den första pulsen går skapas två vanliga ringnoder mellan de två grenparen på den passerade bågen. De två förgreningarna i varje avskilt grenpar har då samma täthet. Inget byte är möjligt under fri transport. Vid nästa kontakt upprepas samma resonemang. Tillsammans med [25P:s bevis](25p-math.md) ger det fortsatt rytm för varje lagligt val så länge förloppet fortsätter. Det separata kravet att båda pulserna ska förflytta sig kan fortfarande brytas med ensidig förtur.

Utan ömsesidighet finns exakt två val efter det första bytet. Vid likformiga val blir sannolikheten för fullbordad omfördelning före första framsteg $1/2$. Sju fullbordade omfördelningar ger faktorn $2^{-7}$. Kravet att båda faktiskt går under de sex mellanrummen ger dessutom faktorn $1-2^{1-63L}$ där $L$ är första mellanrummets längd. Detta gäller klassen ovan med tillräcklig stegbudget. Det förklarar varför 2 av 432 kan lyckas även utan ömsesidighet.

**Tolkning.** Den gemensamma operationen kan tas bort. Priset är ett villkor för lokal entydighet och två separata omkopplingar. Slutresultatet är fortfarande precis den tidigare vändningen. Vid varje lokalt byte kopplas två tända länkar om samtidigt.

## 2. Ett kriterium för att en bit i taget ska räcka

För Bit får en sidogren med en granne av annan täthet närma sig längden $c_i$ med en enskild ändring. En lång gren på utsidan kortas genom att dess yttersta länk släcks. En kort gren på insidan förlängs genom att en släckt länk från lövet till en mörk nod tänds. Värdet $\sum_i |l_i-c_i|$ minskar då med ett för varje sådan bitändring under kontakten. Det garanterar inte att en tillåten ändring alltid finns.

### Exakt villkor vid ett möte

Släck de två yttre spetslänkarna. Låt $D_1$ och $D_2$ vara mängderna av mörka fysiska grannar till respektive inre grenbas, alltså de två korta grenarnas löv. Då finns en lyckad följd med fyra bitändringar om och endast om

$$|D_1|\ge1,\qquad |D_2|\ge1,\qquad |D_1\cup D_2|\ge2.$$

**Nödvändighet.** Två skilda noder måste bli nya spetsar. I en följd av precis fyra bitändringar krävs en ändring per gren. De enda noder som kan bli tillgängliga under förloppet utöver dem som redan var mörka är de två frigjorda spetsarna. Båda är tillgängliga efter att de yttre länkarna släckts.

**Tillräcklighet.** Villkoret säger att vi kan välja en mörk granne per inre löv med två olika val. Om någon sida har ett enda val börjar vi där. Annars kan vi välja valfritt på första sidan och en annan nod på den andra. De båda tändningarna kan nu göras var för sig. De fyra förgreningarnas tätheter har inte ändrats. Mellan stegen kan även andra händelser vara tillåtna. Vi väljer bort dem i detta existensbevis.

### Varför möjligheten återkommer

Efter omfördelningen är de tidigare långa grenarna korta. Var och en har kvar en släckt fysisk länk till sin gamla spets. Vanliga framsteg flyttar grenarnas fästen men lämnar just dessa kontakter mellan grenbaser och gamla spetsar orörda. En gammal spets kan ha valts som ny spets på den andra sidan. I så fall frigörs den på nytt när vi vid nästa möte kortar de två nu långa grenarna. Övriga gamla spetsar är fortfarande mörka om vi bara valt framsteg däremellan.

Varje kort gren har därmed en tillgänglig gammal spets, och de två gamla spetsarna är olika. Villkoret återkommer vid varje möte. [Den riktade sökningen](../experiments/gradient/direct.cjs) behöver inte lagra gamla spetsar för att välja de nya. Den kontrollerar möjliga par direkt. Vi kan upprepa förloppet hur länge som helst genom att välja rätt följd av tillåtna händelser.

Detta visar **existens**, även om ett annat tillåtet val kan förstöra mönstret. Framstegen är fortfarande flerlänksoperationer. Under de riktade körningarna fanns det vid 8 264 av 11 214 valda framsteg också någon annan typ av händelse att välja. Resultatet visar inte att en klockfri regel för ett enda lokalt beslut kan välja den lyckade vägen utan extra samordning.

## 3. Vad som mäts som rytm

Om ringen har $M$ noder vid första kontakten är $L=M-4$. Mellan de sju kontakterna måste pulserna tillsammans göra $L,2L,4L,8L,16L,32L$ framsteg. För en lyckad serie utför Bit dessutom fyra bitändringar per möte. Spets och Byte använder två omkopplingar. Räknas alla regelsteg mellan början av två kontakter blir mellanrummen därför $2^jL+4$ respektive $2^jL+2$, med start vid $j=0$. Ingen av serierna ger exakt fördubbling i detta andra mått.
