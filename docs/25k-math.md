# 25K · När ordningen kan variera men vändningarna består

[Resultat](clock.md) · [Förhandsprotokoll](25k-protocol.md) · [Portregel](25i-math.md) · [Kod](../experiments/clock/law.cjs)

## Vad klockan mäter

En delning ersätter en nod med tre. Från den givna sexnodsgrafen kan en observatör därför läsa antalet delningar $S=(N-6)/2$ ur grafens storlek $N$. Detta är ett globalt mått på ackumulerad aktivitet. Det ingår inte i uppdateringen. Det är inte ett mått på tiden mellan anrop. En gemensam uppdatering av två skilda mottagare ökar $S$ med två.

En puls räknas vid varje lokal ankomst. Vid två ankomster till samma mottagare ökar summan av besöken med två men $S$ bara med ett. Därför registreras delade mottagare separat.

## Lokalitet

En T-nod ligger i minst en triangel. [Portregeln i 25I](25i-math.md) läser högst tre länkar från mottagaren. För att avgöra om två uppdateringar stör varandras omedelbara vägval prövar vi ena delningen på en lokal kopia och jämför den andra utgången med den ärvda versionen av den ursprungliga utgången. Testet görs i båda riktningarna. Vid ändring läses båda utgångarna före delningarna.

Om mottagarna ligger mer än tre länkar isär kan varken grannarna, trianglarna vid mottagaren eller T-statusen hos de noder som tillfrågas ändras. Den längst bort belägna tillfrågade noden ligger två länkar bort. Dess T-status kräver endast grannarna och länkarna mellan dem. I implementationen kopieras även grannlistorna kring den hypotetiska delningen. Allt detta är begränsade grannskap oavsett grafstorlek. Detta är en lokal regel på grafen. Ett protokoll för att genomföra den med enbart meddelanden mellan närmaste grannar återstår.

**Hel passage** utökar en lokal händelse med ett andra vägval när alla deltagarna kommer utifrån och fortsätter inuti var sin triangel. Andra valet görs på den nya grafen. En ensam passage avbryts före andra valet om ytterligare deltagare skulle krävas eller riktningen är blockerad.

**Lokal förtur** är efterprovet. Gör bara en deluppdatering per händelse. Vid högst fyra länkars avstånd mellan mottagarna har en mottagare utanför trianglar företräde framför en i en triangel. Vid konflikt uppdateras fortfarande båda tillsammans. Förslaget om vem som börjar har betydelse endast där ett val återstår.

## Sats för den speglade prismastarten

Med hel passage eller lokal förtur, för varje fortsatt följd av initiativ, vänder pulserna precis vid

$$S=4,8,16,32,\ldots$$

Båda vänder i samma lokala deluppdatering, vid skilda mottagare. De kan ha gjort olika många egna besök. Satsen förutsätter att händelser fortsätter att utföras och kräver ingen jämn fördelning av initiativen. Den gäller två pulser med de angivna startvillkoren.

### Första märket

Prismat har trianglar (0,1,3) och (4,5,6). Länkarna mellan dem är 0–4, 1–5 och 3–6. Börja med 0→1 och 4→5. Om endast 1 delas förlorar 0 och 3 sin triangel. Valet vid 5 ändras från fortsatt färd mot 6 till retur mot 4. Samma konflikt finns i andra riktningen. Därför läser båda först den gamla grafen. Båda fortsätter.

Vid 3 och 6 vill båda nu vända. Delas en av dem först blir den nya grannen över länken en T-nod och den andra skulle fortsätta. De vänder alltså gemensamt. Efter fyra delningar finns en ring av fyra triangelblock. De inre hörnen har grannar 0 eller 4 utanför trianglar. På ringen har de båda pulserna just lämnat två intilliggande block och går åt motsatta håll bort från den gemensamma länken.

### Ringens lokala dynamik

Ett intakt block har två hörn längs ringen och ett inre hörn vars yttre granne är utanför trianglarna. En passage kommer från en yttre länk till första ringhörnet i blocket. Om nästa block är intakt, har det andra ringhörnet en yttre T-granne. Det inre hörnets yttre granne är utanför trianglarna. Portregeln skickar alltså pulsen till andra ringhörnet. Efter första delningen ligger detta andra hörn utanför trianglarna. Vi säger att passagen är **öppen** tills även detta hörn delats.

Så länge det finns ett helt block framför den öppna passagen kommer ingången från en T-nod och vägen framåt går mot en T-nod. Det gamla inre hörnet saknar triangel. Fortsättningen är därför bestämd. Två delningar ersätter ett block med två block. Det tidigare inre hörnet blir stöd utanför trianglarna för de båda nya inre hörnen. Dess nya grannar är inte länkade till varandra eller till dess gamla stöd. Gamla stöd kan inte få en triangel av att en granne delas.

Räkna nu de ännu intakta blocken på bågen mellan de mötande fronterna. Ett öppnat men ofärdigt block räknas inte. Direkt efter en gemensam vändning är antalet $L=M-2$ för en ring med $M$ block. De två lämnade blocken ligger bakom pulserna.

- **Fler än två intakta block kvar.** Ett nytt block kan öppnas av en puls eller en öppen passage slutföras. En enskild delning ändrar inte motpartens nuvarande portval. De närmaste framåtriktade grannarna som avgör valet tillhör fortfarande intakta block. Eventuella genvägar genom stöd ändrar inte detta eftersom stöden förblir utanför trianglarna. När en passage börjar minskar antalet intakta block framför fronterna med ett.
- **Två intakta block kvar och en passage öppen.** Med hel passage slutförs den påbörjade passagen direkt. I förtursvarianten kan två passager vara öppna. Då kan endera slutföras. Med en enda öppen passage är dess mottagare utanför trianglar och den andra i en triangel. Avståndet är högst fyra länkar längs ringen, en länk fram till första intakta blocket, en genom det, en till nästa och en genom det. Förturen gör att den öppna passagen slutförs först. Därför påbörjas aldrig en tredje passage här.
- **Två intakta block kvar och båda vid första hörnet.** Om ena första hörnet delas förlorar dess andra hörn sin triangel. Därmed försvinner den T-granne som motparten behöver för att gå in i sitt eget block. Det är en konflikt. Båda går in på den gamla grafen. Vid andra hörnet saknar nu motstående hörn triangel. Bara ingången kommer från en T-nod. Båda vill därför vända, och skulle ändra varandras val om de delades efter varandra. Även detta är en konflikt. Den gemensamma vändningen lämnar två nya intilliggande block bakom pulserna.

I dessa fall behövs ingen blockering av en upptagen riktning. En ännu öppen passage kan inte förbli öppen i oändlighet. Varje annan full passage förbrukar ett av de ändligt många kvarvarande intakta blocken på bågen. När två återstår gäller fallen ovan.

### Fördubbling

Mellan två gemensamma vändningar bearbetas vart och ett av de $L$ blocken en gång. Varje block ger två delningar och ökar ringens storlek med ett. Därför gäller

$$M'=M+L,\qquad L'=M'-2=2L,\qquad S'=S+2L.$$

Vid första märket är $M=4$, $L=2$ och $S=4$. Sambandet $S=2L$ gäller där och bevaras. Alltså är $S'=2S$. Inga andra vändningar inträffar under passagen. Vid varje märke deltar båda. Ingen del av den lokala regeln läser $L$, $M$ eller $S$.

## Ett märke som kan läsas utan räknare

På dessa banor kan en observatör i närheten känna igen ögonblicksbilden precis efter en gemensam vändning. De båda tända riktningarna utgår från två skilda, direkt förbundna trianglar. Båda pekar ut ur dessa trianglar mot andra T-noder.

I ursprungsprismat pekar riktningarna inuti trianglar. Under en öppen passage är minst en mottagare utanför trianglar. Efter en vanlig fullbordad passage har källtrianglarna separerats på den redan passerade bågen och det finns minst två intakta block på den återstående bågen. Deras direktförbindelse återkommer först vid den gemensamma vändningen. Det räcker att inspektera källtrianglarna, deras närliggande länkar och målnodernas grannar. **Detta känner igen ett märke, men anger inte vilket nummer märket har.** Testet gäller inte godtyckliga tillstånd.

## Vilken ordning går att avgöra?

I den fria modellen ger den första delningen enligt basfallet olika fortsättning beroende på initiativet. I förtursvarianten kan däremot första öppningen på A:s respektive B:s sida efter $S=8$ göras i endera ordningen. Uppdateringarna väljer samma respektive port och delar skilda block. Resultaten blir identiska efter byte av de två tripplarna av nya nodnamn. [Kontrollkoden](../experiments/clock/audit.cjs) jämför alla länkar och båda riktningarna.

Det finns därmed beroenden som kräver en viss ordning och andra händelser vars inbördes ordning inte kan avläsas ur slutgrafen. Här har vi inte bevisat att alla körningar ger samma graf eller en unik fullständig orsaksordning. Den gemensamma följden av märken är en svagare egenskap.
