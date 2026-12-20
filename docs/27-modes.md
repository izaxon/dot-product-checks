# 27 · När vågen stannar på två noder och när grannar byter plats i snabb takt

[Resultat](27-result.md) · [Länkar och energi](27-math.md) · [Försöksplan F–H](27-followup.md) · [Aktiv kontroll](27-active.md)

Det här är två olika mekanismer. Den första är en exakt lösning där grafen står still. Den andra är ett lokalt förlopp med täta byten i S. Vi såg båda möjligheterna under arbetet med att skilja lokal ordning från rumslig transport.

## 27H · Klassificering av exakt stöd på två noder

Anta en sammanhängande enkel graf med tre grannar per nod och fler än sex noder. Betrakta R, som har länkfunktionen $w(s)=1-\tfrac12\tanh q$ och $q\cosh^2 q=6s$. D med $w=1$ är ett enklare specialfall av argumentet.

**Sats.** En lösning på en fast graf med exakt två ständigt icke-noll amplituder u och v under ett öppet tidsintervall finns precis när u och v har samma grannar utanför paret. Amplituderna måste då vara varandras negativa. Alla kostnadsskillnader för grafbyten är konstanta på den lösningen. Den består därför också i de prövade modellerna med byten vid transversala nollpassager.

**Nödvändighet.** En yttre granne som bara ser den ena av de två får en icke-noll derivata eftersom $w>0$. Varje yttre granne måste alltså se båda. För att dess två bidrag ska ta ut varandra krävs

$$
w(|z_u|^2)z_u+w(|z_v|^2)z_v=0.
$$

Funktionen $r\mapsto r w(r^2)$ är strikt växande. Med $y=\tanh q$ och $s=r^2$ är derivatan

$$
w+2s w'=1-\frac y2-\frac{q(1-y^2)}{1+2qy}>0.
$$

Det följer av $1-y/2>1/2$ och $q/\cosh^2 q\le q/(1+q^2)\le1/2$. Lika stora bidrag kräver då lika belopp och motsatta tecken.

**Tillräcklighet.** Sätt $z_u=Ae^{-i\omega t}$ och $z_v=-z_u$ samt noll på övriga noder. Yttre grannar får noll derivata. Med $r=|A|$ är frekvensen

$$
\omega =
\begin{cases}
2w(r^2)+2w(4r^2),&u\sim v,\\
3w(r^2),&u\not\sim v .
\end{cases}
$$

Det andra fallet har tre gemensamma grannar. I det första har paret två, och grafen innehåller två trianglar med gemensam länk. Alla fältskillnader i en enda sådan lösning har konstant belopp. Start med endast en icke-noll nod är aldrig en exakt lösning på det här nätet.

**Flera par.** Distinkta intilliggande par av detta slag kan inte dela en ändpunkt i en sammanhängande kubisk graf med fler än fyra noder. Det skulle ge en isolerad grupp av fyra ömsesidigt kopplade noder. Deras yttre grannar kan inte heller delas eftersom det skulle kräva minst fyra länkar på en nod. Avståndet mellan aktiva noder i skilda sådana par är minst tre. Därför kan man sätta olika amplituder på paren och låta vart och ett rotera med sin egen frekvens. Alla gamla och föreslagna länkar berör avstånd högst två. Deras energier är fortfarande konstanta. Det ger flera exakt lokaliserade, men här helt frikopplade, lösningar. Det visar möjligheten att lagra flera signaler. Det ger ingen kraft mellan dem.

### En sond utan angiven motfas

På en fryst graf i den linjära gränsen är $(e_u-e_v)/\sqrt2$ en normerad egenvektor till L med egenvärde fyra för intilliggande noder. En enhetspuls på u har kvadrerad projektion ½ på denna mod. Den projektionen bevaras i belopp, så minst hälften av intensiteten finns alltid i paret. För lång tidsmedelretur till just källan gäller dessutom

$$
\lim_{T\to\infty}\frac1T\int_0^T |(\exp(-itL))_{uu}|^2\,dt
=\sum_{\lambda}|(P_\lambda)_{uu}|^2\ge\tfrac14.
$$

Här är $P_\lambda$ hela egenprojektionen för ett distinkt egenvärde. Olikfrekventa termer medelvärdesbildas till noll. Bidraget från egenvärde fyra räcker för gränsen. För m separata intilliggande par blir den genomsnittliga returen över alla n sändare minst $m/(2n)$. Denna linjära slutsats gäller inte utan vidare för starka signaler med R eller för rörliga länkar. [Mätningarna](../experiments/elastic/active.csv) visar varför det förbehållet behövs.

### Villkorlig förklaring till långa avstånd

I en kubisk graf utgör två trianglar med gemensam länk ett fyrnodsblock med exakt två utgående länkar, om inte hela komponenten är $K_4$. Skulle hela nätet vara täckt av sådana separata block ger kontraktion en sammanhängande tvåreguljär multigraf. För minst tre block är den en cykel. Avstånden skulle då växa linjärt med antalet block. Vi uppnådde inte den täckningen i de stora proven. Ett lokalt triangelvillkor är en betydande geometrisk förhandsinformation även när ingen global ring matas in.

## 27F · Varför fyra byten kan upprepas mycket snabbt

Begränsa nu uppmärksamheten till sex skilda noder med mittlänken bc. Efter ett byte sitter a och x på b, d och y på c. Två möjliga byten är a mot d och x mot y. Uttrycken nedan beskriver denna lokala sekvens så länge båda bytena förblir tillåtna och ingen annan händelse stör. Övriga länkar fortsätter att påverka vågen.

Sätt $p=z_b-z_c$, $m=(z_b+z_c)/2$ och

$$
g_j=w(|z_j-m|^2)(z_j-m),\qquad X=g_a-g_d,\quad Y=g_x-g_y.
$$

Kalla energiskillnaderna för de två bytena $r$ respektive $s$. Taylorutveckling i p kring b = c ger

$$
r=2\operatorname{Re}(\bar X p)+O(|p|^3),\quad
s=2\operatorname{Re}(\bar Y p)+O(|p|^3),\quad
\dot p=i(X+Y)+O(|p|).
$$

De jämna termerna i r och s försvinner eftersom skillnaderna byter tecken när b och c byter värde. Eftersom alla fältderivator är begränsade blir

$$
\dot r=-2\operatorname{Im}(\bar X Y)+O(|p|),\qquad
\dot s=+2\operatorname{Im}(\bar X Y)+O(|p|).
$$

I S växlar ett par bara när dess energiskillnad är på väg ned genom noll. När a och d byts byter X tecken, medan Y är oförändrat i själva bytet. Därför byter de två lutningarna i ledande ordning roll. När p är liten, de två riktningarna inte är parallella och s är positiv med negativ lutning efter bytet, förutsäger vi

$$
\Delta t\simeq \frac{-s}{2\operatorname{Im}(\bar X Y)}.
$$

Om lutningens belopp är avgränsat från noll är tidsfelet lokalt $O(|p|^2)$ för en sådan ostörd passage. Det är en approximation, inte en kvantiserad period. De fyra bytena för tillbaka **grafen** lokalt, medan fältet fortsätter utvecklas.

| Noder | Frö | Första händelse i sparad följd | Sista sparade | Medeltid, sista åtta intervallen | Största relativa prognosfel, sista 99 |
|---|---|---:|---:|---:|---:|
| 128 | 270014 | 9 746 | 18 000 | 7,40 × 10⁻⁸ | 1,35 × 10⁻⁷ |
| 256 | 270011 | 17 731 | 18 000 | 3,80 × 10⁻⁶ | 1,07 × 10⁻⁵ |

Felen i tabellen är avrundade uppåt. Vi valde två täta följder efter att vi sett dem. [En separat integrering](../experiments/elastic/cycles.py) startad vid den nionde sista sparade händelsen fick samma åtta följande byten med högst $1,27\cdot10^{-13}$ i absolut tidsavvikelse. Vi bekräftar därmed den korta mekanismen från en given ögonblicksbild. Vi gör inget anspråk på samma exakta starttid för följden om vi integrerar om hela den känsliga förhistorien. I 32 nya starter med 64 noder till tid 12 gav fem minst 100 på varandra följande växlingar av de två paren enligt detta efterhandsmått. Den längsta följden var 1 109 byten.

[Prognoser](../experiments/elastic/cycles.csv) · [Omstarter](../experiments/elastic/restart.csv) · [Nya frön](../experiments/elastic/fresh.csv)

Täta passager kan inträffa utan att fältet självt ändras mycket mellan dem. Mätningen visar inte oändligt många händelser under ändlig tid och utesluter det heller inte för allmänna starter. Hela försöket använder en given kontinuerlig tid.
