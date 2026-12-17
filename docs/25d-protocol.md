# 25D · Förhandsprotokoll för pulser som ändrar sitt eget nät

17 december 2026 · [H1](foundation.md) · [25C](branches.md)

Frågan har tre nivåer. Kan signaler ändra mätbara avstånd, kan andra signaler sedan använda ändringen och uppstår samma storskaliga geometri ur olika utgångsnät? Vi ger modellen ett nät från början. En ändrad väg visar inte ensam att ett rum har uppstått.

## Ett steg

1. Transportera alla riktade bitar en kant. En nod med minst en ankomst är aktiv.
2. Betrakta varje par u,v av intilliggande aktiva noder som bara har varandra som aktiva grannar. Båda ska ha grad tre och exakt en ankomst var, från andra grannar än varandra. Vardera har då en återstående granne, x respektive y. Kräv fyra olika noder u,v,x,y och att uy och vx saknas. Ersätt ux och vy med uy och vx. Alla val görs samtidigt. Inga ankomstkanter får tas bort.
3. Använd 25C:s oförändrade omflyttning på det nya nätet. Ingen historik, namnordning eller koordinat används av lagen. Kontroll med låst graf hoppar över punkt 2. Ingen efterhandsjustering av regeln ingår i denna serie.

Pröva bevis för bevarad grad, enkel graf, sammanhang, omnumreringssymmetri och exakt invers för hela tillståndet. Redovisa också vad ett ändligt antal steg kan göra med volymtillväxt i ett oändligt nät.

## A · Bestående lokalt spår

Två trevägsnoder sammanbinds av en kant. Armarna A och B på första sidan och C och D på andra sidan har längder 96, 112, 128 och 152. Sänd två pulser från olika sidor mot mitten från avstånd 12 och 12 + δ för heltal δ från −4 till 4. Pröva alla fyra armpar, även utan byten. Följ 72 steg. Mät byten, utgångar, avstånd mellan armarnas ändpunkter och om den omärkta trädformen ändrats efter att pulserna lämnat mitten. En träff vid samtidig ankomst förutses av konstruktionen. Jämför med lika långa armar, där ändrade etiketter kan vara vilseledande.

## B · Kan en senare puls använda spåret?

Periodisk stege med L = 15, 16, 31, 32, 63, 64 tvärpar. Två skrivpulser startar vid samma tvärpar, en på vardera sidan, på väg framåt. En sond startar sex tvärpar bakom på första sidan i samma riktning. Alla finns med från början. Jämför med (i) bara skrivpulser, (ii) bara sond och (iii) alla tre på oföränderlig graf. Följ 2L steg. Avläs sondens sidoval vid första passage över den första ändrade förbindelsen. Kontrollera om sonden själv ändrar grafhistorien. Använd ingen identitetsmärkning i dynamiken. Kontrollera även kortaste avstånd mellan alla noder, bipartithet, diameter och grafens återkomst efter ett och två varv. Skilj riktade transportbanor från kortaste vägar. En växling mellan två globala kopplingar är en arbetshypotes.

## C · Skaltest utan riktade skrivpulser

Tre startfamiljer av sammanhängande trevalenta nät med N = 64, 128, 256 och 512 noder. Periodisk stege, periodiskt sexkantsnät i tegelförband med 8×8, 16×8, 16×16, 32×16 platser samt en ring med slumpmässig perfekt extra parning utan dubbelkanter. För varje storlek och familj används 16 frön 250400–250415. Tänd varje riktad bit med sannolikhet 1/4 oberoende med reproducerbar pseudo-slump. Kopiera starttillståndet till en kontroll med låst nät. Mät vid 0, N/2, N och 2N. Fröna är upprepningar inom respektive familj. Nätet med extra parning är ingen likformig dragning bland alla trevalenta grafer.

- Primärt mått är medelavståndet över alla olika nodpar. Jämför vid 2N mot samma start. Räkna även andel ursprungliga kanter kvar, antal byten, diameter, medelstorlek på bollar med radie 4 och 8, antal fyrkanter och andel riktade startkanter där en ensam sond på den aktuella grafen går 16 steg utan direkt återgång.
- Som begränsat test av gemensam skala kräver vi vid 2N att de tre familjernas medianavstånd vid både 256 och 512 noder ligger inom en faktor 1,10 från varandra och att deras lutningar log₂(D₅₁₂/D₂₅₆) skiljer högst 0,10. Rapportera också de andra storlekarna. Lutningen är beräknad från medianerna. Bara vid antagen potenslag D ∝ N^(1/d) är lutningen 1/d. Testet kan inte fastställa någon asymptotisk dimension.
- Kontrollera att separata körningar bakåt återger både graf och pulser exakt, att omnumrering bevarar utfallet och att flera samtidiga byten fungerar. En alternativ implementation ska jämföras på små grafer. Redovisa avvikelser och eventuella efterprov separat.

Kopplingarna blir nu en del av det dynamiska minnet. Ingen tolkning som fysisk energi, gravitation eller uppkomst ur tomma intet ingår.
