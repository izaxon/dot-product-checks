# 25E · Hur många korta slingor kan signalerna skapa?

[Försöket](order.md) · [Förhandsfrågan](25e-protocol.md) · [Reversibilitet i 25D](rewire.md)

Tänk på ett stort sexkantsnät där varje nod ingår i korta slingor. I ett likformigt valt trevalent nät är det mycket ovanligt att så många lokala vägar möts igen. Här går det att jämföra hur ovanligt det är med hur många signalmönster som kan väljas.

## Påstående

Låt N vara jämnt. Välj startgrafen likformigt bland alla sammanhängande enkla grafer med N namngivna noder av grad tre. Anta att varje graf har högst $2^{bN}$ interna tillstånd med konstant b. Låt utvecklingen vara en given permutation av det gemensamma tillståndsrummet. För 25D är $b=3$ tillräckligt eftersom det finns 3N riktade bitar. Alla pulsantal får användas.

Fixera en heltalsgräns L och en positiv andel $\epsilon$ som inte beror på N. Med sannolikhet som går mot ett när N växer finns **inget val av startsignaler** som vid en förutbestämd tid ger en graf där minst $\epsilon N$ noder ligger på enkla cykler av längd högst L. Tidpunkten får bero på N. Detsamma gäller om försöket får välja bland upp till $2^{O(N)}$ i förväg givna tidpunkter.

Det spelar ingen roll hur smart startmönstret väljs efter att man sett grafen. Vi behöver inte anta att nätet blandas väl eller att uppdateringen är lokal.

## Bevis genom räkning

**1. Hur många startgrafer finns det?** Skriv $M_N$ för deras antal. Det finns $(N-1)!/2$ odirigerade Hamiltoncykler på de namngivna noderna. Dela varje cykel enligt en bestämd konvention i två sammanhängande halvor om $h=N/2$ noder och lägg till en perfekt parning mellan halvorna. Endast två cykelkanter går mellan halvorna. Högst $2(h-1)!$ av de $h!$ möjliga parningarna använder någon av dem. Återstoden ger enkla sammanhängande trevalenta grafer.

Samma slutgraf kan räknas flera gånger. Den har högst $3^N$ Hamiltoncykler eftersom man vid varje nod kan ange vilken av de tre kanterna cykeln utelämnar. Resten av grafen bestämmer parningen. För stora N följer

$$
M_N \ge \frac{(N-1)!\,[h!-2(h-1)!]}{2\cdot 3^N}
       \ge N^{3N/2}\,2^{-O(N)} .
$$

Den sista uppskattningen följer av att summan av logaritmerna från 1 till n är minst integralen av logaritmen från 1 till n.

**2. Många noder på korta cykler ger många åtskilda cykler.** Välj en maximal samling noddisjunkta cykler med längd högst L. Varje annan sådan cykel måste beröra samlingen. Alla dess noder ligger därför på avstånd högst L från en vald cykel. En boll med radie L i en trevalent graf innehåller högst $B_L=1+3(2^L-1)$ noder. En vald cykel täcker därmed högst $L B_L$ noder när vi räknar in dess omgivning. En graf i målklassen innehåller åtminstone

$$
r=\left\lfloor \epsilon N/(L B_L)\right\rfloor
$$

noddisjunkta cykler. För fasta parametrar växer r proportionellt mot N.

**3. Hur många målgrafer finns det?** Ange en ordnad lista över r sådana cykler. Det finns högst $L^r$ längdlistor. För en lista med sammanlagt s noder finns högst $N^s$ sätt att fylla platserna. Varje nod på en cykel har en ledig halvkant, övriga tre. De återstående $3N-2s$ halvkanterna kan paras på högst $(3N)^{3N/2-s}$ sätt genom att varje gång välja partner till den första lediga halvkanten. Även ogiltiga grafer får räknas i denna övre gräns. Varje målgraf har räknats minst $r!$ gånger genom ordningen på de disjunkta cyklerna. Antalet målgrafer F uppfyller alltså

$$
F \le \frac{L^r}{r!}\max_s \left[N^s(3N)^{3N/2-s}\right]
\le \frac{N^{3N/2}2^{O(N)}}{r!}.
$$

**4. Räkna baklänges.** Vid en given tid har de F målgraferna sammanlagt högst $F2^{bN}$ möjliga fullständiga tillstånd. Varje sådant tillstånd har exakt en föregångare när vi går hela vägen tillbaka till start. Antalet olika startgrafer som kan nå målet med något pulsmönster kan därmed högst vara $F2^{bN}$. För T möjliga avläsningstider får vi genom att summera

$$
P(\text{nå målet})\le T\,2^{bN}\frac{F}{M_N}
\le T\,\frac{2^{O(N)}}{r!}.
$$

Eftersom $\log_2(r!)=r\log_2 N-O(N)$ för detta r, går gränsen mot noll även för $T=2^{O(N)}$. Det avslutar beviset.

## Vad betyder det för ett rum?

För varje **fast** radie R ser nästan alla noders omgivningar ut som träd i den här gränsen. Ett undantag kräver en cykel av längd högst $2R+1$ i bollen, vilket man ser genom att lägga en extra kant till ett bredden-först-träd. Varje cykelnod kan befinna sig nära högst $B_R$ centrum. En positiv andel undantag skulle därmed kräva en positiv andel noder på korta cykler.

I synnerhet kan vi inte från den startfördelningen typiskt få en familj där en fast positiv andel av noderna har bollvolym högst $C R^d$ för alla radier från en fast undre gräns upp till en gräns som växer med N, med C och d oberoende av N. Välj en tillräckligt stor men fast R så att $1+3(2^R-1)>C R^d$.

Beviset ger ingen användbar numerisk sannolikhetsgräns vid just 1 024 noder. Det utesluter varken enstaka slingor, förändrade avstånd, minne i kanterna eller rumslig ordning som syns först på skalor som själva växer med N. Det gäller inte heller ett system som växer från en liten startstruktur, en annan startfördelning eller en modell där en omgivning kan ta emot information utanför det räknade tillståndsrummet. Att hitta ett undantag från antagandena räcker inte för att visa att ett rum uppstår där.
