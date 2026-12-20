# 25T · Ett lokalt beslut för rörelse och möten

[25S](relay.md) · [25R](priority.md)

Kan en enda spegelsymmetrisk tabell för mittplatsens två sidobitar på en fast ring klara både rörelse och upprepade möten? Samma tabell används på alla platser, utan uppgift om puls, fas, riktning, avstånd eller möte. Varje steg inverterar en enda bit. En yttre väljare tar en valfri tillåten ändring åt gången. Ringens länkar är tända hela tiden. 0, 1, 2 och X har samma betydelse som i 25S. Vi tillåter en tillfälligt lös spets X i huvudprovet.

## Sökning

Använd endast en ring med 24 platser för att bygga tabeller. Pröva de fyra olika fyrastegsföljderna från 25S, radierna 1–5 och alla inbördes avstånd. Kräv entydig förflyttning för en ensam puls och vila på tom bakgrund.

För två motriktade pulser prövas alla kombinationer av mellanlägen som har plats för en hel påbörjad förflyttning per puls. Ett påbörjat steg reserverar alltså en av de tomma platserna framför paret i modellens specifikation. När sista platsen återstår får en enda puls börja ta den. En annan puls får vänta. Vid kontakt kräver vi att 2112 ändras till 1221 med fyra enskilda bitbyten. Pröva även alla mellanlägen för dessa fyra ändringar. Vi kräver minst ett tillåtet val per läge, och att varje tillåtet val är korrekt. De här målen används vid sökning och kontroll. De får inte finnas som anrop i den körande regeln.

Samla motsägelser mellan lokala läsningar och kontrollera om det går att täcka alla lägen med säkra beslut. Om flera tabeller fungerar, prioritera kortaste radie, därefter få aktiva lokala ord efter deterministisk gallring, sedan alfabetisk ordning på följderna. Gör inget anspråk på globalt minsta antal ord.

## Kontroll efter frysning

Testa den valda tabellen på ringar med 12, 13, 16, 19, 31 och 64 platser. Kontrollera båda riktningarna för en puls. Från två rena motriktade pulser med varje möjlig fördelning av tomrummet, följ alla nåbara bitval till en färdig utåtriktad 1221 med tom bakgrund i övrigt. Från 1221 krävs minst ett steg före återkomst. Kontrollera stopp, cykler utan nytt möte, antal bitbyten och att 2112 verkligen passeras före vändningen. Tillåt identifiering av rotationer. Avbryt vid 100 000 olika lägen per storlek.

För en ring med n platser förutsägs 4(n − 4) + 4 bitbyten mellan färdiga vändningar om varje förflyttning förbrukar en ledig plats. Detta är en hypotes om konstant intervall på fast ring. Tillväxten i 25R ingår inte. Jämför med 25S:s valda fyrastegsregel utan nya ord och pröva att ta bort vart och ett av den valda tabellens aktiva ord. Redovisa också om ett förlopp kan gynna samma puls hela tiden. Separera efterprov från huvudtest.
