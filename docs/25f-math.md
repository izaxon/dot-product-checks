# 25F · Vad går att bevisa om det växande nätet?

[Till försöket](growth.md) · [Förhandsprotokoll](25f-protocol.md) · [Regeln i kod](../experiments/growth/law.cjs)

Vi antar enkla sammanhängande trevalenta grafer. Två bitar per kant anger var sin riktning. Vid en nod läser vi de inkommande bitarna $x_1,x_2,x_3$. Om alla är noll står noden kvar och sänder noll. Annars ersätts den av en triangel. Hörn i ärver förbindelsen till den gamla grannen i. Hörnet sänder $x_i$ till båda de andra hörnen och $x_j\oplus x_k$ längs den ärvda förbindelsen. Alla avläsningar görs före alla ändringar. Vi följer samma gamla förbindelse även när dess ändar byts ut.

## 1. Invers och tillväxt

Varje hörn har två nya grannar och en ärvd. Olika gamla grannar ger olika nya ändar. Sammanhang och enkelhet bevaras. En omnumrering permuterar bara argumenten i regeln.

En ny triangel innehåller alltid en tänd inre riktning. Varje hörn har bara en granne utanför triangeln. Två hörn i samma triangel har olika grannar utanför den. Därför kan ingen annan triangel gå genom dessa hörn. Trianglar bestående av enbart odelade noder har alla bitar släckta vid utgången av steget.

Leta alltså upp alla trianglar som har någon tänd inre riktning. Läs vid varje hörn de två lika inre bitar som hörnet sänder. Det är den gamla biten **in** till noden från hörnets yttre granne. Dra ihop de funna trianglarna och återställ bitarna i dessa inkommande riktningar. Inkommande bitar vid de övriga noderna var noll. Detta ger en lokal vänsterinvers upp till omnumrering. Varken ålder, koordinater eller tidigare tillstånd behövs.

Ett tillstånd med en enda etta kan inte vara resultatet av ett steg. Varje delning ger minst två inre ettor. Regeln är därför injektiv men inte surjektiv på hela tillståndsrummet. Att en bana kan följas tillbaka innebär inte att alla tillstånd har ett förflutet.

Skriv $s_i$ för antalet noder som tar emot exakt i ettor, $S=s_1+s_2+s_3$, N för antalet noder och K för antalet tända riktningar. Då gäller

$$
N'=N+2S,\qquad E'=E+3S,\qquad K'=2K+2(s_1+s_2).
$$

De två kopiorna av varje inkommande etta ger första termen i K′. En eller två inkommande ettor ger två yttre ettor och tre inkommande ger noll yttre ettor. Antalet lediga riktningar är $3N'-K'$. Varje delning tillför sex bitplatser och en bestämd ändring av grafen. Ingen extern slump används i den styrda körningen. Givet K₄ och stegtalet finns högst 4 096 möjliga resultat från de tolv ursprungsbitarna, även om den växande grafens lagringsbehov är långt större.

Eftersom $3N_t\ge K_t\ge 2^t K_0$ växer nätet obegränsat för varje icke tomt frö. Samtidigt är $N_t\le 3^t N_0$. Antalet ettor kan inte användas som bevarad energi.

## 2. Ett lokalt minne på en ärvd kant

Följ en viss utgång i vid en delning. Om minst en av de båda andra ingångarna j och k är tänd får det nya hörnet i vid nästa avläsning precis paret $(x_j,x_k)$ från sina två syskon. Det måste därför dela sig. Vid nästa delning upprepas samma argument längs den ärvda kanten. De båda sidobitarna fortsätter oförändrade, möjligen med ombytta namn.

**Följd.** Så snart en nod vid delning skickar en etta längs en ärvd riktning förblir den riktningen tänd för alltid. En nolla som kommer av två ettor är på samma sätt permanent. Två nollor ger däremot ingen sådan garanti. Påståendet gäller utgången vid en delning. En startbit eller en bit på en helt ny inre länk kan slockna i nästa steg.

Det är en gräns för tolkningen som våg. En tänd riktning kan lämna ett bestående spår medan båda dess ändnoder fortsätter att bytas ut. Det är inte en fritt passerande puls som återställer bakgrunden.

## 3. Exakt klassificering av de fyra ursprungliga noderna

Det här är ett efterresultat från granskningen av de 218 symmetriklasserna. För varje ursprunglig nod v i K₄ kan man avgöra från startbitarna om v förblir odelad för alltid. Beteckna de andra noderna med i, j och k. Ett villkor med index i nedan ska gälla för vart och ett av de tre valen.

1. Alla riktningar **in till v** ska vara noll.
2. De två bitarna $j\to i$ och $k\to i$ ska vara lika. Kalla deras gemensamma värde $a_i$. Sätt $b_i$ till biten $v\to i$ och $p_i=a_i\oplus b_i$.
3. För varje i med $a_i=0$ ska $p_j=p_k$.

**Sats.** Dessa tre villkor är tillsammans nödvändiga och tillräckliga. Om de inte uppfylls får v sin första ankomst vid någon av avläsningarna 0, 1, 2 eller 3 och delas i steget direkt efter den avläsningen.

### Varför villkoren krävs

Ett brott mot första villkoret ger ankomst direkt. Ett brott mot det andra ger en etta till v vid första uppdateringen. Anta nu att de två första håller. Då sänder i noll till v och $p_i$ åt båda de andra hållen vid första uppdateringen, även när i är helt inaktiv.

Anta $a_i=0$ men $p_j\ne p_k$. Om $b_i=0$ står i kvar och får olika bitar från j och k. Vid andra uppdateringen tänds utgången mot v. Om $b_i=1$ delas i. Dess hörn mot v får noll från båda syskonen. Syskonen får var sin etta från hörnet mot v, noll från varandra och $p_j$ respektive $p_k$ utifrån. Vid andra uppdateringen sänder de därför $p_j$ och $p_k$ till hörnet mot v. Vid tredje uppdateringen skickas deras XOR, en etta, till v. Om v redan har träffats tidigare är slutsatsen redan uppfylld.

### Varför villkoren räcker

För varje i där $a_i=1$ är utgången till v permanent noll enligt avsnitt 2. Övriga fall kan delas upp efter de tre p-värdena.

- **Alla p är noll.** Varje i har tre nollor eller tre ettor som ingångar vid start. De med tre ettor ger permanenta nollor på samtliga gamla utgångar. De med tre nollor har alltså inga nya ankomster och står kvar.
- **Alla p är ett.** Om $a_i=0$ är $b_i=1$. Hörnet mot v får först två nollor från syskonen. Vid den andra uppdateringen får det två ettor från dem, enligt samma beräkning som ovan. Utgången mot v blir därefter permanent noll.
- **p är blandade.** Om någon i har $a_i=0$ måste den vara ensam om sitt p-värde. De andra två har då $a_j=a_k=1$ och $b_j=b_k$. Starten är oförändrad när j och k byter namn. Lagen bevarar denna symmetri. De två sidogrenarna mot hörnet som gränsar till v byts med varandra vid denna spegling och ger alltid lika bitar. Vid varje delning ärver det nya hörnet mot v samma spegelsymmetri. XOR mot v förblir noll.

Därmed får v aldrig någon puls. Beviset kräver ingen gräns för antalet steg.

### Antal mönster

För ett fixerat v har vi åtta val av a när alla p är noll och åtta när alla är ett. Vid vart och ett av sex blandade p-mönster får enbart den avvikande platsen välja a fritt. Det ger $8+8+6\cdot2=28$ mönster inklusive det tomma. Ett mönster kan skydda flera noder. [Uppräkningen](../experiments/growth/permanent.py) kontrollerar villkoren för varje nod i alla 4 096 mönster. Bland de 4 095 icke tomma finns 84 med en, 6 med två och 4 med tre permanent odelade noder.

### En annan startgraf

På K₃,₃ med grupperna {0,1,2} och {3,4,5} startar vi med en puls 0→3. Bytet av 1 och 2 bevarar starten och byter de båda sidogrenarna vid var och en av de tre grannarna till 0. Deras utgångar mot 0 får alltid lika bidrag. Även efter delningar bevaras speglingen vid hörnet mot 0. Därför förblir nod 0 odelad för alltid.

## 4. Skalan som finns inbyggd i full delning

Anta att alla noder delas vid varje steg, oberoende av pulser. För två olika gamla noder på avstånd d ligger avståndet mellan valfria barn mellan $2d-1$ och $2d+1$. Varje kortaste väg över minst d gamla kanter måste använda minst en inre kant mellan på varandra följande yttre kanter. Att direkt gå tillbaka längs samma kant kan inte ingå i en kortaste väg. Omvänt kan vi följa en gammal kortaste väg med en inre kant vid varje mellanliggande nod och högst en extra vid vardera änden. Barn till samma nod ligger på avstånd högst ett.

Genom iteration är diametern högst en konstant gånger $2^t$. Efter första fulla delningen väljer vi två noder på avstånd minst två. Deras respektive ättlingar utgör var sin fast positiv andel av nätet vid alla tider. Avståndet mellan dessa två mängder är minst $1+2^{t-1}$ vid steg t. Därmed växer även medelavståndet som $2^t$ upp till konstanta faktorer. Antalet noder är exakt $N_0 3^t$. Följaktligen

$$
\lim_{t\to\infty}\frac{\log N_t}{\log D_t}=\frac{\log 3}{\log 2}\approx 1{,}585.
$$

Det är ett exakt resultat för **full delning** och just denna definition av avståndsskala. För pulsstyrningen har vi bara mätningar över ändliga storlekar. Den är inte identisk med full delning ens när alla startbitar är tända.
