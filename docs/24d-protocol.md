# 24D · Förhandsprotokoll för spontana par

Efter [24C](coupling.md). Vi testar om två koncentrationer i samma fält kan uppstå och om en lokal fasändring i vardera ger ett mätbart svar i den andra som beror på återkopplingen. Detta är ett existensprov i modellen.

## Urval utan ingrepp

- Samma momentana kantlag R som i 24C. Periodisk stege med 64 steg, två noder per steg. Övre raden startar med exp(0,01 i ξ)/8, nedre med motsatt tecken. ξ är 64 oberoende standardnormalvärden från NumPy PCG64 per frö 240400–240527. Total intensitet 2. Extra kontroll med ξ = 0.
- RK4 till tid 400, prov var 0,5. Summera intensitet över båda raderna inom tre steg från varje centrum. Välj första tid då två fasta fönster på ringavstånd minst 12 båda haft minst 0,50 vardera i 41 på varandra följande prov (20 tidsenheter). Maximera då det lägre av de två aktuella värdena, sedan summan, sedan första paret i lexikografisk ordning. Rapportera också hur många starter som med samma regel når 80 tidsenheter någon gång.
- Kör med steg 0,005 och 0,0025. Redovisa skillnader i urval. Primärserie är den finare. Behåll hela fältet vid första träff, inklusive bakgrunden. Högst ett par per frö.

## Påverkan i båda riktningarna

Ändra enbart fasen på de fem inre stegen i sändarfönstret, lika på båda rader. Yttersta stegen skyddar kantenergi och ström vid båda gränserna vid starten. Projicera de fem enhetsvektorerna på nollrummet till gradienterna av total energi och summerad längsström. Ta den längsta projektionen (första vid lika) och skala största absolutvärdet till ett. Prova ±0,02 och ±0,01 radianer. Redovisa kvarvarande skillnader i energi och ström. Gör om med ombytta roller från samma ostörda tillstånd.

Mät Y som i 24C, integrerad ström över de sex inre länkarna per rad i mottagarfönstret. Jämför levande R med P som återspelar alla kantvikter från den ostörda utvecklingen vid varje delsteg. Mät också Pᵦ med återspelning bara på kanter som berör mottagaren. Negativ kontroll skär av båda vägarna mitt i mellanrummen.

Sätt D = (Y₊ − Y₋)/2 i R och F = D − motsvarande halvdifferens i P. För varje riktning söks första prov på kvartstidsnätet fram till 20 där

1. |D| och |F| båda når 10⁻⁵ vid 0,02,
2. dubbla svaret vid 0,01 avviker högst 25 % från respektive värde för både D och F,
3. båda ursprungliga fönstren hela tiden hållit minst 0,35 vardera i referensen och i samtliga fyra störda R-förlopp.

Kräv att båda riktningar klarar testet, att svaret vid snitt är under 10⁻¹² och att omkörning från samma tillstånd med grövre tidssteg avviker mindre än 10⁻⁶ i D och F vid träffen. Minst tre olika frön krävs för upprepad observation. Redovisa samtliga utfall. En signal kan förmedlas av en våg som ingreppet självt skapar. Testet avgör varken om det finns en kraft mellan fristående objekt eller hur de skulle ha rört sig utan ingrepp.
