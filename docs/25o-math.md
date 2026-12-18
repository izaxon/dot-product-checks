# 25O · När fortsätter rytmen för alltid?

[Resultat](sprout.md) · [25N:s härledning](25n-math.md) · [Regel](../experiments/sprout/rule.cjs) · [Test av villkoret](../experiments/sprout/audit.cjs)

Vi antar en enkel, sammanhängande graf med tre grannar per nod. Aktiv grad räknar tända länkar. En positiv nod har aktiv grad minst ett och en mörk nod har aktiv grad noll. En rörelse följer 25N:s lokala omskrivning. En tändning och en släckning följer [protokollet](25o-protocol.md). Räknarna nedan används bara i analysen.

## 1. Vad de nya bitbytena kan göra

Varje tändning kopplar en mörk nod till en positiv nod. Den kan förlänga en gren eller skapa en ny förgrening. Varje släckning tar bort ett löv från en förgrening. Varken tändning eller släckning kan sluta en ny krets. Ett framsteg flyttar två sidogrenar med fria ändar och delar en befintlig länk. En vändning byter bara plats på sidogrenar. Inget av dessa steg ändrar antalet oberoende cykler i den tända delgrafen.

Mer formellt, låt $V_+$ vara antalet positiva noder, $E_1$ antalet tända länkar och $C_+$ antalet sammanhängande komponenter bland positiva noder. Storheten

$$\beta=E_1-V_++C_+$$

är invariant. Vid en tändning eller ett framsteg ökar både $E_1$ och $V_+$ med ett. Vid en släckning minskar båda med ett. Vid en vändning ändras inget av talen. $C_+$ är konstant eftersom ingen operation slår ihop eller delar positiva komponenter.

**Konsekvens.** Den som börjar på en ring med mörka noder utanför kan skapa förgreningar. Den som börjar med en skog av tända vägar kan aldrig skapa en tänd ring med just dessa regler. I ett helt släckt nät finns inte heller ett tillåtet första steg.

För ringstarten, med $m$ ringnoder, $r$ övriga noder, $A$ tändningar, $D$ släckningar och $S$ framsteg, gäller

$$N=m+r+2S,\qquad E_1=V_+=m+A-D+S.$$

Om alla framsteg skett på ringen är ringens längd $m+S$. Då är $A-D$ precis antalet positiva noder utanför ringen. Ett rent pulspar har två korta grenar med en nod vardera och två långa med två vardera. Det kräver i detta fall $A-D=6$. Det antalet säger inget om grenarnas placering eller riktning.

## 2. Ett tillräckligt villkor för fortsatt rörelse

Anta att samtliga positiva noder bildar en enkel ring med minst sex ringnoder och exakt två motriktade 25N-pulser. De sitter på fyra skilda ringnoder. Deras sex grennoder är olika och ligger utanför ringen. Två korta eller två långa grenfästen får stå intill varandra. Kalla de båda mellannoderna på de långa grenarna för $p_1$ och $p_2$.

Kräv dessutom följande villkor på alla fysiska länkar, även släckta.

> Varje mörk nod har minst en positiv granne som varken är $p_1$ eller $p_2$.

**Sats.** Från ett sådant tillstånd kan inga fler tändningar eller släckningar ske. Om förloppet fortsätter har det oändligt många möten, med fördubblade intervall i antalet framsteg. Detta gäller varje val bland lagliga händelser.

**Bevis.** Tändning kräver en mörk nod med tre mörka grannar. Villkoret utesluter den. Släckning kräver en förgrening utan angränsande förgrening. Varje puls har två intilliggande förgreningar.

Vid en vändning ändras inga mörka noders grannar. Samma två mellannoder hör till de långa grenarna efter vändningen. Vid ett framsteg behåller alla gamla positiva noder positiv grad. Låt $p$ vara mellannoden på den framflyttade långa grenen. Granska de två ändringar som kan påverka en mörk nod.

1. Den släckta länken från $p$ till $s$ delas av den nya mörka noden $c$. Om $s$ är mörk behöver den en positiv granne skild från de båda mellannoderna. Den gamla kontakten med $p$ räknades redan bort. Den nya noden $c$ är själv granne med den nytillkomna positiva ringnoden $z$.
2. En släckt länk vid den vanliga ringnoden framför pulsen flyttas till det tidigare bakre grenfästet. Båda är positiva ringnoder och ingen av dem är en mellannod. Därmed ersätts en eventuell räknad kontakt av en annan. Om den släckta länken från $p$ gick direkt till noden framför pulsen berör flytten den nybildade noden $c$, som fortfarande har $z$.

Villkoret gäller alltså efter varje möjlig omskrivning. Pulserna behåller sin form enligt 25N. Så länge det finns en ledig ringnod framför dem kan endera gå framåt. Varje framsteg minskar antalet lediga platser framför dem med ett. När dessa är slut är vändningen det enda valet. Efter vändningen ligger alla lediga platser framför pulserna. Har ringen då längd $M$ finns $L=M-4$ sådana platser. Under nästa intervall tillkommer $L$ nya platser på den passerade sträckan. Därmed följer mellanrummen $L,2L,4L,\ldots$. Detta sluter induktionen.

Villkoret är tillräckligt. Vi har inte visat att det är nödvändigt. Satsen garanterar parets möten även om samma puls väljs vid varje framsteg. Att båda faktiskt gick framåt i de uppmätta serierna kontrolleras separat. Räknas även vändningsoperationerna blir mellanrummen $L+1,2L+1,4L+1,\ldots$.

## 3. En annan rytm utan tillväxt

I huvudseriens graf 7618264 har alla sex ringnoder fått en sidogren efter nio tändningar. Från det läget finns precis ett val i varje steg. [Kontrollen](../experiments/sprout/trace.cjs) jämför alla noder, länkar och bitar med nodnamnen kvar. Tillstånden efter steg 9, 10 och 11 är olika. Steg 12 återger tillståndet efter steg 9 exakt. Det innebär en cykel med period tre för obegränsat fortsatt körning. De korta och långa grenarna byter plats men vägen växer aldrig. Därför räcker det inte att räkna återkommande vändningar som bevis för transport.
