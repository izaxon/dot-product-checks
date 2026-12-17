# 25H · Vad kan läsas lokalt, och vad kräver minne?

[Rapport](reader.md) · [Förhandsprotokoll](25h-protocol.md) · [Geometrin i 25G](25g-math.md)

S betecknar skrivstarten längs en triangelsida i prismat. M betecknar starten mellan prismats två trianglar. Skrivtiden t är antalet delningar före frysningen. Läsaren ser ingen skrivpuls. En ankomst u→v har observationerna T = 1 om v ingår i en triangel och F = 1 om portbytet i 25G skickar läsaren vidare till en annan granne än u. Märk att F är en enda observerad bit men att själva portbytet får använda upp till tre grannskapssteg.

## 1. En ensam sen avläsning ger ingen vinst

På fryst graf är nästa riktade kant

$$
L(u,v)=(v,P_v(u)).
$$

Varje $P_v$ är en permutation som är sin egen invers. Från v→w kan föregångaren därför entydigt rekonstrueras som $P_v(w)\to v$. L är en permutation av alla 3N riktade kanter.

En likformig start förblir likformig efter varje på förhand bestämt antal steg. Varje enskild observation av det aktuella läget har då samma fördelning som vid start, inom vardera klass. Det gäller även om läsaren ser ett helt lokalt grannskap. En senare observation kan däremot **tillsammans med den första** visa hur närliggande platser hänger ihop. En stoppregel som beror på tidigare observationer använder också information från dem.

Om F = 0 två gånger i följd har båda ändarna av samma kant vänt pulsen. Den kommer att studsa där för alltid. På varje fryst graf med denna deterministiska regel är därför frågan ”kommer jag någonsin att fortsätta utan att vända?” avgjord efter högst två observationer.

## 2. Exakta tal för hela varv

Här används endast hela varv $r\ge1$ i S och lika många skrivsteg i M. Sätt

$$
m=2^{r+1},\qquad t=2m-4,\qquad N=4m-2,\qquad A=3N.
$$

Båda näten har A möjliga riktade starter. Varje rad i följande tabeller beskriver en oändligt upprepad observationsföljd. En siffra kodar $2T+F$. Exempelvis betyder 1 fortsatt färd utanför en triangel, 2 vändning i en triangel och 3 fortsatt färd i en triangel. Roteringar av ett ord räknas som olika startfaser.

### S · Ringen

Enligt [25G](25g-math.md) finns m block längs ytterkanten. Varje block är en triangel med två ringhörn och ett inre hörn. Utanför trianglarna finns m−2 noder i ett träd. De två ursprungsrötterna binds samman av en kant. Trädet har m−3 inre kanter och m länkar ut till blocken.

Vid ett ringhörn byter P de båda portarna längs ringen. Vid ett inre hörn byter P de två portarna till ringhörnen. En förälder direkt innanför blocken byter portarna till sina två barn som är T-noder. Andra trädnoder har inga T-grannar och vänder alltid.

| Rörelse | Upprepad följd | Antal starter per angiven fas |
|---|---|---:|
| Inre trädkant, ständig vändning | 0 | 2m−6 |
| Mellan förälder och block | 12, 21 | m vardera |
| Mellan inre hörn och ringhörn | 32, 23 | 2m vardera |
| Längs ringen | 3 | 4m |

Det ger $2m-6+2m+4m+4m=A$. Samtliga följder har period högst två. Två hela observationer av T och F avgör därmed alla framtida T- och F-svar om vi redan vet att grafen är S.

### M · Stegen

De båda ändarna av den ärvda pulskanten utgör var sin spets i en triangel. Vid varje spets byts inga portar. Vart och ett av de fyra hörnen där trianglarna möter stegen byter porten mot spetsen med porten längs stegen. Övriga stegplatser har högst en T-granne och vänder därför. Vid hela varv är stegen tillräckligt lång för att de båda ändarnas grannskap ska fungera på detta sätt.

| Rörelse | Upprepad följd | Antal starter per angiven fas |
|---|---|---:|
| Inre stegkanter | 0 | A−22 |
| Mellan spetsarna eller tvärs över ändparen | 2 | 6 |
| Från stegen till spetsen och tillbaka | 0323, 3230, 2303, 3032 | 4 vardera |

Den sista raden består av fyra olika sträckor med två kanter. På varje sträcka finns fyra riktade starter. Mittpunkten fortsätter medan ändarna vänder. Summan är åter A.

### Träffandelar och vad längre följder tillför

En läsare svarar S vid minst en träff, annars M. Med lika sannolika klasser blir resultatet $(H_S+A-E_M)/(2A)$ där $H_S$ är rätt i S och $E_M$ fel i M.

| Sensor | Rätt i S | Fel i M | Gränsvärde |
|---|---:|---:|---:|
| T en gång | 9m | 18 | 7/8 |
| T minst en gång av två | 10m | 22 | 11/12 |
| F en gång | 7m | 8 | 19/24 |
| F minst en gång av två | 10m | 16 | 11/12 |

T-vinsten är $(m-4)/(2A)$ och går mot 1/24, ungefär 4,17 procentenheter. F-vinsten går mot 1/8, alltså 12,5 procentenheter. För båda läsarna ger fler observationer med samma ”minst en”-regel ingen ytterligare förbättring här.

**Om ordningen sparas** blir svaret mer nyanserat. F-följderna har i båda graferna period högst två. Två F-svar räcker även för den bästa klassificeraren som ser hela följden. Från T ensam kan en längre följd skilja M:s roterade 0111 från S:s konstanta eller alternerande svar. Fyra T-svar räcker för att skilja ut dessa 16 starter. De sex konstanta ettorna i M förblir tvetydiga. Med fyra kombinerade svar är den enda gemensamma följden konstant 0. Den förekommer på 2m−6 starter i S och A−22 i M. Vid lika sannolika klasser är det bäst att gissa M där. Därmed är den högsta träffandelen för **godtyckligt lång** T- och F-historik vid hela varv

$$
1-\frac{2m-6}{2A}\ \longrightarrow\ \frac{11}{12}.
$$

Detta tak gäller de två angivna signalerna. Att läsa fler detaljer i grafen ändrar uppgiften.

## 3. Fyrkanter och skrivfas

En fyrkant betyder en enkel cykel med fyra kanter. En boll med radie k visar alla noder på högst k kantstegs avstånd och alla kanter mellan just dessa noder. En observation görs vid ankomstnoden v. Det finns ingen åtkomst till hur två ännu osedda ändar hänger ihop.

**S.** När en nod delas förstörs varje fyrkant genom den gamla noden. Varje gammal triangel genom noden ger en ny fyrkant genom två intilliggande nya hörn. Det finns inga andra nya fyrkanter. En cykel genom tre nya hörn och bara en yttre nod skulle kräva att två nya hörn delar yttre granne, vilket är uteslutet.

Prismat har tre fyrkanter. Vid den första delningen försvinner två, en tillkommer, och båda återstående går genom den andra mottagaren D. D ingår då inte i någon triangel. Därför finns ingen fyrkant vid steg 2. Vid varje senare par av delningar är första mottagaren i exakt en triangel och den andra är ett annat hörn i samma gamla triangel. Den första delningen skapar en fyrkant genom den andra mottagaren. Den andra delningen förstör den och skapar ingen ny. Detta följer av [varvbeviset i 25G](25g-math.md). Från steg 2 har S alltså noll fyrkanter vid jämna skrivtider och exakt en vid udda.

**M.** Mellan de två triangulära spetsarna finns en stege. Från början har den två tvärpar. För varje delning läggs ett nytt tvärpar till vid ena änden. Efter t steg finns t+2 tvärpar. Två på varandra följande tvärpar bildar en fyrkant. Från ett hörn i stegen syns minst en hel sådan fyrkant inom två steg. Även från en spets syns de två närmaste tvärparen inom två steg. Inom **tre** steg syns från varje nod minst tre sammanhängande tvärpar och därmed minst två olika fyrkanter för alla $t\ge2$.

Två slutsatser följer.

- Vid hela varv, eller andra jämna skrivtider från steg 2, räcker en enda fråga inom radie två om det finns **någon** fyrkant. Före steg 2 är de två graferna likadana.
- **Efterprov.** Vid okänd skrivtid från steg 2 räcker en enda fråga inom radie tre om det finns **minst två** fyrkanter. Ja betyder M och nej betyder S. Läsaren behöver ingen karta, räknare för skrivtiden eller tidigare observation. Denna testfunktion lades till efter huvudförsöket. Den är en separat avläsning och ingår inte i portbytet P.

## 4. Varför radie två ibland är otillräcklig även med obegränsat minne

Det räcker med ett motexempel vid skrivsteg 5. I båda graferna finns då en triangel xyz där xy också ingår i fyrkanten xypq. Välj en läspuls på xy. Portbytet vänder den vid både x och y. Den studsar alltså för alltid.

Här är de två vyerna under **samma** lokala namngivning i båda graferna. Låt z ha en yttre granne h och låt q och p ha var sin ytterligare granne a respektive b. De gemensamma synliga kanterna är xy, xz, yz, xq, yp, pq och zh. Vid x syns även qa. Vid y syns i stället pb. Inga ytterligare kanter syns inom radie två. Skillnaden att a och b är sammanbundna i M kan aldrig ses därifrån eftersom de aldrig ligger i samma radie-två-vy. [Kontrollkoden](../experiments/reader/radius.cjs) jämför de båda inducerade grafernas grannmatriser med samma mappning i båda riktningarna och kontrollerar vändningarna.

Därför får en läsare som följer P och endast observerar radie två, ingång och utgång exakt samma följd för dessa två starter. Hur mycket historik den än sparar kan den inte alltid svara rätt. Med den antagna rörelselagen och krav på säker avläsning från **varje** riktad start vid **varje** skrivtid från steg 2 är radie tre både nödvändig och tillräcklig. Om läsaren får välja sina egna vägar, märka noder eller skicka flera sonder är det en annan fråga.
