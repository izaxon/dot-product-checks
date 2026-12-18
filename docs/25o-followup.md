# 25O · Efterprov av händelseordning

[Huvudprotokoll](25o-protocol.md)

I första serien gav 7 av 10 240 starter en träff. Alla sju använde sex tändningar och ingen släckning. Sex av dem hade 14 noder utanför ringen och ringlängd 6, 8 eller 12. Med tre andra händelseföljder på varje lyckad graf fick vi 0 av 21. Följande efterprov väljer därför ett gynnsamt område och mäter hur stor del av resultatet som kommer från händelseordningen.

1. Kör huvudregeln ytterligare 1 024 gånger per tidigare lyckad graf. Använd samma graffrö med händelsefrö lika med graffröet plus 20 000 000 plus löpnummer 1–1 024. Detta mäter känsligheten på utvalda grafer.
2. Pröva 4 096 nya grafer per ringlängd 6, 8 och 12 med 14 övriga noder. Graffrö är 30 000 000 + 100 000 gånger ringlängden + löpnummer 1–4 096. Kör fyra händelseföljder per graf med graffröet plus 4, 5, 6 respektive 7 miljoner. Redovisa träffar, grafer med träff och grafer med upprepad träff. Första följden på varje graf särredovisas. Behandla grafen som enhet vid jämförelse.
3. Använd oförändrade träffvillkor och stegtak. Spara träffarnas detaljer och antal träffar per graf. Undersök separat om det går att garantera fortsatta möten genom att kontrollera nätets tillstånd efter uppkomsten. Skilj i så fall ett sådant matematiskt villkor från den uppmätta frekvensen.
