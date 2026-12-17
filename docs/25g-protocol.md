# 25G · Förhandsprotokoll för en enda puls i ett växande nät

17 december 2026 · [H1](foundation.md) · [25F](growth.md)

## Frågor

Kan en enda tänd riktning fortsätta genom ett växande nät utan kopiering, sparad historik, koordinater eller ordnade portar? Vilken startasymmetri behövs? Kan samma delningsoperation ge olika avståndsskalor? Försöket är en riktad konstruktion. Regeln har valts för att den ska kunna följa en kedja av trianglar. Ett fungerande exempel visar möjlighet, inte typisk uppkomst från oordning.

## En lokal regel med en puls

Enkel sammanhängande trevalent graf. Tillståndet är grafen och exakt en riktad etta u→v. Mät före delningen. T betecknar en nod som ingår i minst en triangel.

1. Om v ligger i exakt en triangel har den en yttre granne och två inre grannar. För varje inre granne, undersök om dess egen granne utanför just denna triangel är T. Om precis en av de två klarar det, byt den porten med v:s yttre port. Om båda klarar det, byt de två inre portarna. Om ingen klarar det, behåll alla portar.
2. I övriga fall, om precis två av v:s grannar är T, byt dessa två portar. Annars behåll alla. Detta är en permutation P av tre portar som enbart beror på grafen.
3. Dela v till en triangel med ett hörn per gammal granne som i 25F. Låt utgången bli P av ingången från u. Den enda ettan sänds från utgångens hörn över dess ärvda förbindelse. Alla andra riktningar är noll. Vid oförändrad port vänder pulsen tillbaka.

Ingen portordning, fas, tidigare nod, märkt väg eller medförd styrbit får användas. Pröva om inversen kan lokalisera den sista triangeln med hjälp av ettan, dra ihop den och räkna ut ingången. Skilj invers på bildmängden från en bijektion på alla tillstånd. Bokför tända riktningar och nya bitplatser.

## Fall och jämförelser

- Börja med K₄ på A, B, C, D och puls A→B. Pröva symmetriargumentet även för andra deterministiska, namnoberoende vägval som sänder över en ärvd kant och bara delar mottagaren till en triangel.
- Dela i stället C en gång före start utan att röra A→B. Det ger ett triangulärt prisma med sex noder. Pröva även delning av D. Räkna vad som lagts in i fröet. Jämför prismats samtliga 18 riktade starter.
- Kontroll på samma prisma med P alltid identitet. Kontroll med samma P men utan tillväxt, mät om samma riktade kant återkommer.
- Prova dessutom alla riktade starter på samtliga enkla sammanhängande trevalenta grafer med 4, 6 och 8 noder upp till omnumrering. Väg varje omärkt graf lika inom sin storlek. Följ 128 steg. Rapportera antal starter med noll vändningar och om alla ursprungsområden nås. Separera detta ändliga test från eventuella bevis.

## Kriterier

För att visa fortsatt transport krävs en bana utan en enda omedelbar vändning, med obegränsat många olika passerade förbindelser och obegränsat växande grafavstånd till någon orörd startnod. Kräv både ett induktionsargument och ett långt körprov. Följ fyrnodsfallet, båda fördelningarna C och D samt prismat med P alltid identitet till 16 380 steg. Pröva förutsägelsen att prismats bana från A→B går varv om 4, 8, 16, … steg och därmed når en ny varvgräns vid 4(2^r−1) steg. Mät även vid start.

Vid varje sådan gräns registreras antal noder, aktiva riktningar, vändningar, olika passerade ärvda kanter, vilka gamla nodområden som mottagit pulsen, avstånd från A till pulsens nästa mottagare om A är kvar och medelavstånd över kortaste vägar från 64 slumpvalda noder utan återläggning (alla om färre). Använd samma frö 250800+r för mätning vid samma varvgräns. Skilj färdad sträcka från kortaste väg. Härled om möjligt gränser för avståndens tillväxt i båda fallen.

Kör de långa banorna bakåt från sluttillståndet med endast graf och puls som indata. Kontrollera återställning upp till omnumrering, även när portordning och nodnamn ändras, jämför med en separat enkel implementation i små fall och kontrollera enkelhet, trevalens, sammanhang och exakt en etta. Rapportera extraprov separat. Ingen tolkning som fysisk energi, partikel, interferens eller en härledd rumsdimension förutsätts.
