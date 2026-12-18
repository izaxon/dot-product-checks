# 25M · Varifrån kommer ringarna och rytmen?

[Resultat](self.md) · [Förhandsprotokoll](25m-protocol.md) · [Meddelanderegel](25l-math.md)

## 1. Vad omkopplingen bevarar

Låt en enhet vara en fri nod eller en grupp av tre noder med alla tre inre länkar kvar. Alla har tre yttre portar. För fyra olika enheter längs en väg $x,u,v,y$ byter vi ut länkarna $xu,vy$ mot $xv,uy$ om de nya länkarna saknas. Varje enhet behåller sin grad. Mittlänken $uv$ finns kvar och gör att båda sidor förblir förbundna med varandra och med resten. Bytet använder inga rumsliga koordinater.

Grupperingen bevarar de fysiska noderna. När en triangel med tre olika yttre grannar låses, får den en ny representation som en enhet med en port per hörn. Villkoret om skilda grannar förhindrar parallella länkar mellan enheter. I en sådan graf kan ingen annan fysisk triangel ha en nod gemensam med den låsta triangeln. Det skulle kräva att två av dess hörn delade yttre granne. En ny fysisk triangel mellan fria noder måste innehålla en av de två nya länkarna. Dessa två länkar har skilda ändpunkter och kan därför inte ligga i samma triangel. Därför räcker det att efter varje byte kontrollera gemensamma grannar vid vardera ny länk.

Räknaren för bildade trianglar kan räkna samma tre noder på nytt om länkarna först bryts och sedan återbildas. Ingen föreslagen omkoppling belönas för ett visst utfall. **Vilka länkar som får försvinna är däremot avsiktligt ändrat i minnesvarianten.**

## 2. Ett lokalt villkor ger slutna vägar

Låt $H$ vara grafen där en nod motsvarar en låst triangel och en kant är en fysisk länk mellan två sådana trianglar. Länkar till fria noder lämnas utanför. Varje nod i $H$ har högst tre grannar. Lägg en bit $x_e$ på varje länk och låt $B$ vara grafens incidensmatris över de två värdena 0 och 1 med addition modulo två. Varje bit påverkar sina båda ändar.

En nod med udda antal tända länkar har $(Bx)_v=1$. Att vända en länk från en sådan nod gör den jämn och växlar grannens paritet. En avvikelse flyttar alltså ett steg eller försvinner tillsammans med en annan. Varje sammanhängande komponent har ett jämnt antal avvikelser eftersom varje tänd länk räknas två gånger.

Med likformigt val bland avvikelser och bland den valda nodens länkar nås jämn paritet med sannolikhet ett under idealiska slumpval och utan stegtak. Så länge det finns avvikelser kan man välja två närmaste i samma komponent och föra den ena längs en kortaste väg till den andra. Hela denna ändliga följd har positiv sannolikhet. Från varje tillstånd finns alltså en ändlig väg till noll avvikelser. Eftersom grafen är ändlig finns ett gemensamt ändligt tak på längden av dessa vägar och en strikt positiv undre gräns för sannolikheten att följa en sådan väg. Sannolikheten att undvika absorption genom hur många sådana tidsfönster som helst är noll. I experimentet kontrolleras stegtaket separat.

Vid $Bx=0$ måste varje aktiv nod ha exakt två aktiva länkar, eftersom tre är högsta möjliga grad. I en ändlig enkel graf blir varje aktiv komponent därför en sluten ring. På varje aktiv triangel får vi två kanthörn och ett återstående hörn. Det tredje blir inre hörn i [25L:s regel](../experiments/mail/bit.cjs). Ingen nod behöver känna en orientering runt hela ringen. Valet av regel för att **tolka** de tre hörnen är en del av konstruktionen.

Samma argument fungerar på den ursprungliga trevalenta grafen utan någon gruppering. Då finns det också slutna transportvägar, men inget naturligt tredje hörn i en triangel. 25L:s pulsprotokoll kan inte tillämpas direkt i det fallet.

## 3. Hur ofta slocknar allt?

Har $H$ totalt $V$ noder, $E$ länkar och $C$ sammanhängande komponenter inklusive isolerade noder, har rummet av jämna länkmönster dimension

$$r=E-V+C.$$

Välj ett träd i varje komponent. Varje länk utanför träden kan tändas eller släckas fritt. Trädets egna länkar är sedan entydigt bestämda av jämn paritet från bladen in mot roten. Rotens sista villkor följer av att antalet udda noder i komponenten är jämnt. Det finns alltså $2^r$ möjliga slutmönster.

**Den valda dynamiken gör dessa mönster likformigt fördelade** vid oberoende rättvisa startbitar och idealiska slumpval. För ett godtyckligt jämnt mönster $z$ har $x$ och $x+z$ exakt samma avvikelser. Med samma slumpval väljs samma länk vid varje ändring i de två körningarna. De stannar samtidigt och resultaten skiljer sig fortfarande med $z$. Eftersom startfördelningen är invariant under addition av $z$ är slutfördelningen också invariant. Detta ger

$$P(\text{ingen aktiv ring}\mid H)=2^{-r}.$$

För de 192 näten med minne blir summan av dessa sannolikheter 1,777 förväntade tomma nät. Vi observerade två. Alla kontroller utan minne hade $r=0$ i sin gruppgraf och måste därför bli tomma. I det ursprungliga sammanhängande trevalenta nätet är $r=N/2+1$. Redan vid $N=48$ är sannolikheten för det tomma mönstret där $2^{-25}$.

Detta är en förklaring med en uttrycklig sannolikhetsmodell. En ändlig pseudorandomserie är reproducerbar. Den utgör inget separat bevis för idealisk slump. Från en helt släckt start finns heller ingen avvikelse som sätter i gång processen.

## 4. Hur ofta uppstår två motriktade pulser?

På en ring av $m$ block startar varje block en puls med sannolikhet $p=1/8$ och väljer en av sina två riktningar likformigt. Givet två starter är sannolikheten för motriktade pulser hälften. Därmed är

$$q(m)=\frac{1}{2}\binom m2 p^2(1-p)^{m-2}.$$

För ett nät med ringlängder $m_i$ är sannolikheten för minst ett sådant par $1-\prod_i(1-q(m_i))$. Summerat över de uppmätta ringarna respektive näten blir det 29,23 ringar och 28,13 nät. Vi observerade 25 ringar och 24 nät. Det är en beräkning villkorad på de faktiskt bildade ringarna. Den ger ingen grund för att hävda att nätet aktivt söker upp tvåpulstillstånd.

## 5. Generalisering av vändtiderna

Anta en ring med $m\geq3$ block och precis två motriktade starter i olika block. Räkna $k$ block längs bågen som de rör sig mot varandra på, inklusive de båda startblocken. Då är $2\le k\le m$. Välj vilket håll som helst som positivt vid analysen. Om den positiva starten ligger vid $i$ och den negativa vid $j$ är $k=1+((j-i)\bmod m)$.

Under [villkoren i 25L](25l-math.md) är den första mötesbågen avgränsad av två redan upplåtna startblock. Ingen front kan passera den andra. Varje nytt block går till den första ansökan hos dess inre hörn. När inga lediga block återstår på bågen möts OPEN-meddelandena. De två sista delningarna blir vändningar och kvittenserna hindrar att någon påbörjar nästa delning för tidigt. Varje block på bågen har då delats vid båda kanthörnen. Första paret avslutas därför vid $S_0=2k$.

Varje passerat block ersätts av två. Ringen har nu $m+k$ block, varav de två senast delade är bakom pulserna. Nästa båge har $m+k-2$ block. Samma argument som i 25L fördubblar därefter båglängden vid varje avslutat par. Det ger

$$\boxed{S_j=2k+2(m+k-2)(2^j-1),\qquad j=0,1,2,\ldots}$$

För nät 30 med 48 noder fick vi $m=12$, $k=10$. Paret avslutades vid 20, 60, 140, 300, 620 och 1 260 delningar. **Mellanrummen** var 40, 80, 160, 320 och 640. Samma sex tal återkom för alla tre leveransordningar.

Argumentet kräver att meddelanden till slut levereras i ordning per riktning, att den lokala delningen är odelbar och att ringens inre hörn inte skickar trafik ut på sina stödlänkar. Det sista kontrolleras i koden. Ingen slutsats dras här om medriktade starter eller fler än två pulser. Gränsen på 30 000 leveranser är en mätgräns.
