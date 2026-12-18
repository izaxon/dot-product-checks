# 25L · Hur en lokal kvittens skyddar vändparet

[Försöket](mail.md) · [Förhandsprotokoll](25l-protocol.md) · [Meddelanderegel](../experiments/mail/law.cjs) · [Enbitsversion](../experiments/mail/bit.cjs)

## Vad en nod får göra

Alla noder har tre portar. Mottagaren får en leverans i taget. Den läser sin egen port, sitt eget tillstånd och meddelandet. Den kan ändra sitt minne, skicka meddelanden längs egna länkar eller dela sig till tre sammanbundna hörn. Varje gammal port behåller sin länk och inkorg på motsvarande barn. Att dela **en** nod och ansluta dess tre barn är en odelbar lokal operation. Inga två gamla noder skriver eller delar sig samtidigt.

Vi använder [prismat i 25K](25k-math.md). Trianglarna (0,1,3) och (4,5,6) har vid start inre hörn 0 och 4. Pulserna går på 0→1 och 4→5. Kanthörnen i respektive triangel är förbundna med varandra, med det inre hörnet och med nästa triangel. Portrollerna finns i starttillståndet. Vid delning blir barnet mot det gamla inre hörnet nytt inre hörn, de båda andra blir kanthörn. Den gamla inre noden finns kvar som stöd. Styrenheten läser aldrig av hela ringen.

## Hur meddelandena ersätter den gemensamma läsningen

En obruten triangel kan upplåtas till högst en puls. Det inre hörnet svarar på den första ansökan och ignorerar alla senare. De två starttrianglarna är redan upplåtna.

1. Vid **GO** delar sig ingångshörnet. **RUN** går till triangelns andra kanthörn, utgången. När det tar emot RUN skickar det **OPEN** framåt. Det betyder att den egna triangeln är uppbruten.
2. En ledig granne som får OPEN skickar en **ASK** till sitt inre hörn. Efter **YES** går **CLEAR** tillbaka och garanterar en reserverad nästa triangel. Utgången som får CLEAR delar sig och skickar GO framåt. Om två sidor söker samma triangel vinner första ASK hos det inre hörnet. Den andra ansökan får inget ja.
3. När samma utgång fått både RUN och ett mötande OPEN vänder pulsen genom en egen delning. OPEN kan komma först. I så fall minns utgången det medan den väntar på RUN. Det egna OPEN skickas alltid före delningen. Ingen nod behöver se den andra nodens tillstånd.
4. Vid retur skapas en ny triangel. Dess hörn bakåt skickar **BACK** till den nyss skapade ingångstriangeln. Den reserveras via ASK och YES. **HOME** går tillbaka, sedan **READY** längs en inre länk till hörnet vid mötet.
5. Med kvittens skickar detta hörn **DONE** över möteslänken när READY kommit fram. Det skickar vidare **START** först när det också fått DONE från andra sidan. START går till hörnet bakåt som skickar GO till den reserverade triangeln. Utan kvittens skickas START direkt efter READY.

OPEN och ett eventuellt senare DONE går i samma riktning på samma länk. Leverans i sändordning är viktig eftersom mottagarens gamla utgångshörn måste hinna delas innan dess barn hanterar DONE. Inga svar förutsätts anlända efter en viss tid. Ett meddelande kan vänta medan andra länkar levererar.

## Argument för godtycklig leveransordning med kvittens

Anta den angivna startgrafen, två pulser, felfria lokala operationer och att varje utsänt meddelande till slut levereras exakt en gång, i ordning per riktning. Vi visar varför vändningarna kommer på delningarna $(3,4),(7,8),(15,16),\ldots$. Påståendet gäller vår specialiserade ringregel.

**Basfall.** Varje puls delar först sitt ingångshörn. För vändning krävs både eget RUN och motsatt OPEN. Därför måste båda ingångsdelningarna ha inträffat innan någon utgång kan vända. Ingen kan få CLEAR eftersom båda starttrianglarna är upptagna. De två utgångarna skickar var sitt OPEN och vänder var för sig. Första vändningen kan inte följas av ny färd före den andra vändningen, eftersom DONE bara kan skickas av en redan delad utgång efter reservation. Detta ger delning 3 och 4.

**Utgångsläge för en passage.** Omedelbart efter ett vändpar finns en ring av $M$ obrutna triangelblock. De två nyss delade utgångarna bildar två intilliggande block. Mellan dem i andra riktningen ligger $L=M-2$ block. De båda yttersta av dessa $L$ block skapades av respektive ingång och är lediga för återfärd. Båda reserveras innan någon ny delning tillåts. Kvittensen på att den andra sidan är klar kan komma olika tidigt till de två pulserna. En långsam puls har redan sin plats skyddad när den snabba får gå. Gamla ansökningar som fortfarande är på väg till redan upptagna inre hörn kan inte ge upphov till nya tillståndsändringar där.

**Ingen lucka eller dubbelbokning.** Båda fronterna går inåt på samma kvarvarande båge. Varje framflyttning kräver en reserverad efterföljare. Så länge det finns ett ledigt block mellan fronterna kan en ansökan till det första lediga blocket få ja. Vid konkurrens om det sista lediga blocket får precis en sida ja. Den andra sidans OPEN finns då kvar vid det bortre hörnet i det vunna blocket. När vinnaren når detta hörn kommer RUN och OPEN att mötas där. Samma sak sker om de två sista blocken redan tillhör var sin sida. En front kan alltså inte hoppa över ett block, komma förbi en annan front eller lämna ett obesökt block mellan två mötande utgångar.

**De sista två utgångarna.** Båda måste ha fått sina ingångar delade innan den första kan vända. Alla tidigare block som de passerat har då genomgått två delningar. Första vändningen kan följas av flera leveranser men inte av ytterligare färd förrän den andra utgången har vänt. Alla kvarvarande ansökningar har upptagna mottagare. Därför är de sista två delningarna just vändparet. Varje passerat block har lämnat två nya trianglar. De nyss bildade utgångstrianglarna är grannar, och innanför dem finns två nya lediga ingångstrianglar. Vi har åter utgångsläget.

**Räkning.** Efter första paret är $M=4$, $L=2$ och $S=4$, där $S$ är hittills utförda delningar. Varje passage ger

$$M'=M+L,\qquad L'=M'-2=2L,\qquad S'=S+2L.$$

Alltså gäller $S=2L$ vid varje avslutat par och $S'=2S$. Inget meddelande innehåller dessa tal. Att parets vändningar ligger intill varandra följer av kvittensen. Fördubblingen följer av hur många block som ersätts på vägen.

## Varför fri återfärd kan bryta rytmen

Ta alltid nyast tillgängliga kanal. Efter sex leveranser har A vänt vid tredje delningen och B väntar på OPEN. Leverera BACK, ASK, YES, HOME och READY på A:s sida. Utan kvittens kan START och GO då hinna före det väntande OPEN. A delar nästa ingång vid delning fyra. B har ännu inte vänt. Med kvittens kan A i samma läge bara skicka DONE. Det får inte passera OPEN i kön. Nästa leverans på möteslänken blir då OPEN till B och därmed dess vändning. [Spårning av båda förloppen](../experiments/mail/trace.csv).

## Efterprov med ett binärt meddelande

[Den andra implementationen](../experiments/mail/bit.cjs) har tolv tillstånd inklusive nodrollerna. Under körningen får mottagaren endast ett av dessa tillstånd, ingångsporten och en bit. De interna sändnamnen BACK och CLEAR kodas som 1, övriga som 0. En nod i vila behöver skilja en begäran om returplats från en mötande öppning. En nod med väntande puls behöver skilja fritt fram från mötande öppning. I båda fallen kommer alternativen på samma yttre port. I andra lägen räcker tillstånd och port för de observerade meddelandena.

Fyra bitar räcker för att koda tolv lokala tillstånd. Därutöver behövs grafens kopplingar, portroller, leveransmekanism och plats för väntande meddelanden. Meddelandets ankomst och dess port förmedlar också information. Vi har inte visat minimalitet, och en bit i nyttolast är inte ett mått på modellens totala informationskostnad.

I [simulatorn](../experiments/mail/model.cjs) följer testetiketter med för att kontrollera pulsantal, jämföra vägval och lägga trafik i viss ordning. Styrenheten ser inga av dessa etiketter. Ett jämförelseanrop till 25G:s portregel och en avläsare från 25K används bara av observatören. Vid mätning av motivet används pulsernas valda utgående riktningar, även när de väntar på frigivning. Inget antagande görs om att en omedelbar läsning av den ändrade grafen skulle ge samma svar.
