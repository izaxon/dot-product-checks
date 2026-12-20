# 25U · Vad kan vi bevisa om möten och energi?

[Resultat](25u-result.md) · [Lägesbild](25u-status.md) · [Grundhypotes](foundation.md)

## 1. Vad betyder de 124 reglerna?

Sökningen i [train.py](../experiments/blind/train.py) använder bara de fyra steg där en puls övergår från 210 till 021. En bit kan föreslås från en testad lokal omgivning eller dess spegelbild. För vart och ett av de fyra stegen sparas en konjunktion av bitkrav som tillåter steget. I alla lägen med en ensam puls där samma ändring är förbjuden måste minst en läst bit avvika. Därför räcker det att pröva alla delmängder av läspositioner i ordning efter storlek. Vid första storleken som fungerar sparas alla lösningar.

Vi väljer ett sådant kortaste villkor per steg. Villkoren behöver inte vara kortast tillsammans om man tillåter en annan arkitektur. Samma spegelsymmetriska funktion kan uppstå i flera radier. Alla kombinationer jämförs på de $4^9=262\,144$ möjliga lokala orden. Utfallen är vilka av mittplatsens två bitar som får inverteras. Av 284 kombinationer återstår 124 funktioner. En oberoende implementering i [crosscheck.cjs](../experiments/blind/crosscheck.cjs) skiljer dem alla åt. Inget frekvensmått över dessa regler är en sannolikhet över alla tänkbara fysikmodeller.

## 2. Ett möte har en exakt fyrastegsgräns

Formerna 2112 och 1221 skiljer sig på fyra ytterbitar. För att hinna på fyra steg måste varje byte rätta en av dessa fyra bitar. Varje annat val gör målet ouppnåeligt inom gränsen. För varje ordning multipliceras de betingade sannolikheterna för nästa val. Om ett läge har $k$ tillåtna bitar har varje bit sannolikhet $1/k$. Vi summerar över lyckade ordningar. [JavaScript](../experiments/blind/test.cjs) går genom trädet och [Python](../experiments/blind/audit.py) provar alla 24 permutationer med exakta bråk.

Om någon tillåten fortsättning misslyckas är vändningen inte garanterad. Detta kan avgöras fullständigt för alla regler även om sökningen efter längre förlopp når sitt tak. Ingen regel ger garanti. Det utesluter det exakta 25T-kravet i denna klass. Det utesluter inte andra rytmer eller längre vägar till en vändning.

## 3. Varför blir det en puls kvar med sannolikhet ett?

Detta är ett efterprov av reglerna 12 och 19. Starta på en ring med $n$ platser, sätt $g=\lfloor(n-4)/2\rfloor$ tomma platser mellan de två korta grenarna och resten bakom pulserna. I [follow.py](../experiments/blind/follow.py) identifieras rotationer men spegelbilder behålls. En ensam puls bildar då en sluten cykel om fyra lägen per färdriktning. Varje steg har ett enda möjligt val.

[För varje testad storlek](../experiments/blind/sizes.csv) kan varje nåbart läge nå en av de två cyklerna. Vi kontrollerar detta genom att följa samtliga kanter baklänges från cyklerna. Anta att den längsta av de kortaste vägarna har längd $L$. Det finns högst $2n$ tillåtna ändringar i varje läge. Med likformiga val är sannolikheten att nå en ensam puls inom nästa block om $L$ steg minst $(2n)^{-L}$, oavsett vilket läge blocket börjar i. Sannolikheten att inte nå dit när antalet block växer går därför mot noll.

Det finns samtidigt cykler som kan följas för evigt om någon styr ordningen. De har utgångar, och vid upprepad likformig slump väljs till slut en utgång med sannolikhet ett. Satsen ger ingen kort tidsgräns. Spegling av startläget byter färdriktning men behåller alla valsannolikheter. Därför får den kvarvarande pulsen vardera riktningen med sannolikhet 1/2.

## 4. De fyra utfallen för regel 25

I [outcomes.py](../experiments/blind/outcomes.py) startar vi från 0000210000120000. Regelns båda ensamma pulscykler, helt släckta sidogrenar samt två intilliggande långa grenar är slutklasser. För varje övrigt läge $s$ och varje slutklass $j$ gäller

$$k_s p_j(s) = \sum_{e\text{ tillåten i }s}p_j(e(s)).$$

Varje utgående bit räknas, även om två val leder till samma roterade läge. Vi sätter värdet till ett i den aktuella slutklassen och noll i övriga. De 128 återstående ekvationerna löses med exakt bråkräkning. Systemet har full rang och sannolikheterna summerar till ett. Direkt framåträkning av sannolikhetsmassan utan rotationsreduktion gav samma värden inom $10^{-10}$. [Exakta värden och exempel](../experiments/blind/outcomes.json).

## 5. Hinder för lokal energi

**Sats för hela den frysta klassen.** Låt ringlängden vara minst nio. Anta att en energi beror på sidobitarna genom en godtycklig reell funktion av tre intilliggande platser, samma funktion överallt, summerad runt ringen.

$$H(s)=\sum_i h(s_{i-1},s_i,s_{i+1}).$$

Om varje tillåtet bitbyte i varje konfiguration ska bevara H, är H oberoende av konfigurationen för var och en av de 124 reglerna. Energin får här vara riktningsberoende. Påståendet omfattar också summor av enplats- och tvåplatstermer.

**Beräkningsbevis.** Det finns 64 okända värden på h. En ändring i mitten påverkar precis tre termer, vilkas differenser bestäms av fem platser. Ett femplatsord får en ekvation per bit som kan ändras i någon utvidgning till nio platser. Då läggs tre nya trippelvärden till och tre gamla dras bort. För att avgöra om en sådan utvidgning finns kan [energy.py](../experiments/blind/energy.py) släppa testbitar utanför de fem platserna i varje enskilt villkor. Minst ett fungerande villkor räcker. Övriga förslag har ingen vetorätt.

[Rangen är minst 48](../experiments/blind/energy.csv) för varje regel. Eliminering modulo 101 hittar 48 oberoende rader. Motsvarande heltalsminor är alltså skild från noll även över de reella talen. Samtidigt finns alltid en 16-dimensionell familj av lösningar

$$h(a,b,c)=C+f(a,b)-f(b,c).$$

De 16 värdena i f har en fri gemensam konstant. Om differensen är noll för varje trippel måste f vara konstant eftersom man kan gå från vilket par som helst till vilket annat på två steg. Differenserna ger därför 15 dimensioner. Konstanten C bidrar med en till. Ranggränsen lämnar inget annat utrymme. Vid summering försvinner alla differenser och endast $nC$ återstår.

**Ett hinder även för längre räckvidd.** I [101 av reglerna](../experiments/blind/paths.json) har vi konkreta lokala vägar från två pulser till antingen en puls i valfri riktning eller tom bakgrund. De valda ändringarna ligger inom tolv platser. Fyra tomma platser utanför fönstret räcker för att bädda in vägarna på större ringar. En större främre lucka kan först minskas till fyra platser genom fria steg, eftersom inget valt bitbyte då behöver se den andra pulsen inom radie fyra.

För en translationsinvariant summa av termer med godtycklig fast, ändlig räckvidd kan pulserna därmed börja så långt ifrån varandra att ingen term ser båda. Kalla deras energi över tom bakgrund $E_+$ och $E_-$. Ett möjligt slut utan puls kräver $E_++E_-=0$. Ett möjligt slut med en ensam puls i valfri riktning kräver $E_++E_-=E_+=E_-$. Båda fallen utesluter strikt positiv energi för båda fria pulserna om varje ändring ska bevara energin på alla tillräckligt stora ringar.

Gränserna gäller just detta tillståndsrum, dessa regler och dessa energikrav. De utesluter inte extra energibärande tillstånd, andra lokala regler, andra bevarade storheter eller lagar som bara gäller i en begränsad sektor. De utgör inget motbevis mot H1 som helhet.
