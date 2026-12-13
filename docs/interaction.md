# Kan två vågpaket påverka varandra genom nätet?

Ja, i den här modellen. Två vågor får ändra samma förbindelser utan att deras amplituder blandas. När de börjar tio platser från varandra minskar avståndet mellan deras centrum till 6,63 efter 20 tidsenheter. Med var sitt nät ligger centrum kvar tio platser från varandra.

## Två sätt att ställa frågan

För att kunna följa varje paket valde jag först två urskiljbara vågfält A och B. Varje fält påverkar samma lokala kantvariabler. De kan inte interferera. Det är en utvidgning av [försök 13](particles.md) som isolerar en möjlig mekanism. Därefter testade jag den ursprungliga modellen med ett enda fält och två paket som bildats spontant.

I den första modellen läser varje våg bara sitt eget tillstånd och kantvikterna w. På varje kant e gäller

```
i ψ′ₐ = Dᵀ diag(w) D ψₐ                 a = A eller B
wₑ = 1 − ½ tanh(qₑ)
q′ₑ = 2 pₑ
p′ₑ = 2 [(g/2) sech²(qₑ) sₑ − qₑ]
sₑ = |(Dψₐ)ₑ|² + |(Dψᵦ)ₑ|²
```

D tar skillnaden mellan kantens ändar. A och B har norm ett vardera och g = 12. Det motsvarar total norm i kvadrat ett och g = 24 efter division av båda vågorna med √2. Fälten påverkar varandra genom den gemensamma kantreaktionen. Inga avstånd mellan paket, riktningar mot varandra eller parvisa krafter används i tidsutvecklingen. När vågorna utvecklas oberoende på var sitt identiskt nät har varje fält sin egen uppsättning q och p.

## Försöket med åtskilda paket

Nätet består av två ringar med 96 noder vardera. Varje nodpar tvärs över ringarna är en plats. Vi använder motfas mellan ringarna och den exakta symmetrireduktionen från försök 13. Först löser vi numeriskt för ett ensamt stationärt paket genom att växla mellan jämvikt för kanterna och lägsta egenmod för vågen. Här använder vi formen som startdata. Vi väljer avstånden i förväg och ger inget paket någon inledande rörelse.

I huvudförsöket behåller vi bara de sju starkaste sammanhängande platserna i varje paket, normerar om och nollställer alla kanter. Även vid kortaste testade avståndet finns minst en tom plats mellan paketen. Vid start påverkar de därför inga gemensamma kanter. Efter hand breder vågorna ut sig.

| Startavstånd | Avstånd efter 20 | Första lokala utslag | Förflyttning för A enligt flödet |
|---:|---:|---:|---:|
| 8 | 0,93 | 1,00 | 3,21 |
| 10 | 6,63 | 2,25 | 1,37 |
| 12 | 11,11 | 3,25 | 0,30 |
| 16 | 15,43 | 5,25 | 0,16 |
| 24 | 23,75 | 9,00 | 0,05 |
| 40 | 39,99 | 17,50 | 0,001 |
| 48 | 48,00 | 21,00 | ≈ 0 |

Centrum fås ur vinkeln på Σ Pⱼ exp(2πij/N), omräknad till platser, där Pⱼ är respektive fälts intensitet i nodparet j. Första lokala utslag är första mättiden då summan av absoluta ändringar av A:s intensitet på dess sju ursprungliga platser jämfört med A ensamt når 0,0001. Vi mäter varje kvarts tidsenhet. Det är en tröskeltid, vilket betyder att tabellen inte fastställer en skarp signalhastighet. Vid 48 platser är de två vägarna lika långa. Symmetrin håller då båda centrum stilla trots att vågformerna förändras.

För att kontrollera måttet summerar vi också strömmen 2wⱼ Im(zⱼ* zⱼ₊₁) längs ringen och integrerar den över tid. Här är z den reducerade amplituden. Vid tio platsers startavstånd och tid 20 har vartdera paketets centrum flyttat 1,68 platser inåt. Flödet ger 1,37 och centrum beräknat med P², som lägger större vikt vid kärnan, ger 1,50. Minst 74,9 % av vardera paketet ryms hela tiden fram till dess i ett sjufönster vid mätpunkterna. Tidigt kan kärnan och centrum röra sig åt olika håll. Exempelvis vid tid 10 har centrum flyttat 0,26 platser inåt och kärnan 0,05 utåt.

### Vad förmedlar påverkan?

Det finns ingen term i q′ eller p′ som låter en kant på egen hand föra deformationen vidare till nästa kant. En våg måste nå en förbindelse som den andra vågen påverkar eller har påverkat. När vi i ett separat test bryter båda vägarna runt ringen vid startavstånd åtta blir hela A-fältet identiskt med och utan B på det avskurna nätet. Skillnaden är noll vid varje sparad mätpunkt.

Detta är en lokal växelverkan med minne. Vi har inte visat någon långräckviddig kraft mellan separata kroppar.

## En energiförklaring

Om vågorna hålls stilla och varje kant sätts i jämvikt kan vi räkna ut vad det kostar att dela den. Låt s vara vågens lokala bidrag på en kant. Med p = 0 får vi den minsta kantenergin

```
F(s) = min över q av [(1 − ½ tanh q) s + q²/(2g)]
q = (g/2) s sech² q
F′(s) = 1 − ½ tanh q
F″(s) = −(g/4) sech⁴ q / (1 + 2q tanh q)
```

För g > 0 och s ≥ 0 är den sista raden negativ. Eftersom F(0) = 0 innebär det att

```
F(sₐ + sᵦ) ≤ F(sₐ) + F(sᵦ)
```

**Att dela en kant sänker jämviktsenergin när båda vågorna belastar den.** Olikheten är strikt när båda bidragen är positiva. Med helt skilda kantbidrag är energiskillnaden exakt noll. Resultatet följer av den valda vikten och kantenergin. Det säger inte att ett dynamiskt förlopp alltid minskar avståndet.

Som kontroll behåller vi också ensampaketens små svansar och sätter nätet i jämvikt med deras sammanlagda påverkan. Den ensamma formen ligger då still med en största ändring i intensitet på omkring 1,3 × 10⁻¹². För paret blir den beräknade energiskillnaden jämfört med två separata nät −0,00276 vid avstånd 8, −0,000215 vid 10 och −0,0000142 vid 12. Här överlappar svansarna redan från början. Vid avstånd 10 minskar avståndet på 20 tidsenheter med 0,32 platser, jämfört med 3,37 i huvudförsöket. Startformen och hur nätet förbereds spelar stor roll.

## Vad händer i den ursprungliga modellen?

Jag återvände till alla tre starter från försök 13 som gav två långlivade koncentrationer på 64 platser. Vid t = 300 väljer vi samma par sjufönster som tidigare. Vi ändrar fasen på de sju platserna i A med 0,3 radianer per steg relativt dess mitt. B lämnas orört. Sedan växlar vi roller. Det ger sex riktade test på tre starttillstånd.

Vi beräknar tre kopior av den ursprungliga enfältsmodellen med g = 24.

- **Ostörd.** Ingen fasändring.
- **Uppspelning.** A får fasändringen och kanterna följer exakt den ostörda banan i varje delsteg.
- **Återkoppling.** A får samma fasändring och kanterna reagerar på den förändrade vågen.

Skillnaden mellan de två sista kopiorna isolerar följden av att kantvikterna fick reagera. För att följa just B sparar vi också en passiv kopia av den del av vågen som ursprungligen låg i B:s sju platser. Den utvecklas på respektive näts vikter och har ingen egen påverkan på dem. Uppdelningen är ett analysverktyg. Den ger inte de två vågtopparna någon inneboende identitet.

| Slumpfrö | Centrum vid start | Ändrad andel av B efter 20, A → B | Omvänd riktning |
|---:|---:|---:|---:|
| 204 | 14 och 28 | 40,7 % | 18,0 % |
| 205 | 32 och 48 | 25,2 % | 11,3 % |
| 211 | 34 och 58 | 7,6 % | 8,8 % |

Måttet är det totala variationsavståndet, halva summan av absoluta skillnader mellan den passiva komponentens normerade intensiteter med återkoppling och uppspelning. Det är en omfördelning över hela ringen. Det är inte en energiförlust. Med samma uppspelade vikter blev B-komponenten identisk med den ostörda i alla sex fallen.

Effekten syns även utan denna uppdelning. För frö 204 från plats 14 till 28 ökade den sammanlagda vågintensiteten i det ursprungliga B-fönstret vid tid 310 med 1,622 procentenheter vid uppspelning jämfört med ostörd våg. När kanterna fick reagera försvann 1,348 procentenheter av ökningen. Netto blev bara +0,274 procentenheter. Direkt vågspridning och nätets reaktion kan alltså delvis ta ut varandra.

## Kan fasen vända effekten?

Två urskiljbara vågor ger samma resultat när vi ändrar hela B:s fas. Det följer av att modellen bara summerar kvadrerade skillnader. I ett enda sammanhängande fält finns även en interferensterm. Med samma två åtskilda startformer, avstånd åtta och t = 10 blir andelen av all intensitet på de tre mittersta platserna följande.

| Modell | Samma fas | Ett kvarts varv | Motfas |
|:--|--:|--:|--:|
| Två fält med gemensamt nät | 19,7 % | 19,7 % | 19,7 % |
| Ett fält med dynamiskt nät | 48,2 % | 3,3 % | 1,3 % |
| Ett fält med fast nät | 26,0 % | 13,4 % | 0,8 % |

Vid samma fas i det dynamiska enfältsfallet minskar medelavståndet till mitten med 2,10 platser när vi viktar med P². Vid motfas ökar det med 1,61. Även det fasta nätet uppvisar stora fasskillnader. Därför räcker en ljus eller mörk mittpunkt inte som belägg för attraktion eller repulsion. I båda enfältsfallen använder vi samma totala intensitet som för två fält. För den dynamiska varianten är detta ekvivalent med ett normerat fält med g = 24.

## Kontroller och reproduktion

- I huvudförsöket är energin summan av vågornas kantenergier plus en enda gemensam summa av (q² + p²)/(2g). Vi använder Runge–Kutta av fjärde ordningen. Vid steg 1/192 är energins variation mindre än 2 × 10⁻⁹. När steget halveras från 1/96 till 1/192 ändras den uppmätta centrumförflyttningen som mest med 2,9 × 10⁻⁷ platser fram till tid 25.
- På en dubbelt så stor ring ändras det integrerade flödet vid t = 10 med mindre än 10⁻⁸ för de testade avstånden till och med 24, jämfört vid steg 1/96. I testet av spontana paket skiljer det som mest 0,12 procentenheter i variationsavstånd mellan tidsstegen fram till tid 20.
- Alla mått är dimensionslösa. Huvudförsöket är en serie deterministiska jämförelser. Tre spontana par räcker inte för att säga hur vanlig effekten är. De alternativa startformerna, diagnostiken och tiderna är utforskande val.

Kör följande i projektets rot med Python 3.11, NumPy 2.4.6 och mistune 3. Sidan visar sparade simuleringar. När mätfilerna finns räcker de tre sista kommandona för att kontrollera och bygga om rapporten.

```
$env:OPENBLAS_NUM_THREADS = '1'
foreach ($s in 24,48) {
    python experiments/interaction/pairs.py $s 96
    python experiments/interaction/phase.py $s
    python experiments/interaction/native.py ($s*2)
}
python experiments/interaction/pairs.py 24 192
python experiments/interaction/check.py
python experiments/interaction/build.py
node experiments/interaction/check-report.cjs
```
