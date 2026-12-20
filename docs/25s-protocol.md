# 25S · Förhandsprotokoll för rörelse med en bit åt gången

[25R](priority.md) · [Grundhypotes](foundation.md)

Vi skiljer en förflyttning av ett mönster från 25R:s växande fysiska graf. Enda tillåtna skrivning är att invertera en bit på en befintlig oriktad länk. Ingen flyttoperation, pulsidentitet, fas, klocka, koordinat eller riktning får ges till uppdateringsregeln.

## A · Vad finns på de gamla graferna?

Återskapa de 27 första kontakterna från 25R. Undersök efter alla möjliga lyckade vändningar med FVR om en av pulserna kan återbildas ett steg utåt med oförändrad aktiv ring, oförändrad andra puls och samma grenform. Tillåt byte av grenbas när mönstret förskjuts. Redovisa ringar och utfall med noll, en eller två möjliga riktningar. Undersök också om varje ringplats ens kan bära en lång gren för sig. Detta är geometriska möjligheter, ingen simulering av en vald bitregel.

## B · Kan någon liten regel bära mönstret?

Ge först varje plats på en fast ring en egen sidogren av två fysiska länkar. Dessa extra resurser och den fasta vägen är antaganden. De två länkarna läses från ringen utåt. 0 betyder båda släckta, 1 bara den inre tänd, 2 båda tända, X bara den yttre tänd. Prova dels sammanhängande tänd struktur (uteslut X), dels fri ordning. Starta med en ensam 21 på tom bakgrund.

Sök genom alla 24 ordningar av de fyra bitar som skiljer 210 från 021. Pröva avstånd ett, två och tre längs ringen. Varje plats läser sitt lokala ord utan skillnad på ordet och dess spegelbild. En återkommande läsning ska alltid ge samma lokala beslut. Kräv exakt ett tillåtet bitbyte i varje mellanläge för en ensam puls och vila i tom bakgrund. Övriga läsningar ska lämna bitarna orörda. Mät även vad en eventuell spegelsymmetri i ett mellanläge innebär. Sökningen testar ett på förhand valt mål. Den visar inte att målet valts spontant.

Om flera regler klarar fyra steg, välj minsta radie, därefter minst antal aktiva läsningar och sedan lexikografisk ordning på sorterade läsningar med bitval. Kontrollera alla funna regler i båda riktningarna på ringar med 8, 11, 17 och 64 platser i minst tio varv. Mät varje skrivning. Testa också start från en enda tänd grenbit.

## C · Otränade möten

Frys de funna reglerna. Placera två 21-pulser mot varandra på en ring med 16 platser och sex tomma platser i vardera luckan. Undersök alla möjliga val av en händelse åt gången tills målet 1221 med tom bakgrund, stopp eller återbesök. Redovisa eventuella cykler, avbryt vid 100 000 unika lägen per regel. Ändra inte reglerna efter utfallet. Eventuella fortsättningsprov särredovisas.

Redovisa uttryckligen vad som krävs för att jämföra tillväxt och rytm med 25R.
