# 27 · När två vågskillnader står vinkelrätt

[Resultat och beslut](27-result.md) · [Lokala svängningar](27-modes.md) · [Kod](../experiments/elastic/) · [Grundhypotes](foundation.md)

Vi börjar med den enklaste versionen, D, från [27L](27-dot.md). Den växte fram ur försöken med R. Här räcker en enda lokal skalärprodukt för att avgöra **när** ett byte får ske. För att avgöra **vilket** byte som utförs tillkommer ett val. Vi prövar båda riktningarna av det valet som olika lagar.

## 1. Tillstånd och fri utveckling

En sammanhängande enkel graf med exakt tre grannar per nod bär ett komplext tal $z_i$ per nod, alltså två reella tal. Grafens grannlistor är också information. Vi förutsätter en tidsparameter och en given startgraf men varken koordinater, färger, nodroller eller två kopior. Vi använder $\langle x,y\rangle_{\mathbb R}=\operatorname{Re}(\bar x y)$ för den vanliga reella skalärprodukten i fältets två komponenter.

Med grannmatris B och oviktad Laplacian $L=3I-B$ följer D mellan händelser lagen

$$
i\dot z=Lz,\qquad
H=z^*Lz=\sum_{\{i,j\}\in E}|z_i-z_j|^2.
$$

Varje länk räknas en gång. På fast graf gäller $z(t)=\exp(-iLt)z(0)$. Därmed bevaras $M=z^*z$, H och $K=\|Lz\|^2$. Eftersom varje rad och kolumn i L summerar till noll bevaras även den komplexa summan $S=\sum_i z_i$. På hela banan gäller lösningen med matrisexponential bara styckvis. Ingen matrisexponential behövs för en lokal beräkning av högerledet. Valen av länkbyten gör hela förloppet tillståndsberoende.

## 2. Ett byte utan energihopp

Betrakta fyra skilda noder på en väg a–b–c–d. Kräv att ac och bd saknas. Ersätt ab, cd med ac, bd och behåll bc. Alla grader bevaras. För varje gammal väg kan de förlorade länkarna ersättas med vägar via bc. Grafen förblir sammanhängande. Det omvända bytet är möjligt via d–b–c–a. Om ad också finns kan ett och samma grafbyte ha två beskrivningar. De räknas bara en gång.

Med oförändrat fält är ändringen i energi exakt

$$
\begin{aligned}
\Delta H&=|z_a-z_c|^2+|z_b-z_d|^2-|z_a-z_b|^2-|z_c-z_d|^2\\
&=2\langle z_a-z_d,z_b-z_c\rangle_{\mathbb R}.
\end{aligned}
$$

Utför bytet vid en passage genom noll med icke-noll derivata. I det generiska fallet är skillnaderna vinkelräta just då. Nollvektorer kan också ge noll. Konstant likhet utlöser inget byte. Ingen amplitud roteras eller korrigeras i själva händelsen. Därför bevaras H, M och S exakt i den matematiska modellen på varje förlopp av isolerade giltiga händelser.

### Hur samma konstruktion fungerar med R

I de tidigare varianterna [U, S, T, I och K±](27-protocol.md) används R mellan byten. För $s=|z_i-z_j|^2$, $q\cosh^2 q=6s$, $w=1-\frac12\tanh q$ och $F(s)=ws+q^2/24$ gäller $F'=w$. H är nu summan av F över länkarna. Skillnaden mellan den nya och gamla summan av två F-termer får passera noll. Den förenklade skalärprodukten gäller bara för $F(s)=s$. I alla dessa fall gäller

$$
A_i=\sum_{j\sim i}w_{ij}(z_i-z_j),\qquad i\dot z_i=A_i,\qquad
\dot H=2\operatorname{Re}\sum_i\overline{A_i}\dot z_i=0.
$$

Även här är $\sum A_i=0$ och $\sum\bar z_i A_i$ reell. M och S bevaras. Se [25Z](25z-math.md) för härledningen av F.

## 3. Två lokala val med olika följder

Vågens totala kvadrerade förändringstakt är $K=\sum_i|\dot z_i|^2=\sum_i|A_i|^2$. Bytet kan bara ändra de fyra berörda termerna om z hålls fast. Följaktligen behöver vi inte mäta K globalt. D+ accepterar precis när de nya fyra termerna har större summa. D− accepterar när den är mindre. D0 accepterar varje giltig passage. K+, K− och U gör respektive sak med R.

En ännu kortare formel för D följer av $K=6H-9M+\|Bz\|^2$. Skriv $r_{i|j}=\sum_{k\sim i,\,k\ne j} z_k$ före bytet. Vid korsningen blir

$$
\Delta K =
2\langle z_c-z_b,r_{a|b}-r_{d|c}\rangle_{\mathbb R}
+2\langle z_d-z_a,r_{b|a}-r_{c|d}\rangle_{\mathbb R}.
$$

Detta fås genom att para ihop ändringarna av $|(Bz)_a|^2$ och $|(Bz)_d|^2$, sedan b och c. Kvadraterna på de utbytta värdena tar ut varandra. Den sista likheten använder $\Delta H=0$. I koden räknas de fyra termerna direkt och den kortare formeln prövas oberoende i [verify.py](../experiments/elastic/verify.py). Allt som behövs är vägen och de berörda nodernas grannar. Nodnumren används för att undvika dubbelräkning. Ingen global sortering av möjliga grafer ingår i lagen. Simuleringen söker nästa händelse i en gemensam tidsparameter.

## 4. Varför ett snabbare fält kan ge växlande ordning

Låt V mäta hur olika värdena är hos grannarna till samma nod. Samma par kan räknas från flera mellanliggande noder.

$$
V=\sum_i\ \sum_{\{j,k\}\subset N(i)}|z_j-z_k|^2.
$$

För de tre grannarna i varje rad är den inre summan tre gånger summan av deras kvadrerade belopp minus kvadraten på deras summa. Summera över i. Eftersom varje nod är granne till precis tre noder blir

$$
\boxed{V=9M-\|Bz\|^2=6H-K.}
$$

Detta är en identitet i den oviktade modellen. D+ gör V mindre vid varje byte och håller V konstant däremellan. D− gör tvärtom. **D+ gynnar därmed likhet på två hopps avstånd.** Vi lägger inte in en färglista eller en ring men har gjort ett riktat urval som matematiskt gynnar ett visst slags ordning. Intervallet mellan händelser har ingen sådan inbyggd dämpning.

Om V är noll har varje par av noder sammanbundet av en jämn vandring samma värde, genom upprepad användning av tvåstegsregeln. På en sammanhängande graf med en udda cykel kan varje vandrings paritet ändras med en omväg, så fältet är konstant. På en sammanhängande tvådelad graf får fältet vara konstant på var och en av de två delarna. Omvänt ger alla dessa fält V = 0. En kubisk tvådelad graf har lika stora delar eftersom samma länkar måste räknas från båda sidor.

### Varför perfekt ordning ofta är omöjlig

Sätt $P=M-|S|^2/n$. Det anger intensiteten utanför det rumsligt konstanta fältet. För $P>0$ gäller i D

$$
\frac{H^2}{P}\le K\le 6H.
$$

Den undre gränsen följer av Cauchy–Schwarz på fältet efter att dess medelvärde dragits bort. Den övre följer av V. Vid nedre likhet ligger hela den icke-konstanta delen i en enda egenfrekvens. Vid övre likhet måste en icke-konstant lösning ha $H=6P$. På en tvådelad graf ligger nämligen den återstående delen då helt i den växlande moden med egenvärde sex. Vanliga slumpstarter uppfyller inte denna exakta relation. Att bli tvådelad räcker alltså inte för att hela vågen ska kunna växla perfekt mellan två värden.

Ännu skarpare, på en given graf med spektralgap $\lambda_2$ gäller

$$
V=\sum_\ell\lambda_\ell(6-\lambda_\ell)|c_\ell|^2
\ge \lambda_2(6P-H),
\qquad z=\sum_\ell c_\ell v_\ell.
$$

När $H<6P$ och V pressas ned måste även spektralgapet bli litet för att V ska kunna bli godtyckligt litet. Det är ett samband mellan fältets ordning och nätets möjlighet att bära en långsam variation. På en fast ändlig mängd sammanhängande grafer är minsta möjliga gap positivt. Ett litet gap kan också bero på en enda flaskhals. Det är inget bevis för någon rumslig dimension.

### Vad som är tvingande och vad som mäts

I D+ är K monotont växande och begränsat på varje bana, i D− monotont avtagande och begränsat. Det ger ett gränsvärde för K på en oändlig bana men garanterar varken att själva grafen konvergerar eller att ett optimalt tillstånd nås. Exempelvis kan ett fält i en enda egenmod på vilken fast graf som helst enbart rotera. Då är varje kostnadsskillnad konstant och inget byte utlöses. En sådan start på en graf med en udda cykel är ett motexempel mot ett allmänt krav på tvådelning.

Varje mod i intervallet $[\epsilon,6-\epsilon]$ bidrar med minst $\epsilon(6-\epsilon)$ gånger sin intensitet till V. Därför gäller

$$
\sum_{\epsilon\le\lambda_\ell\le6-\epsilon}|c_\ell|^2
\le \frac{V}{\epsilon(6-\epsilon)}.
$$

D+ gynnar ändarna av spektrumet. D− minskar i stället den viktade frekvensvariansen $K/M-(H/M)^2$. Smalare spektrum är inget krav på att vågen ska samlas i rummet. I R kan K ändras även mellan händelser, så dessa monotonicitetsbevis gäller inte där.

## 5. Vad betyder nästan tvådelad?

Eftersom $6I-L=3I+B$ gäller för varje oviktad kubisk graf

$$
6-\lambda_{\max}=\min_{\|v\|=1}\sum_{\{i,j\}\in E}|v_i+v_j|^2.
$$

Likhet med noll tvingar $v_i=-v_j$ längs varje länk. På en sammanhängande graf är detta möjligt med en icke-nollvektor exakt när den är tvådelad. Ett litet värde tillåter ojämna amplituder. Därför mäter vi deltagandeandel, antal länkar mellan olika tecken, projektion av det faktiska z och exakt tvådelning separat. En tvådelad graf tillåter endast länkar mellan sina delar. Den är inte samma struktur som dubbelgrafen från 25Z, där två kopior hade varsin intern geometri och förbands av tvärlänkar.

## 6. Vad kostar valet i information?

Skriv $\Delta=H_2-H_1$ för två tillåtna grafer vid samma fält. Med reella koordinater är hastigheterna $X_k=J\nabla H_k$ för samma konstanta antisymmetriska J. Då gäller

$$
\nabla\Delta\cdot(X_2-X_1)=\nabla\Delta\cdot J\nabla\Delta=0.
$$

Vid en transversal passage är normalhastigheten alltså lika på båda sidor. Det räcker inte att grafen råkar ge samma energi. Den här identiteten förklarar varför vågen verkligen kan fortsätta genom gränsen utan ett påtvingat fälthopp.

Med U eller D0 byter båda inkommande grafvalen plats vid en enkel passage. På reguljära ändliga följder av åtskilda passager vänder tidsomkastning och komplexkonjugering hela händelseordningen. Mellan passagerna är flödet Hamiltonskt. Vid en passage bevaras volymflödet därför att de två normalhastigheterna är lika. På delar där förloppet är entydigt och omvändbart är det alltså ingen mekanism som pressar ihop hela tillståndsvolymen. Vi förutsätter inte ett globalt regularitetsresultat för alla tänkbara starter.

Däremot kan D+, K+ eller ett strikt lokalt triangelval skicka två inkommande grafer till samma utgående graf. Den sämre väljs bort från ena hållet, från det andra behålls den bättre. Detta är möjligt trots exakt bevarad H. En omvändning skulle behöva ytterligare information om vilken historia som inträffade. Energibevarande innebär här varken logisk reversibilitet eller en fullständig termodynamisk modell.

Vid simultana konkurrerande byten och vid en eventuell ansamling av oändligt många händelser behövs en mer fullständig teori. Vi hävdar inte en unik global lösning i de fallen. [Numerikkontrollerna](27-reproduce.md) skiljer dem från vanliga isolerade byten.


## 7. Samma identitet när antalet grannar varierar

Efter [27N](27-degree.md) kan vi förklara vad normaliseringen återställer. Låt $d_i$ vara grad, $D=\operatorname{diag}(d_i)$, $W=\sqrt{3}D^{-1/2}$ och $y=Wz$. Sätt $B'=WBW$ och $L'=W(D-B)W=3I-B'$. I den här lagen är det fortfarande z som har norm M. Vågen uppfyller $i\dot z=L'z$. Energin är länksumman av $|y_i-y_j|^2$. Nollmoden är $W^{-1}\mathbf1$ så den bevarade fältsumman är $\sum_i z_i\sqrt{d_i/3}$. Nollpassagen blir en vanlig skalärprodukt mellan skillnader av **y**. Även jämförelsen av $K=\|L'z\|^2$ kräver bara fyra ändrade termer.

Utveckla spridningen av grannarnas y-värden på samma sätt som för tre grannar. Då blir

$$
\begin{aligned}
V'&=\sum_i\frac3{d_i}\sum_{\{j,k\}\subset N(i)}|y_j-y_k|^2\\
&=3\sum_j d_j |y_j|^2-\|B'z\|^2
=9M-\|B'z\|^2=6H-K.
\end{aligned}
$$

På varje nod är nu diagonalen i L′ exakt tre. Spektrumet ligger i intervallet 0–6, och byten som ökar K gör precis denna grannspridning mindre. Med vanliga enhetsvikter och varierande grader blir diagonalen i stället olika från nod till nod. En hög frekvens kan då bero på en lokal ansamling av noder med hög grad. [Mätningarna N och P](27-measurements.md) jämför lagarna. Identiteten förklarar vad valet gynnar. Den tvingar inte fram ett visst antal rätt klassificerade länkar.

## 8. Varför ett halvt tidssteg säger något om grannskapet

Det här är en härledning i efterhand till [försök M](27-long.md). Vi kan ge en exakt gräns för felet på en fryst graf. På en kubisk graf är $A=B/3$ operatorn som ger medelvärdet av varje nods tre grannar. Sätt $u=\exp(-i\tau L)z$ och definiera

$$
E(\tau)=\frac13\sum_i\sum_{j\sim i}|u_i-z_j|^2.
$$

Båda riktningarna räknas. Detta är summan av parpoängen i M över de verkliga länkarna, delad med tre. I denna härledning använder vi grafen vid den **första** bilden. M bedömer avläsningen mot den **andra** bildens graf, som kan ha ändrats. Lägg till och dra ifrån grannmedelvärdet i varje term. Korstermerna tar ut varandra och vi får

$$
E(\tau)=V/9+\|u-Az\|^2.
$$

Vid $\tau_*=\pi/6$ gäller följande gränser för alla z på varje fast kubisk graf.

$$
\boxed{V/9\ \le E(\pi/6)\ \le 2V/9.}
$$

**Bevis.** I en egenmod med egenvärde $\lambda$ till L har A egenvärde $x=1-\lambda/3$ mellan −1 och 1. Det kvadrerade felet mellan vågens fasfaktor och x är

$$
|\exp(-i\pi\lambda/6)-x|^2
=1+x^2-2x\sin(\pi x/2)\le 1-x^2.
$$

Sinus ligger över sin korda i första kvadranten och är udda. Summera med vikterna från z. Högerledets summa blir $M-\|Az\|^2=V/9$. Den undre gränsen följer direkt av uppdelningen.

Det exakta tidsavståndet är cirka 0,524. Den förutbestämda mätningen använder 0,5 även efter denna analys. För en fryst graf ger triangelolikheten

$$
|\sqrt{E(0.5)}-\sqrt{E(\pi/6)}|\le(\pi/6-0.5)\sqrt K.
$$

För en graf som byter länkar kan skillnaden mellan levande och fryst våg vid slutet av intervallet tillkomma på höger sida. [lagcheck.py](../experiments/elastic/lagcheck.py) mäter den skillnaden utan att justera något tidsintervall. En liten sammanlagd avvikelse för grannpar begränsar inte hur många andra par som kan få lika låg poäng. Därför kräver vi också faktisk precision när enskilda länkar ska identifieras.

En motsvarande sats för den normaliserade lagen fås med $A=B'/3$, $V'$ och $E=\frac13\sum_i\sum_{j\sim i}|(Wu)_i-y_j|^2$. Grannmedelvärdet av y på nod i är då $(WAz)_i$. Samma bevis gäller eftersom $d_i W_{ii}^2/3=1$.