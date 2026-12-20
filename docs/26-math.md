# 26A och 26F · Vad R kan förändra

[Resultat](26-result.md) · [Lagen R och energin](25z-math.md) · [Grundhypotes](foundation.md)

Vi håller isär två frågor. Kan vågen samla sin intensitet på några få platser? Kan den också skapa de grannskap där den ska färdas? Här följer två begränsningar som gäller oavsett hur länge man kör.

## En våg kan förstärka befintliga skillnader i koppling

Fältet består av ett komplext tal per nod. I alla försök utvecklas det med samma regel

$$
i\dot z_i=\sum_{j\sim i}w_{ij}(z_i-z_j),\qquad
w_{ij}=1-\tfrac12\tanh q_{ij},\qquad
q_{ij}\cosh^2 q_{ij}=6|z_i-z_j|^2,\quad q_{ij}\ge 0.
$$

Den tomma grafen ger $\dot z=0$. Om alla noder har exakt samma värde är också varje skillnad noll. I båda fallen stannar lösningen där den startar. För alla ändliga fält gäller

$$
\tfrac12<w_{ij}\le 1
$$

på varje befintlig länk. En frånvarande länk förekommer aldrig i summan. R kan ge olika styrkor men kan varken skapa eller släcka en direkt koppling.

**På en fullständig graf med 32 noder** kan vilken grupp som helst av sju av de 31 grannarna som mest bära en andel mindre än $7/(7+24/2)=7/19$ av en nods totala länkstyrka. Det följer genom att ge de sju största vikterna högst ett vardera och de övriga mer än en halv. Även om man väljer om gruppen vid varje tidpunkt blir det mindre än 37 procent. I allmänhet är gränsen $2k/(n-1+k)$ för k av n − 1 grannar med $0<k<n-1$. Detta gäller vikter. Den faktiska strömmen kan vara liten, stor eller byta tecken beroende på faser och amplituder.

### Konsekvens för hur vi mäter rum

Om en länk ges längden $1/w_{ij}$ och $d_t$ är minsta totala längd vid ögonblicket t, så gäller för olika noder i samma komponent

$$
d_{\rm hopp}(i,j)\le d_t(i,j)<2d_{\rm hopp}(i,j).
$$

Varje väg kostar minst ett per hopp. Den kortaste vägen i antal hopp kostar mindre än två per hopp. Därmed är varje ursprunglig granne också närmare än varje icke-granne. En boll med radie r i den nya metriken innehåller hoppbollen med radie r/2 och ryms i hoppbollen med radie r. Om en oändlig graf har en väldefinierad tillväxtexponent $\lim_{r\to\infty}\log |B(r)|/\log r$, förblir den därför densamma i denna metrik. En observerad skalförändring på ett ändligt nät räcker inte för att visa ändrad asymptotisk dimension.

För den momentana viktade Laplacianen gäller dessutom för varje testfält v

$$
\tfrac12\sum_{\{i,j\}} |v_i-v_j|^2
\le v^*L_w v\le\sum_{\{i,j\}} |v_i-v_j|^2 .
$$

Det är en direkt jämförelse av länkarnas bidrag. Det är ingen utsaga om en signals exakta ankomsttid. Små störningar av ett levande fält ser också derivatan av vikten, som i [25Y](25z-math.md). Vi har inte uteslutit alla tänkbara sätt att definiera ett effektivt rum.

## När är halva intensiteten omöjlig?

Utöver norm $M=\sum_i|z_i|^2$ och energi bevaras den **komplexa fältsumman** $S=\sum_i z_i$. Vid summering av högerledet tar de två bidragen från varje oriktad länk ut varandra eftersom $w_{ij}=w_{ji}$. Definiera för $M>0$

$$
c=\frac{|S|}{\sqrt{nM}},\qquad \rho=\frac{k}{n},\qquad
p=\frac{\sum_{i\in A}|z_i|^2}{M}
$$

där A är en mängd av k noder. Talet c ligger mellan noll och ett. Det anger hur stor del av fältets norm som ligger i den enhetliga riktningen, mätt som amplitud.

**Sats.** Om $c>\sqrt\rho$ gäller för alla tider och alla val av A

$$
p\le \left(\sqrt\rho\,c+\sqrt{1-\rho}\sqrt{1-c^2}\right)^2.
$$

Annars ger detta argument endast $p\le1$.

**Bevis.** Använd triangelolikheten på summorna över A och dess komplement. Cauchy–Schwarz på respektive grupp ger

$$
c\le\sqrt{\rho p}+\sqrt{(1-\rho)(1-p)}.
$$

Sätt $\sqrt p=\cos u$, $\sqrt\rho=\cos v$ och $c=\cos b$ med vinklar i första kvadranten. Högerledet blir $\cos(u-v)$. Då är $|u-v|\le b$, alltså $u\ge\max(0,v-b)$. När $c>\sqrt\rho$ är $v>b$. Kvadrera $\cos(v-b)$ för att få den angivna gränsen. Den är skarp för dessa två bevarade storheter genom att välja en gemensam fas och konstanta amplituder inom respektive grupp som ger likhet. Det innebär inte att R måste kunna nå ett sådant tillstånd från en viss start.

**Exempel utan parstruktur.** Ge alla noder lika startintensitet och välj deras faser oberoende inom ±15° från en gemensam riktning. Projektionen på den riktningen ger $c\ge\cos(15^\circ)$. För 7 av 32 platser eller 14 av 64 blir andelen därmed högst cirka 0,46312968. Även en rörlig mängd av dessa platser ligger alltid under 46,32 procent. Här täcker beviset alla tillåtna fasval utan stickprov. För helt fria slumpfaser kan c vara litet. Då förklarar satsen inte de uteblivna långlivade träffarna. På dubbelgrafen med perfekt motfas är c exakt noll.

Det här är en följd av norm och symmetriskt utbyte. Den gäller även för andra lagar med samma två bevarade storheter. En liten fasstörning av ett nästan enhetligt fält och en liten fasstörning av två motsatta kopior är alltså matematiskt mycket olika starter.
