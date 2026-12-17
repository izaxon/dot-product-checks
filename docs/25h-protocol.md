# 25H · Förhandsprotokoll för en andra puls

17 december 2026 · [H1](foundation.md) · [Försök 25G](single.md)

Frågan är om en ny puls lokalt kan avgöra vilken av två skrivstarter som gav nätet, och hur mycket avläsningen förbättras av att den färdas. Vi skiljer lokal form, rörelse och minne. Vi härleder inga fysikaliska krafter ur en klassificering.

## Frysta nät och blind avläsning

Använd 25G:s oförändrade prisma. Låt skrivpulsen börja längs triangelsidan A→B (S) respektive mellan trianglarna B′→B (M). Generera båda med samma regel till samma skrivsteg t. Ta bort skrivpulsen, frys alla länkar och sätt en ny puls på en likformigt vald riktad kant u→v. Använd **alla** 3N riktade starter med lika vikt. Vardera skrivklassen får sannolikhet 1/2. Varje mätning gäller en puls i ett av näten. Det är ingen styrning med facit under färden.

Förflytta läspulsen enbart med 25G:s lokala portbyte P på den frysta grafen. Ett läge är en riktad ankomst u→v. Nästa läge är v→Pᵥ(u). Inga koordinater, nodnamn, tidsstämplar från skrivningen, tidigare vägkarta eller globala antal får ingå i beslutet. Koden får använda namn som pekare. Jämför samma läsare på båda klasserna.

Huvudserien är alla tolv hela varv t = 4(2^r−1), r = 1,…,12. Kontrollera även t = 0,…,15 och mitten och grannstegen t−1, t+1, t+2^(r+1) vid varje varvgräns, för att testa känsligheten för skrivfas. Spara unika tidpunkter. Här är 0 och 1 negativa kontroller eftersom de två omärkta graferna då är lika. Skrivtiden finns bara i utvärderingen.

## Förutbestämda läsare

- **T**. Svara S om mottagaren v ingår i en triangel, annars M. Prova vid start och om minst en av 2, 4, 8, 16, 32 eller 64 ankomster ger träff.
- **F**. Svara S om den lokala utgången fortsätter till en annan granne än u, annars M. Samma antal observationer och samma regel att en enda träff räcker. Läsaren ser bara fortsättning eller vändning. P behöver sitt vanliga grannskap för att välja väg.
- **Q**. Svara M om någon enkel fyrkant finns i den inducerade bollen med radie två runt startmottagaren, annars S. Detta kräver en starkare lokal avläsning än T. Den får använda högst samma räckvidd som P som kan behöva tre steg. Undersök om Q kan bevisas exakt vid hela varv.
- Redovisa också optimalt uppnåelig träffandel vid lika priorer från hela följden av T, F eller båda, vid 1, 2 och 64 observationer. Summera maximum av de två klassernas antal för varje ord och dividera med 6N. Detta är ett tak med kända fördelningar vid respektive skrivtid. Det är ingen extra inbyggd förmåga hos pulsen.
- För T och F ska tvåobservationstestet kunna läsas som en extra minnesbit för det första svaret plus aktuell avläsning. Längre fönster kräver också en stoppregel. Prova om en enstaka avläsning som bara senareläggs kan ge någon förbättring över likformiga starter. Kontrollera om P permuterar alla riktade kanter.

## Krav och granskning

Primär jämförelse är T vid två ankomster mot T vid start. Kräv minst 85 % balanserad träffandel och minst 2 procentenheters förbättring vid vart och ett av de fyra största hela varven. Pröva separat om enbart F vid två ankomster ger minst 75 % och om Q vid start ger 100 % på samtliga tolv hela varv. Redovisa bägge klassernas träffandelar. Kraven är valda för denna modell. Inga konfidensintervall från riktade kanter som om de vore oberoende nät.

Kontrollera omnumrering, fryst graf, lika utfall för andra skrivstarter i samma symmetriklass, och jämför med en oberoende beräkning på små fall. Sök bevis eller motexempel för att fler än två observationer ger mer information. Skilj särskilt en extra observation från längre färd och från en större lokal sensor. Rapportera efterprov separat.
