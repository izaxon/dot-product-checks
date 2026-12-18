# 25N · Två fördubblingslagar och ett hinder för självstart

[Försöket](edge.md) · [Lokal regel](../experiments/edge/law.cjs) · [Huvudprotokoll](25n-protocol.md) · [Efterprov](25n-followup.md)

## 1. Tillstånd och exakt omskrivning

Tillståndet är en ändlig enkel sammanhängande graf där varje nod har tre grannar. Varje odirigerad länk bär en bit. Kalla ettor tända, nollor släckta och antalet tända länkar vid en nod dess aktiva grad. Ett löv har aktiv grad ett, fast det fortfarande har tre fysiska grannar.

På en tänd väg ligger noderna $r,t,h,f$ i denna ordning. Noderna $t$ och $h$ har aktiv grad tre. Från $t$ går en tänd gren via $p$ till lövet $q$, från $h$ en tänd gren direkt till lövet $b$. Noden $p$ har aktiv grad två. Den korta grenen visar riktningen från $t$ genom $h$ mot $f$. Bokstäverna är tillfälliga namn vid avläsningen.

Exakt en granne till $h$ ska vara ett löv. Av de två andra ska precis en kunna tolkas som $t$. Av grannarna till $t$ utöver $h$ får ingen vara löv, och precis en ska ha aktiv grad två och sedan leda till ett löv. Alla sju noder är olika. Koden avvisar tvetydiga träffar. Längsta testet vid ett ensamt mönster följer ett begränsat antal länkar oavsett grafstorlek.

**Framsteg.** Om $f$ har aktiv grad två och nästa nod har aktiv grad minst två, flyttas grenarna till $h$ och $f$. Nästa nod får inte höra till grenarna eller vara $t$ eller $h$. Skapa två nya noder $z,c$. Följande länkar byts i ett enda lokalt steg.

| Del | Före | Efter |
|---|---|---|
| Tänd väg | $r$ till $t$ | $r$ via $z$ till $t$ |
| Tänd lång gren | $t$ till $p$ | $h$ till $p$ |
| Tänd kort gren | $h$ till $b$ | $f$ till $b$ |
| Släckt länk vid $p$ | $p$ till $s$ | $p$ via $c$ till $s$, samt $c$ till $z$ |
| Släckt länk vid $f$ efter föregående rad | $f$ till $y$ | $t$ till $y$ |

Definiera $y$ efter att länken vid $p$ har delats. Om den släckta länken ursprungligen förenade $p$ med $f$ blir $y=c$. Varken $y=t$ eller $y=h$ är möjligt eftersom de båda gamla noderna hade tre tända länkar. Efter bytet är de enda andra grannarna till $t$ noderna $z,h$. Den nya släckta länken vid $t$ är därför enkel. Noderna $h$ och $f$ hade inte redan sina nya grenar. Alla ändrade noder har åter tre grannar. Båda gamla ändarna av varje omdragen länk är fortfarande förbundna via den lokala vägen. Sammanhanget bevaras.

**Möte.** Om $f$ i stället är den andra pulsens korta grenfäste och den pekar mot $h$, växlar de båda mönstren plats på sina långa och korta grenars fästen. De två grenparen måste vara åtskilda med de lokala villkoren i funktionen match. Inga noder tillkommer. Detta är en föreskriven gemensam lokal omskrivning. Både rörelse och möte är grenar i samma regel. Det finns ingen inbyggd instruktion om när ett möte ska ske eller om vilket tal som ska fördubblas.

## 2. Vad som bevaras

Skriv $N$ för antalet fysiska noder, $E_1$ för antalet tända länkar och $n_i$ för antal noder av aktiv grad $i$. Vid ett framsteg får gamla $t$ grad två och gamla $f$ grad tre. $z$ får grad två och $c$ grad noll. Övriga aktiva grader ändras inte. Vid möte bevaras samtliga grader. Efter $S$ framsteg gäller

$$N=N_0+2S,\qquad E_1=E_{1,0}+S.$$

Därmed bevaras $n_1$, $n_3$, $n_2-n_0$ och $2E_1-N$. Dessa storheter är inte oberoende. Inget av detta ger automatiskt en fysisk energilag. Antalet ettor växer.

**Ett starkare hinder.** Betrakta bara tända länkar, bortse från isolerade noder och ersätt kedjor av grad två med en enda förbindelse. Behåll rena ringar som ringar och tillåt parallella förbindelser i denna beskrivning. En omskrivning lämnar denna förenklade struktur oförändrad upp till omnumrering. Vid ett framsteg flyttas de två förgreningspunkterna från $t,h$ till $h,f$ längs samma väg. Deras löv följer med. Ett möte byter bara lövens placering. Därför kan en ring utan förgreningar aldrig bilda det prövade pulsparet av sig själv. I själva verket har den inte ens ett tillåtet första steg.

Släckta länkar behövs för att behålla trevalensen. Deras placering påverkar inte vilken tänd delgraf som erhålls vid ett givet lagligt val. En fysisk triangel kan skapas tillfälligt av omkopplingen. Ingen triangel behöver kännas igen av regeln.

## 3. Två pulser

Anta att en aktiv komponent består av en ring med $m$ ringnoder, två motriktade mönster på ringen och deras sex grennoder. Det finns $k$ vanliga ringnoder framför de två mönstren och $m-4-k$ bakom. Båda talen är minst ett från start i försöket. Vid varje framsteg blir en tidigare vanlig nod ny framände. Ett steg förbrukar en ledig plats på bågen framför pulserna och ökar ringlängden med ett. Det spelar ingen roll vilken av de båda som går.

När det finns vanliga noder kvar framför mönstren är de båda framstegen giltiga. Den långa grenens riktning kan inte förväxlas med den vanliga bakre vägen, som saknar ett direkt löv efter en enda vanlig nod. När de korta grenarna står bredvid varandra återstår bara mötesregeln. Den byter bådas riktningar. Två angränsande långa grenfästen bakom pulserna efter en vändning hindrar inte nästa framsteg.

Första mötet sker efter $k$ framsteg. Ringen har då $m+k$ noder. Efter vändningen ligger samtliga $L=m+k-4$ vanliga noder framför pulserna. När de har passerats har det tillkommit $L$ nya vanliga noder. Nästa hela mellanrum har alltså längden $2L$. Induktion ger mötena

$$\boxed{S_j=k+(m+k-4)(2^j-1),\qquad j=0,1,2,\ldots}$$

För $m=8$ och $k=3$ blir följden 3, 10, 24, 52, 108, 220, 444. Mellanrummen är 7, 14, 28, 56, 112, 224. Om också själva mötesoperationen räknas är numret på regelsteget $S_j+j+1$. Då blir mellanrummen 8, 15, 29, 57, 113, 225. **Exakt fördubbling gäller antalet framsteg inom komponenten.** Den behöver inte gälla alla händelser i hela nätet.

## 4. En ensam puls

Detta resultat tillkom efter huvudserien. Anta en tänd ring med $m\geq4$ ringnoder och bara ett mönster. Övriga tända komponenter saknar betydelse om vi räknar denna komponents egna framsteg. Den vanliga noden framför mönstret har alltid en fortsättning på ringen. Varje steg lämnar därför en längre ring av samma slag.

Följ en bestämd nod som är framände vid starten. För att komma tillbaka till den ska pulsen passera de ursprungliga $m$ länkarna runt ringen. De första två framstegen lägger dessutom in var sin ny nod på den ännu opasserade sträckan, först precis före stjärten och sedan precis före den ursprungliga framänden. Från tredje steget läggs nya noder bakom den redan passerade startpunkten. Rundturen tar därför $m+2$ framsteg. Vid återkomsten har ringen längd $2m+2$. Nästa varv tar $2m+4$ framsteg, exakt dubbelt så många. Återkomsttalen är

$$\boxed{R_j=(m+2)(2^j-1),\qquad j=1,2,\ldots}$$

För en ring med fyra noder blir det 6, 18, 42, 90, 186, 378, … . Den ensamma pulsen vänder aldrig. En återkomst till samma nod och ett gemensamt möte är två olika mätningar. Startnoden är ett val av observatören. Den har ingen extra bit i simuleringen.

## 5. Kostnad och räckvidd

Nodnamn, pulsnamn, val av förtur och räkneverk hör till mätningen. Den aktiva grafen har likväl ett eget minne. Två sidogrenar med olika längd lagrar riktningen och en växande väg lagrar den hittillsvarande aktiviteten. Mönstret är programmerat i vad regeln känner igen. Nya noder och kablar får skapas. Regeln är därför inte en ensam boolesk uppdatering på ett fast nät och inte ett bevis på minimal informationskostnad. Jämfört med 25L har vi tagit bort nodtillstånd och meddelanden men tillåtit en odelbar ändring av flera länkar vid ett möte.
