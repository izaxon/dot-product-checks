# 25B · Förhandsprotokoll för minne som bärs av rörelse

17 december 2026 · [25A](bits.md) · [H1](foundation.md)

Vi tar bort den stillastående biten. Vi behåller den oändliga kedjan, en gemensam klocka, ett steg per puls och två riktade bitar per plats. Inga spår, givna väggar, hjälpfaser eller läsningar ur tidigare steg får styra regeln. Tre startpulser får användas för skrivning eftersom två fria pulser ensamma inte kan gå in i en avgränsad periodisk bana under en reversibel utveckling. En utgående puls kan däremot ta med sig information.

## Regelklasser

Transportera först samtliga bitar ett steg åt sitt håll. Byt sedan vänster och höger bit på en plats om ett booleskt villkor på grannarnas beläggning är sant. Mötet bevarar beläggningen på varje plats och är därför sin egen invers. Tom omgivning ger aldrig byte. Regeln är spegelsymmetrisk.

- A läser antalet ankommande bitar på varje närmaste granne (0, 1 eller 2). Prova alla 32 tabeller.
- B läser om platserna vid −2, −1, +1 och +2 är upptagna, oavsett riktning eller dubbelbeläggning. Prova alla 512 tabeller. B är en annan klass än A. Räckvidden för ett helt steg, inklusive transport, är högst två respektive tre platser.
- Ingen av klasserna använder en egen minnesbit. Vi gör inget anspråk på fullständig sökning över alla reversibla regler med två bitar. Kontroll utan byten ingår i båda klasserna.

## Skrivning, väntan och läsning

1. Börja med högerpulser på −a och 0 och en vänsterpuls på b. Gå igenom alla 100 par med a och b mellan 3 och 12. Avstånden förhindrar att starten redan innehåller ett närbundet par. Jämför med samma tre platser där alla går åt höger och med speglade förlopp. Detta är riktade indata, inte slumpmässiga starter.
2. Efter 64 steg krävs en utgående puls utanför [−28,28] och exakt två pulser som helt inom [−14,14] växlar mellan två skilda tillstånd med exakt period två. Kontrollera båda faserna och en full återkomst. Utgående pulser måste förbli åtskilda från det bundna paret. Skrivning av noll ska lämna det inre tomt.
3. I varsin kopia vid tid 64 och 65 kommer en identisk ensam sond från −24 åt höger eller från +24 åt vänster. Fortsätt 64 steg. Jämför båda gångerna med nollskrivningen. Läs bara utgående bitar på eller bortom ±16 och dra av motsvarande förlopp utan sond. En annan signal än fri passage räknas som läsbar. Särredovisa hur många fall som ger skillnad vid minst ett respektive alla fyra läsprov. Rapportera också om hela det inre tillståndet efter läsning är identiskt med det ostörda och om två lika starka skrivningar med olika fas går att skilja åt.
4. Existens kräver en regel och en start med bevisat obegränsad lagring och minst ett läsbart prov. Förstörande läsning får räknas men måste anges. För ett positivt exempel väljer vi först minsta räckviddsklass, sedan minst antal aktiva spegelklasser, därefter lägsta regelnummer och lexikografiskt första (a,b). Vid numrering ordnas spegelklassernas minsta representanter stigande, nollfallet utelämnas och första klassen är lägsta bit. A kodar vänster och höger i bas tre, B läser −2 till +2 utan mitten som ett binärt tal från mest signifikanta biten.
5. Kontrollera bevarande, spegling och exakt återgång för vald regel på alla ringtillstånd med 3–8 platser och verifiera huvudutfallet med separat implementation. En förhandsvald kort period är en avgränsning. Ett negativt utfall betyder inte att alla andra perioder eller startmönster misslyckas.

Detta är en prövning av läsbart minne i diskret rörelse. Den prövar inte om en sammanhängande rymd eller en fysisk partikel uppstår.
