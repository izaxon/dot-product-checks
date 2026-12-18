# 25L · Förhandsprotokoll för separata beslut med grannmeddelanden

[25K](clock.md) · [H1](foundation.md)

Kan vi ersätta den gemensamma läsningen i 25K med beslut vid olika tillfällen och meddelanden längs en enda länk i taget? Vi prövar samma speglade prismastart och dess växande ring av trianglar. En händelse levererar ett meddelande till en nod. Bara mottagaren får ändra sitt tillstånd eller dela sig. En delning skapar tre lokala hörn och behåller de tre gamla kanalerna. Högst en nod delas per leverans. Kanalerna är tillförlitliga och bevarar ordningen i varje riktning. Modellen får inte läsa grafstorlek, tid, andra noders minnen, kön av leveranser, avstånd eller pulsnamn.

## Vad vi tillför

Varje triangel har två kanthörn och ett inre hörn som fördelar tillträde efter första ankomna ansökan. Portrollerna kodas vid start utifrån prismats trianglar och de två ingångarna, därefter lokalt vid en delning. En puls går från första kanthörnet mot det andra. Efter första delningen meddelar det andra hörnet framåt att det nu saknar triangel. En ledig nästa triangel kan reserveras och ge klartecken att fortsätta. Om två fronter möts läser de i stället varandras meddelanden om förlorad triangel och vänder var för sig. Vi implementerar den här ringens passager. Ingen allmän ekvivalens med portregeln på andra grafer förutsätts.

Testa två varianter. I båda reserverar den vändande pulsen först triangeln bakom sig för återfärd.

- **Utan kvittens.** Fortsätt efter egen reservation.
- **Med kvittens.** Efter egen vändning och reservation, meddela motparten. Fortsätt när även dess kvittens har kommit fram. Detta är en explicit lokal väntan. Testet avser om den räcker utan någon samtidig uppdatering.

## Förhandsmått

Använd S = (N−6)/2 enbart i mätningen. Vardera pulsens enskilda vändning ska vara ett eget beslut och en egen delning. En full träff kräver att vändningarna kommer parvis, en per puls, vid exakt S = (3,4), (7,8), (15,16), …, (2047,2048), utan någon annan delning mellan de två. Andra meddelanden får levereras mellan dem. Mät också antalet leveranser mellan vändningarna. Detta är ett nytt test av två på varandra följande delningar. 25K:s bokstavliga samtidighet är utesluten av konstruktionen.

Avsluta vid första avvikande delning, tömd kö, 200 000 leveranser eller S = 2 048. En avbruten körning räknas som miss. Kontrollera antal noder och grafens struktur. Vid varje fullbordat par jämför det utgående vägvalet med motiven från 25K. Särskilj vägval som kräver minne av tidigare meddelanden genom jämförelse med en direkt läsning av den aktuella grafen.

I varje variant används 132 leveranspolicyer. Pröva äldsta respektive nyaste tillgängliga kanal, äldsta med tillfällig förtur för trafik från A respektive B, 64 likformiga val bland tillgängliga kanaler samt 32 val vardera med 90 procent preferens för äldsta respektive nyaste kanal och i övrigt likformigt val. För de tre slumpserierna används repots generator med frön 2515001–2515064, 2516001–2516032 och 2517001–2517032. A och B används endast i testaren, meddelanden ärver för mätning av trafik sin utlösande leverans etikett. Ingen garanti om samma följd av faktiska meddelanden när varianterna skapar olika trafik.

Försök visa analytiskt varför en träff eller miss uppstår. Kontrollera att byte av nodnamn inte ändrar besluten och att det verkligen går att fördröja den ena vändningen. Redovisa vilka antaganden om lagring och leverans som kvarstår. Nya tester efter huvudkörningen märks som efterprov.
