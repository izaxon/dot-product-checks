# 25M · Förhandsprotokoll för organisation från likadana noder

[Grundhypotes](foundation.md) · [25L](mail.md)

Hur mycket av 25L:s startläge går att få fram utan att välja roller, ring, pulsantal eller riktning för hand? Vi prövar tre separata led. De är avsiktligt åtskilda så att vi kan mäta kostnaden för varje antagande. Det är ingen enhetlig regel från början till slut.

## Start och omkoppling

För vardera 48, 96 och 192 noder använder vi 64 frön. Bilda enkla sammanhängande trevalenta grafer genom slumpmässig parning av tre portar per nod och förkastning. Förkasta också alla grafer med någon triangel. Alla noder är likadana utan koordinater, roller, pulser eller tända länkar. Använd repots generator, frö 2518000 + 1000 gånger storleksindex 0, 1, 2 plus försökets nummer 1–64. Använd separata härledda strömmar för senare led.

Pröva två varianter från exakt samma startgraf, vardera med 128 gånger ursprungligt nodantal i förslag. På den aktuella grafen av enheter väljs en enhet, en granne och en ytterligare länk på vardera sidan slumpmässigt. Byt plats på de yttre länkarna om det verkligen ändrar grafen och bevarar enkelhet. Mittlänken är kvar. Inga poäng för att skapa en viss figur.

- **Minne.** När en ny triangel uppstår mellan tre fria noder bevaras den om dess tre yttre grannar är olika. Den behandlas därefter som en enhet med tre yttre portar. Vid konkurrens välj slumpmässigt bland möjliga nya trianglar. De inre länkarna är kvar i den fysiska grafen. Ingen ny fysisk nod tillkommer.
- **Kontroll.** Samma typ av omkoppling utan minne. Registrera alla nya trianglar. Först efter sista förslaget får de då befintliga trianglarna grupperas på samma villkor för fortsatt test.

Räkna uppkomna trianglar, antal nät med minst en sådan, kvarvarande grupper och andel fysiska noder i dem. Att minnet uttryckligen gynnar trianglar ska särredovisas. Minne ändrar också vilka byten som blir möjliga.

## Roller och transport

Endast länkar mellan grupperade trianglar kan här bära trafik. Ge dessa oberoende slumpbitar med lika sannolikheter. Vid en nod i den grafen med udda antal tända länkar, byt bit på en slumpmässigt vald anslutande länk. Välj slumpmässigt bland udda noder. Fortsätt till ingen udda finns eller 50 gånger ursprungligt nodantal i kvadrat i ändringar. En överskriden gräns är misslyckande. Jämför med helt släckta länkar från start.

Räkna nät med någon sluten väg, ringantal, ringlängder och andel av ursprungsnoderna som ingår i transportblock. Prova att ett meddelande kan gå hela varvet i båda riktningarna. Vid två aktiva länkar blir deras hörn kanthörn. Det tredje blir inre hörn. Mät även cykelrummets dimension och jämför andelen tomma lösningar med vad likformig fördelning där skulle ge.

## Rytm

Ge varje block på en uppkommen ring ett eget oberoende startförsök med sannolikhet 1/8. Vid träff skickar dess inre hörn en startsignal mot ett av de två kanthörnen med lika sannolikhet. Räkna alla ringar och alla nät, inklusive utebliven aktivitet. Ingen omstart eller sortering efter önskad riktning. Vi testar specifikt 25L:s tvåpulsmekanism. Ringar med noll, en eller fler än två starter räknas separat och kan inte få en träff i det måttet.

Kör varje ring med exakt två starter oavsett riktning med 25L:s enbitsregel och kvittenser. Pröva äldsta kanal först, nyaste först och likformigt slumpval. Inget förhandskrav på ringlängd eller pulsavstånd. Högst 30 000 leveranser per ordning. Kräv sex fullständiga vändpar, en vändning per puls på två på varandra följande delningar utan extra vändningar. Det första paret får komma när som helst. Avstånden i delningar mellan på varandra följande avslutade par ska fördubblas exakt från första mellanrummet. Kräv samma sex avslutningstal under alla tre ordningar. Låsning och ogiltig lokal övergång räknas som miss. Redovisa träffar per ring och per ursprungligt nät, uppdelat på riktning. Kontrollera även den förväntade längdformeln om en sådan kan härledas.

Kontrollera grafvillkor, upprepad körning och omnumrering. Eventuell sökning efter andra parametrar, ordningar eller initialvillkor är efterprov. Inga slutsatser om fysikalisk tid eller om självstart utan tillförd slump.
