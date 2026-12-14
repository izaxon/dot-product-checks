# Vart tar energin vägen?

Två vågpaket börjar röra sig åt höger. Ändå börjar energins centrum röra sig åt vänster i det ena försöket och åt höger i det andra. Vi kan förutsäga när det händer utifrån nätets styvhet och hur fasen är fördelad i vågen.

## Två släpp med samma energi

I [försök 17](free-fall.md) fick vi olika startacceleration för två vågpaket med samma intensitet, energi och starthastighet. Här följer vi även energin i nätet. Skulle det få skillnaden att försvinna?

Vi lägger ett paket i taget på samma plats. Amplitudens belopp är produkten av profilen (1, 3, 4, 3, 1)/6 längs två axlar. I paket A byter vi tecken på de yttersta kolumnerna och i B på de yttersta raderna. Det motsvarar ett kvarts varvs vridning av fasmönstret. I båda fallen är alla strömmar noll vid start. Nätet är dynamiskt även när styvheten K mellan angränsande tvärlänkar är noll.

Vi mäter startacceleration delad med fältstyrkan F = 0,015. Ett negativt tal betyder att centrum börjar röra sig åt vänster. Varje kolumnpar gäller A respektive B.

| K | Vågen A | Vågen B | All energi A | All energi B | Överskott A | Överskott B |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1,000 | 1,667 | 0,683 | 1,617 | 0,683 | 1,617 |
| 1 | 1,000 | 1,667 | −0,513 | +0,414 | −0,517 | +0,417 |
| 4 | 1,000 | 1,667 | −4,009 | −3,100 | −4,117 | −3,184 |

**Vid K = 1 går energin åt olika håll.** Vid tiden 1 har vågornas centrum flyttats +0,00659 och +0,01131 platser. Motsvarande tal för all energi är −0,00460 och +0,00133. Effekten syns fortfarande vid tiden 3. Mätningen säger inget om rörelsen på lång sikt.

För överskottet drar vi vid varje tidpunkt bort energitätheten från en separat körning utan våg. Den bakgrunden är symmetrisk och ger inget nettoutslag här. Den ändrar nämnaren i centrumets läge. Överskottet kan vara negativt lokalt.

## Varför kan energin gå åt andra hållet?

Vågen sätter ett redan deformerat nät i rörelse. Nätet kan då transportera energi i motsatt riktning mot vågens intensitetsflöde. Båda paketen ger nätet samma första pådrivning eftersom intensiteten är lika överallt där vi jämför dem. Vågens eget energiflöde beror dessutom på tecknen mellan grannar.

För varje paket är överskottsenergin E = 10/3. Med nätets bidrag medräknat får vi följande uttryck för överskottscentrumets startacceleration a.

- **A** ger a/F = (41/18 − C K) / E.
- **B** ger a/F = (97/18 − C K) / E.

Här är C ≈ 4,000300 vid vårt F. Därmed byter A riktning vid K ≈ 0,569402 och B vid K ≈ 1,347121. Vi simulerade även vid K precis 0,001 över och under varje gräns. Tecknet stämde i alla fyra fallen. Skillnaden mellan B och A är **14/15** för varje K med den här definitionen av energi. Nätet kan alltså vända riktningen utan att ta bort fasskillnadens effekt.

### Från lokal energibalans till förutsägelse

Vi använder samma energi som i försök 17. Varje plats får (2 − tanh q)|z|² + p²/(2G) och halva energin från varje anslutande kant. Kantenergin är w|Δz|² + K(Δq)²/(2G) + (u² + v²)/G, med w = 1 − tanh(u)/2 och G = 12. För kanten från j till k betyder Δz = zⱼ − zₖ. q och p beskriver tvärlänken, u och v den längsgående länken.

När man deriverar den lokala energin tar utbytet mellan våg och nät på samma plats ut sig. Kvar blir inkommande minus utgående flöde. Flödet längs en kant är summan av två termer.

- Vågen ger w Re[conj(Δz) (żⱼ + żₖ)], där ż är tidsderivatan i den ursprungliga fasramen. Från kodens roterande ram drar vi bort 2iz från derivatan.
- Nätet ger K Δq (q̇ⱼ + q̇ₖ)/(2G).

Vid start är vågen reell. Sätt h = Lz + (2 − tanh q)z där L är grafens Laplacian. Då är ż = −ih och z̈ = −Lh − (2 − tanh q)h. Derivera vågflödet, summera över högerkanterna och dela med F. Termerna hⱼ² − hₖ² tar ut varandra. Den återstående summan av Δz (z̈ⱼ + z̈ₖ)/F ger 41/18 och 97/18 för de två mönstren.

När vi drar bort den tomma körningen blir bidraget till q̈ från vågen 4G s, där s = (1 − tanh² q)|z|². Därmed får vi C = (2/F) Σ (qₖ − qⱼ)(sⱼ + sₖ) över samma kanter. I mitten är tanh q = Fx. När F går mot noll går C mot 4 eftersom summan av intensiteten är ett. Det förklarar varför K får samma koefficient för båda paketen.

**Energins nollnivå spelar roll.** Om vi lägger till c gånger intensiteten till energitätheten ändras överskottets acceleration till (E a + c aᵥ)/(E + c), där aᵥ gäller vågens intensitet. Vågens rörelse är oförändrad upp till global fas. Till exempel flyttas A:s gräns till ungefär 0,819 om c = 1. Riktningsbytet gäller därför den angivna energin och fördelningen av kantenergi. Det visar ingen universell gravitationslag.

## Sju självbildade paket med hela nätet kvar

Vi återskapade de sju tidigare utvalda paketen från 64 starter på en ring med 32 platser. Vid tiden 300 stämde varje komplex vågamplitud exakt med den lagrade profilen. Vi behöll alla fem fälten, inklusive nätets deformation och rörelse, och följde dem i ytterligare tre tidsenheter. Fem av sju behöll minst halva intensiteten inom sju platser vid alla mättillfällen i båda fältriktningarna.

Här använder vi ett separat test. Vi lägger till en statisk potential −F sin(kj)/k, med k = 2π/32 och j = 0 mitt i det starkaste sjupunktsfönstret. Det gör att vi kan behålla det självbildade nätet intakt. Vi tar med potentialen och tvärlänkens återställningsenergi q²/(2G) i energin. På ringen mäter vi transport genom att integrera strömmarna över alla kanter, dividera med respektive bevarad totalsumma och dra bort startrörelsen för varje fältriktning. Det undviker språng vid ringskarven. Vi tar halva skillnaden mellan motsatta fält. Detta mäter respons på en yttre påverkan i en annan geometri än de två släppen.

| Start | Vågens a/F | Energins a/F | Medelvärde av fältets lutning relativt F |
|---:|---:|---:|---:|
| 403 | 0,759 | 0,721 | 0,422 |
| 423 | 0,670 | 0,654 | 0,339 |
| 430 | 1,019 | 0,929 | 0,525 |
| 436 | 0,688 | 0,562 | 0,390 |
| 451 | 0,819 | 0,600 | 0,425 |
| 453 | 1,045 | 0,927 | 0,547 |
| 455 | 0,946 | 0,828 | 0,510 |

Den relativa spridningen, standardavvikelse delad med medelvärde för de sju fallen, är **16,9 % för vågen och 18,8 % för energin**. Vid tiden 3 är spridningen i förflyttning 16,6 respektive 16,4 %.

Men fältet på ringen varierar. Sista kolumnen är summan av intensiteten gånger cos(kj). Om vi delar varje startsvar med det värdet sjunker spridningen till **3,85 % för vågen och 10,10 % för energin**. Det är en efterhandskontroll och ger en ledtråd till nästa försök. Vi kan testa en lika stor fasändring per kant på hela ringen och mäta hur mycket spridning som återstår. Sju utvalda fall räcker inte för en allmän slutsats.

## Kontroller och reproduktion

I 2D kör vi 49 × 49 platser per lager, ett fält som vänder nära randen, båda fältriktningarna och RK4 med tidssteg 0,01 och 0,005. Vi extrapolerar från de två första stegen. Maxfelet mot flödesformeln är under 3 × 10⁻⁷ för a/F. Energins drift är under 8 × 10⁻⁹ i den finare körningen. Vi kontrollerar även lokal energibalans på ett slumpmässigt tillstånd.

På ringen använder vi 48 och 96 steg per halv tidsenhet. När vi halverar tidssteget ändras startsvaren med mindre än 0,000002. Halverad fältstyrka ändrar dem med mindre än 0,00013. Vi kontrollerar dessutom vågens startsvar direkt genom att summera 2w Re[conj(zⱼ) zₖ] gånger skillnaden i sin(kj)/k från vänster till höger längs varje kant.

Kör från projektets rot med Python 3.11, NumPy, mistune 3, matplotlib och Node. De fyra sista kommandona räcker med lagrade mätningar.

```
$d = 'experiments/energy_center'
foreach ($s in 48,96) {
    $file = Join-Path $env:TEMP "full$s.npz"
    python "$d/restore.py" $s $file
    python "$d/ring.py" $s $file
}
foreach ($s in 10,20) { python "$d/twins.py" $s }
python "$d/check.py"
python "$d/figure.py"
python "$d/build.py"
node "$d/check-report.cjs"
```
