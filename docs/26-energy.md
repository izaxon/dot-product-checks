# 26G · Kontroll av startenergi

I [26E](26-extension.md) skilde sig den gamla dubbelgrafens startenergi (cirka 1,83) från de omblandade fallen (median cirka 3,54). Vi tillför därför en riktad kontroll i efterhand.

För varje 64-nodsgraf i 26E, använd dess oberoende slumpfaser som utgångspunkt. Behåll identisk intensitet 1/64 överallt. Justera endast vinklar före försöket med en numerisk lösning av tre skalära krav. Summan av de reella och imaginära fältvärdena ska vara noll och H samma som i motsvarande ursprungliga 25Z-start. Tillåt inga krav på enskilda faspar. Godta fel under 10⁻⁹ i alla tre kraven. Högst 32 deterministiska försök per graf, acceptera första träffen utan att granska dess utveckling. Redovisa missar. Efter start verkar enbart R.

Mät koncentration som i 26E på valfria 14 noder. Kör steg 0,005 och 0,0025. På de dubbla näten mäts även hur mycket fältet avviker från exakt motfas vid start. De justerade faserna innehåller avsiktligt information om grafen. Detta är ett prov av om rätt globala tal räcker för dessa starter. Det får inte räknas som spontan självorganisering. För att kontrollera numeriken upprepas även 26E med steg 0,0025 eftersom tio av de grövre körningarna vid 0,01 hade relativ energidrift över 10⁻⁵.
