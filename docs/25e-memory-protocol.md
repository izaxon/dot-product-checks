# 25E · Separat efterprov av minne för enskilda ingångar

[Huvudprotokoll](25e-protocol.md) · 17 december 2026

Efter huvudförsöket med frön 250500–250523 prövade vi en annan fråga. Vi känner till startgrafen och mittkanterna, men ser inga pulser vid avläsningen. För varje mittkantsände i B återstår två möjliga ursprungliga ingångar. Finns exakt en av de två kanterna kvar, gissa den. Ge +1 för rätt, −1 för fel och 0 för avstående. Det är också förväntad träffandel med en rättvis slantsingling vid avstående, omräknad som (1 + medelpoäng)/2. Vid steg 1 är svaret exakt enligt bytesregeln. På de ursprungliga 24 näten vid N = 1024 gav steg 2048 oväntat fler rätt än fel, 852 mot 646 med 1 574 avståenden. Den observationen är utforskande.

## Kontroll på nya nät, bestämd innan de körs

Behåll startgenerator och regel. Använd enbart B, N = 512 och 1024, 48 nya frön 250600–250647 per storlek. Beräkna varje näts medelpoäng över alla ingångar och alla 16 sista steg fram till och med 2N. Rapportera också per fas modulo 8, poäng vid sista steget samt andelar rätt, fel och avståenden.

Kräv positiv medelpoäng och strikt positiv poäng i minst 34 av 48 nät vid **båda** storlekarna för att kalla enskilda ingångar avläsbara i detta tidsfönster. Om ingångsbitarna i B är oberoende rättvisa bitar även givet startgraf, valda mittkanter och hela det synliga fönstret av grafer är tecknet symmetriskt eller noll per nät. Antal strikt positiva nät begränsas då uppåt i fördelning av Bin(48, 1/2) vid oberoende nät. Använd varje nät som en enhet. Rapportera övre svanssannolikhet för observerat antal under denna idealiserade nollmodell. Detta efterprov kan inte ändra utfall eller kriterier för huvudprotokollet. Inget krav på permanent minne eller läsbarhet utan startkarta.
