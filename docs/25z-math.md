# 25Y–Z · Vad kopplingarna säger om vågen

[Slutrapport](25z-result.md) · [Försöksplan Y](25xy-protocol.md) · [Försöksplan Z](25z-protocol.md) · [Ursprunglig reduktion](reduction.md)

## 1. Samma lag R i båda försöken

På en fast enkel graf med komplexa nodvärden z sätter vi $s=|z_i-z_j|^2$ på varje länk. Det unika icke-negativa q som uppfyller $q\cosh^2 q=6s$ bestämmer vikten och länkenergin

$$
w(s)=1-\tfrac12\tanh q,\qquad
F(s)=w(s)s+q^2/24.
$$

Funktionen i vänsterledet för q växer strikt från noll. Vid derivering av F försvinner termerna med $dq/ds$ eftersom $q/12=s(1-\tanh^2 q)/2$. Därmed gäller

$$
F'=w,\qquad w'(s)=\frac{-3(1-\tanh^2 q)^2}{1+2q\tanh q}.
$$

Låt $H=\sum_{\{i,j\}}F(s)$ med varje länk räknad en gång. Regeln är

$$
i\dot z_i=A_i=\sum_{j\sim i}w(|z_i-z_j|^2)(z_i-z_j).
$$

Då är $\dot H=2\operatorname{Re}\sum_i\overline{A_i}\dot z_i=0$. Dessutom är $\sum_i\bar z_i A_i=\sum_{\{i,j\}}ws$ reell, så $M=\sum_i|z_i|^2$ bevaras. För ett ändligt nät ger det släta högerledet och den begränsade normen en lösning för all tid. Endast z utvecklas. Vikten beror omedelbart på vågen. Grannlistan och tidsparametern är givna.

## 2. Hur 25Y identifierar nätet

Skriv skillnaden $z_i-z_j$ som en reell kolonn u med två komponenter. För skilda noder är minus derivatan av $A_i$ med avseende på $z_j$ noll utan länk. Med länk är den

$$
B_{ij}=wI+2w'uu^\mathsf{T}.
$$

Vinkelrätt mot u är egenvärdet w större än 1/2. Därmed kan ett exakt block aldrig försvinna på en länk. Den bästa skalära approximationen i Frobeniusnorm är $\operatorname{tr}(B)/2$ gånger enhetsmatrisen. När u är noll räcker en skalär exakt. Annars kan man skilja de två riktningarna åt. Det handlar om fältets två komponenter, inte två rumsdimensioner.

[Sonden](../experiments/bridgefield/probes.py) använder återställningar och centrala differenser med steg $10^{-6}$ på båda komponenterna vid varje nod. Vi klassar block över 0,1 i Frobeniusnorm som länkar. För ett separat slumpfält $\delta$ av norm $10^{-5}$ jämför vi $\sum_j B_{ij}(\delta_i-\delta_j)$ med $(A_i(z+\delta)-A_i(z-\delta))/2$. Avstånden är minsta antal hopp i den återfunna grafen. Vi behöver tillgång till alla noder och det komplexa momentana svaret.

## 3. Varför en störning växer på vissa nät

I 25Z förenas två kopior av en basgraf med en tvärlänk per motsvarande nodpar. Starten är $(u,-u)$. Att byta kopior och invertera båda tecknen lämnar lagen oförändrad. Entydighet bevarar därför denna symmetri exakt. I delrummet gäller

$$
i\dot u_i=\sum_{j\sim i}w(|u_i-u_j|^2)(u_i-u_j)+2w(4|u_i|^2)u_i,
\quad H=2\sum_{\{i,j\}\ \mathrm{bas}}F(|u_i-u_j|^2)+\sum_i F(4|u_i|^2).
$$

Med 32 basnoder, $a=1/8$, $s_0=4a^2=1/16$, $w_0=w(s_0)$ är $u_i=a\exp(-2iw_0t)$ en exakt lösning med M = 1. Sätt $u_i=a(1+x_i+iy_i)\exp(-2iw_0t)$. I första ordningen ger baslänkarna den oviktade graf-Laplacianen L eftersom $w(0)=1$. Tvärtermen utöver rotationen blir $4s_0w'(s_0)x$. För varje egenmod med egenvärde $\lambda$ fås

$$
\dot x=\lambda y,\qquad \dot y=(c-\lambda)x,\qquad
c=-4s_0w'(s_0)\simeq 0.493797584.
$$

Det finns en exponentiellt växande linjär mod precis när $0<\lambda_2<c$ på en sammanhängande basgraf. Spektralgapet $\lambda_2$ är det lägsta positiva egenvärdet av den **onormaliserade** L. Stör vi fasen i en normerad egenvektor med amplitud $\epsilon$, är den linjära realprojektionen dividerad med $\epsilon$ lika med $\lambda\sinh(rt)/r$, där $r^2=\lambda(c-\lambda)$. Det ger sinus för imaginärt r och $\lambda t$ för r = 0. Detta är ett lokalt tillväxttest. Det anger varken hur mycket som senare samlas eller hur länge.

## 4. En spärr för alla tider

**Sats för angivna starter.** På de 16 sparade basgraferna med grad fyra eller sex, med exakt motfas och startvinklarna i [kontrollprogrammet](../experiments/spectralgap/certificate.py), är andelen av M på vilka sju tvärpar som helst alltid mindre än 31 procent. Valet av sju får ändras med tiden.

**Bevis.** Sätt $m=\frac1{32}\sum_i u_i$, $D=\sum_i |u_i-m|^2$, $b=1/256$ och $H_*=32F(s_0)$. Normen ger $|m|^2=a^2-D/32$. På nivån D = b gäller $|u_i|\le a+\sqrt b=3/16$ och $|u_i-u_j|^2\le 2b$. Eftersom $\tanh q\le q\le 6s$ och $F(s)\ge w(s)s$ kostar baslänkarna tillsammans minst

$$
2(1-6b)\sum_{\{i,j\}\ \mathrm{bas}}|u_i-u_j|^2
\ge 2(1-6b)\lambda_2 b.
$$

Tvärlänkarnas totala förlust jämfört med $H_*$ är summan av följande G för $r=|u_i|$, eftersom $\sum_i(r_i^2-a^2)=0$.

$$
G(r)=F(s_0)+4w_0(r^2-a^2)-F(4r^2).
$$

Vi har $G(a)=G'(a)=0$. Med $y=\tanh q$, $q=24r^2(1-y^2)$ och $y_0=y(a)$ fås

$$
G''(r)/2=2(y-y_0)+\frac{4q(1-y^2)}{1+2qy}.
$$

Nedan verifieras $G(r)\le 1.22(r-a)^2$ på hela intervallet $[0,3/16]$. Triangelolikheten ger $\sum_i r_i\ge32|m|$, så

$$
\sum_i(r_i-a)^2\le64a(a-|m|)=\frac{2a}{a+|m|}D\le\frac{500}{499}b
$$

på nivån b, där $|m|/a=\sqrt{1-2b}>249/250$. Varje passage måste därmed uppfylla

$$
H-H_*\ge \left[2(1-6b)\lambda_2-1.22\frac{500}{499}\right]b.
$$

För starten $u_i=a\exp(i\theta_i)$ gäller enligt kordans längd och $F(s)\le s$

$$
D(0)\le a^2\sum_i\theta_i^2,\qquad
H(0)-H_*\le 2a^2\sum_{\{i,j\}\ \mathrm{bas}}(\theta_i-\theta_j)^2.
$$

För var och en av de 16 starterna är första övre gränsen under b och andra under energikravet. Minsta marginal i energi över alla åtta fall per grad är större än 0,000113 för grad fyra respektive 0,001927 för grad sex. Kontinuitet och energibevarande hindrar därför D från att nå b. För varje mängd S av sju basnoder ger triangelolikheten för vektorn på S

$$
2\sum_{i\in S}|u_i|^2\le 2(\sqrt7\,|m|+\sqrt D)^2
<2(\sqrt7/8+1/16)^2<0.31.
$$

### Hur gränserna kontrollerades

[Programmet](../experiments/spectralgap/certificate.py) använder heltal och rationella tal för avgörande jämförelser. Startvinklarna är exakt de tal i binär dubbelprecision som genereras av programmet, tolkade som vinklar i radianer. Kvantifieringen gäller dessa vinklar och den kontinuerliga ekvationen. [Tabellen](../experiments/spectralgap/certificate.csv) visar avrundad utdata.

- För grafen testas positiv definithet av $40L-tI+2J$ genom alla ledande huvudminorer med heltalseliminering, där J är matrisen av ettor. På konstantmoden blir egenvärdet $64-t$. På det ortogonala komplementet får vi $\lambda_2>t/40$. Vi prövar t = 40 och 29. En miss ger ingen slutsats.
- För G används Taylors integralrest. Kvoten $G(r)/(r-a)^2$ är medelvärdet av $G''(a+v(r-a))/2$ med vikten $2(1-v)$ på $0\le v\le1$. Dela v i 256 intervall. På intervall j, räknat från ett, ligger argumentet mellan noll och $a+j/4096$. Använd största övre gränsen för andraderivatan delad med två på detta större område, multiplicerad med den exakt integrerade vikten. Summan är mindre än 1,207807 och därmed under 1,22.
- För varje radieintervall av bredd 1/4096 innesluts y med monotonicitet och ändpunktsgränser. Flyttal föreslår gränser. De godtas endast om de klarar den rationella jämförelsen av $1+y$ med $(1-y)\exp(48r^2(1-y^2))$. För exponent x i [0,2) räcker serien till grad 18 med resten högst $x^{19}/(19!(1-x/20))$. Dessa intervall ger övre gränser i täljaren och undre i nämnaren i uttrycket för $G''/2$.

Den första, grövre flyttalskontrollen i [test.py](../experiments/spectralgap/test.py) klarade nio fall. Den skarpare uppskattningen ovan tillkom efteråt. Ingen numerisk tidsserie används i beviset. Varken spärren eller den linjära beräkningen förutsätter att symmetrin skulle vara stabil mot störningar utanför delrummet.
