# 25F · Förhandsprotokoll för växande nät

17 december 2026 · [H1](foundation.md) · [Gränsen i 25E](25e-bound.md)

Vi ändrar tillståndsrummet. Ett frö är en enkel sammanhängande trevalent graf med en bit i varje riktning per kant. Varken noder eller portar har en ordning i lagen. Noder får ersättas med fler noder. Detta är en ny modell. Varken bevarat pulsantal, oförändrad energitolkning eller att den uppfyller hela H1 förutsätts.

## Lokal regel

Läs samtidigt de tre inkommande bitarna x vid varje nod. En nod med tre nollor står kvar och sänder ingenting. Övriga noder delas i tre hörn, ett för varje gammal granne. Hörnen binds ihop i en triangel. Varje gammal kant kopplas mellan motsvarande ändar även om båda ändarna delas.

- Från hörn i till båda de andra hörnen sätts biten till xᵢ.
- Från hörn i ut längs den gamla förbindelsen sätts biten till xⱼ XOR xₖ för de två övriga ingångarna. Två samtidiga bidrag till samma utgång släcker varandra där.

Undersök en lokal invers genom att hitta trianglar med aktiva interna bitar, rekonstruera ingångarna och dra ihop dem. Testa invers på bildmängden, omnumrering och omvänd grannordning. Skilj entydig föregångare från bijektion på hela tillståndsrummet. Bokför antal noder, kanter, ettor, lediga bitplatser och ny oberoende information.

## Starter och mätningar

1. Börja med K₄, minsta enkla trevalenta nät. Täck samtliga 4 096 startmönster genom att gruppera dem under alla 24 namnbyten och köra varje representant sex steg. Redovisa klassernas vikter, antalet ursprungliga nodområden som nås, tillväxt, obrutet kvarstående ursprungsnoder och kontroller av inversen. Avläsning av ursprung används enbart för mätning. Jämför tomt och fullt frö.
2. Följ sex namngivna starter till steg 9. På K₄ används en puls 0→1, ett möte 0→1 och 2→1, en riktad trekant 0→1→2→0 och alla tolv bitar tända. På K₃,₃ och kubgrafen används en puls över en kant. Mät när det första gången kommer en puls till varje ursprunglig nods område, vad som släcks ut vid mötet och om någon nod från steg 4 finns kvar odelad vid steg 9. Följ även trianglar som föddes i steg 4 och är helt kvar vid steg 9. Detta är ett ändligt test av lokal varaktighet.
3. För varje namngiven körning bygg åtta kontroller med identisk följd av antal delningar, men välj noderna likformigt utan återläggning vid varje steg, med frön 250700–250707. De får inga signaler. Jämför också med delning av alla noder från K₄. Dessa referenser kontrollerar hur mycket skala som följer av själva delningsoperationen. Slumpen och delningsschemat i kontrollerna är externa.
4. Vid steg 5–9 mät D, medelvärde av kortaste avstånd till alla andra noder från 64 jämnt slumpade olika startnoder eller alla om färre. Mät bollstorlek med radier 2, 4, 8, 16, 32, inklusive centrum. Spara även andelen noder som tillhör trianglar. Rapportera logaritmisk lutning av D mot N för steg 5–9 och separat 5–7 samt 7–9, med linjär minsta kvadrat i logaritmer. Inversen av lutningen är ett mått på effektiv dimension under potenslagsantagande. Beräkna samma mått för varje kontroll. Kontrollera känsligheten med en andra oberoende uppsättning startnoder för de sex styrda körningarna.
5. För ett tecken på en gemensam, pulsberoende avståndsskala krävs för de fem delvis tända starterna att lutningarna 5–9 skiljer högst 0,05 sinsemellan, att de två delintervallen skiljer högst 0,05 inom varje start och att minst fyra av fem lutningar avviker åt samma håll med minst 0,05 från respektive kontrollmedian. Rapportera även om den andra avläsningen ändrar slutsatsen. Gränserna är praktiska val. Ingen siffra från dessa fem storlekar utgör ett dimensionsbevis.
6. Skilj en växande signalfront från transport längs gamla förbindelser. Mät vid varje steg hur många ursprungliga kanter som bär någon puls. Jämför enpulsstarten på K₄ med samma regel utan yttre utsändning för att skilja inre kopiering från spridning. Undersök analytiskt hur avstånd ändras under full delning och om en störning från ett ändligt frö kan fortsätta växa.

Övriga undersökningar och eventuella ändringar redovisas separat. Att trianglar finns eller att nätet växer är i sig inga belägg för spontan rumslig ordning.
