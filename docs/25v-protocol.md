# 25V · Energibevarande före mötet

[Grundhypotes](foundation.md) · [Lägesbild](25u-status.md)

## 25V · Ett bitbyte eller ett utbyte

Samma två bitar per plats som 25U. 0 = 00, 1 = 10, X = 01, 2 = 11 i ordningen inre, yttre. Ringen ligger fast. Inga nya dynamiska variabler.

- **D.** Summera antalet olika bitar mellan grannar, separat för de två spåren. Filtrera vart och ett av 25U:s 124 förslagssystem med kravet att endast steg med exakt oförändrad summa får utföras. En fri puls har energi fyra. En helt enhetlig ring har noll energi.
- **P.** Som D men lägg till ett per par lika grannar vars gemensamma tillstånd är skilt från 0. Denna energi är positiv för alla icke-tomma tillstånd. Den valdes för att en fri följd 210, X10, X20, X21, 021 ska ha konstant energi fyra. Pröva samtliga 124 system även här.
- **B.** En tänd bit kostar ett. Ett ensamt bitbyte kan aldrig bevara summan. Tillåt istället ett utbyte mellan olika bitvärden på samma spår på två intilliggande platser. Sök alla kortaste ordningar för att flytta 210 till 021 och alla kortaste bitvillkor per delsteg på lediga riktade utbyten. Läs utbytets två platser och upp till två ytterligare platser på varje sida. Samma spegelregel och likvärdighetskontroll som 25U.

Välj endast regler som lämnar tom bakgrund i vila och flyttar en ensam puls utan alternativa steg åt båda håll. Kontrollera ringar med 12, 16, 19 och 31 platser. Lås reglerna före nya tvåpulsprov. 25U:s regler har redan undersökts utan energifilter. Urvalet är blindat för nya mötesutfall, inte för tidigare erfarenhet av modellklassen. Räkna D och P per tidigare regel och redovisa även unika funktioner efter filtrering.

## Mötesprov

Starta med 21, sex nollor, 12 och sex nollor. Använd likformigt val bland tillåtna händelser för sannolikhetspåståenden. Undersök alla valordningar upp till 100 000 tillstånd per regel, räknat upp till rotation. Mät varje övergångs energi. Kontrollera stopp, möjliga och tvingande återkomster samt om båda pulserna kan återbildas efter mötet. Markera avbrutna grafer separat.

Räkna ett rent motriktat par med högst två lediga platser framför som nära och ett med minst åtta som åter utgående. Testa om varje oändligt förlopp besöker båda mängderna oändligt ofta utan möjlighet till stopp. Testa även det svagare kravet att varje sluten återkommande klass innehåller båda och inga stopp finns. Särredovisa det strängare testet med exakt 2112 och 1221 från 25T. Pröva vinnare på fler storlekar. Upprepad kontakt är ett mått på mönster, inte identifiering av enskilda partiklar.

## Fortsättning och avslut

Särredovisa eventuella konstruerade förbättringar. Pröva vad som överlever utanför ringen och jämför med 24A–D:s kontinuerliga regel på oregelbundna nät. Avsluta med ett beslut om vilken modell som har stöd för fortsatt arbete mot H1. Förklara vad som lagts in, vad som mätts och vad som faktiskt visats för en och samma regel.
