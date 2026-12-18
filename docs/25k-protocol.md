# 25K · Förhandsprotokoll för lokala händelser utan gemensam klocka

18 december 2026 · [25I](twin.md) · [25J](phase.md) · [Grundhypotes](foundation.md)

Vad återstår av den speglade prismastartens gemensamma rytm om regeln inte längre anropas i gemensamma tidssteg? Vi skiljer antal lokala förändringar, ordning mellan beroende händelser och avstånd mellan återkommande vändningar. Fysikalisk tid eller varaktighet förutsätts inte.

## Tre modeller

Samma prisma och tända riktningar 0→1 och 4→5 som i 25I. Behåll portpermutationen och delningen. En händelse kan börja vid endera mottagaren. En vilande riktning följer den ärvda länken. Flera ankomster till samma mottagare behandlas alltid ihop. Om en ensam uppdatering skulle skriva på en redan tänd riktning är den blockerad. Pröva då andra mottagaren, registrera låsning om ingen får gå.

1. **Fri.** Uppdatera en vald mottagare åt gången.
2. **Lokal konflikt.** Om delning av den ena mottagaren skulle ändra den andras omedelbara utgångsport i någon av ordningarna, uppdatera båda tillsammans på den gamla grafen. Annars som i fri. Jämför portarna längs ärvda länkar. En ändring mellan två fortsättningar räknas också. Bara närliggande delningar kan påverka valet.
3. **Hel passage.** Som lokal konflikt. När samtliga deltagare går från en yttre länk in längs sin mottagartriangel, låt dem göra även nästa val och delning inom samma lokala händelse. Läs då den ändrade grafen. Avbryt förlängningen om den skulle kräva ytterligare deltagare eller vara blockerad. Inget annat val av mottagare mellan dessa två delningar per deltagare.

Den sista modellen inför lokal odelbarhet. Vi testar den separat. Ingen regel får läsa händelsenummer, tid, grafstorlek, nodnamn, pulsnamn eller målföljden. Ordningen mellan möjliga händelser ges utifrån som testindata, utan tidsintervall. A och B används av observatören.

## Mätning

Kör varje modell med samma 132 listor av önskade initiativ. Använd alltid A, alltid B, växelvis AB, växelvis BA, 64 likformiga slumplistor, 32 med sannolikhet 0,9 för A samt 32 med serier av 1–16 upprepade val av samma slumpade sida. Använd repots deterministiska slumptalsgenerator med startvärden 2511001–2511064, 2512001–2512032 respektive 2513001–2513032. Avsluta efter första hela händelse som når minst 4 096 delningar eller vid låsning. Redovisa även rena ensidiga försök som stresstest utan krav på rättvisa.

- S räknar delade noder sedan starten. Kontrollera efter varje deluppdatering att S kan läsas ur nätet som (N−6)/2. Pröva bevarat pulsantal och enkel trevalent graf. S mäter ackumulerad aktivitet. Två samtidiga delningar ger två enheter.
- Ett gemensamt märke kräver att båda pulserna vänder i **samma lokala deluppdatering** vid olika mottagare. För full träff krävs märken exakt vid S = 4, 8, 16, …, 4 096 utan andra vändningar till och med gränsen. Detta är 25I omräknat till delningar. Notera enskilda vändningar, delade mottagare och första avvikelse. En rent seriell modell kan inte ge samtidiga vändningar vid skilda mottagare. Jämför därför också ordningsoberoende av samtidighet genom att mäta vardera pulsens egna vändnummer.
- Det andra testet kräver att var och en vänder exakt vid sitt eget besök 2, 4, 8, … inom observerat intervall och att båda nått minst 128 egna besök. Redovisa hur ofta båda verkligen nådde gränsen och största skillnaden i antalet besök. Samma lokala räkning innebär inte samtidighet.
- Kontrollera 25I med bibehållna gemensamma steg som positiv kontroll. Visa minst ett lokalt exempel på ordningsberoende och sök även oberoende händelser som kan byta ordning. Vid träffar, undersök om en matematisk förklaring fungerar för godtycklig initiativordning. Märk ytterligare sökningar som efterprov.

En stabil följd i S räcker för en gemensam ordning av återkommande händelser för denna start. Ingen slutsats om jämna tidsintervall, absolut tid eller oberoende av alla val av lokal regel.
