# Räcker två tal för att förutsäga rörelsen?

I ett låst och jämnt nät räcker två tal för att förutsäga vågens nettotransport. När vågen själv förändrar nätet kan två paket med exakt samma startvärden få olika rörelse. I vårt test når skillnaden **1 procent vid tiden 0,209** och **14,34 procent vid tiden 1**. Vi kan räkna ut hur skillnaden uppstår innan vi simulerar ett enda steg.

## Ett paket drar ihop sig, det andra breder ut sig

I [försök 19](uniform-field.md) fick vi två mätbara tal från en viktad skalärprodukt mellan grannar. J är vågens nettoflöde och D anger hur starkt startaccelerationen svarar på ett likformigt fält. Nu jämför vi två paket med samma D, J, energi, intensitet på varje plats och startposition. Båda släpps från samma plats i separata körningar.

I det första paketet strömmar vågen ut från mitten åt båda håll. I det andra har alla lokala strömmar bytt tecken. Summan blir noll i båda fallen. Det är den information som J tappar. När nätet börjar röra sig känner varje länk av sin del av vågen. Det gör att skillnaden i inre rörelse så småningom syns i nettotransporten.

Vi använder en ring med 32 platser. På de fem platserna j = −2, −1, 0, 1, 2 sätter vi beloppen till (1, 3, 4, 3, 1)/6. Fasvinkeln är +πj²/6 i det utåtgående paketet och −πj²/6 i det inåtgående. Resten av vågen är noll. Det ger **D = 2/√3 och J = 0** exakt. Dessutom är varje kants vågenergi lika mellan de två släppen.

## När slutar förutsägelserna stämma?

Fältet vrider alla länkar med samma fas Ft, där F = 0,015. Vi integrerar nettoflödet, dividerat med intensitetens totalsumma. För varje paket mäter vi X som halva skillnaden mellan förflyttningarna med +F och −F. I avsaknad av fält är båda vågorna spegelsymmetriska och har noll nettotransport. Avståndet mellan deras två X-värden delas med medelvärdet av beloppen. En procent är ett valt mått på praktisk skillnad. Matematiskt börjar avvikelsen direkt i det rörliga nätet.

| Nät | Första 1 % | Skillnad vid t = 1 | Vid t = 3 |
|---|---:|---:|---:|
| Låst och jämnt | Aldrig i modellen | 0 % | 0 % |
| Rörligt från vila utan deformation | 0,20874 | 14,34 % | 19,40 % |
| Bara tvärlänkar rör sig | 0,21125 | 14,26 % | 13,53 % |
| Bara längsgående länkar rör sig | 0,80568 | 1,31 % | 9,96 % |
| Deformerat från början, båda typerna rör sig | 0,04249 | 17,39 % | 21,50 % |

Vid tiden 1 i det rörliga nätet från vila är förflyttningarna 0,007841 respektive 0,006792 nätsteg. Det är en liten absolut skillnad på 0,001049 nätsteg. I fallet med enbart längsgående länkar ligger det inåtgående paketet före vid tiden 1. Ordningen kan alltså växla.

## Gränsen för tvåtalsbeskrivningen

Låt C = D + iJ = (2/M) Σ wⱼ conj(zⱼ) zⱼ₊₁ där M är total intensitet och wⱼ = 1 − tanh(uⱼ)/2. I det jämna låsta nätet är vikterna konstanta och vågekvationen likadan på alla platser. Operatorn som flyttar vågen ett steg kommuterar då med den som styr vågens utveckling även när fältet är på. Därför är C konstant om vi håller den pålagda fasen utanför summan.

Det fysiska flödet blir J cos(Ft) + D sin(Ft). Den integrerade förflyttningen för +F är exakt

**J sin(Ft)/F + D (1 − cos(Ft))/F.**

D och J räcker alltså för nettotransporten i detta specialfall. Vågornas former kan utvecklas helt olika. När länkarna får röra sig blir C tidsberoende.

### Varför just femte potensen?

I det jämna nätet som släpps från vila är alla deformationer och alla länkhastigheter noll vid start. Båda paketen ger samma första acceleration till nätet. När intensiteterna börjar ändras åt olika håll får nätet skilda rörelser. Tidsomvändning byter de två paketen med varandra, så jämna potenser i skillnaden försvinner. Även den kubiska termen är noll eftersom nätet är jämnt och stilla från början.

För just dessa startvärden blir skillnaden mellan utåtgående och inåtgående paket

**Xᵤₜ − Xᵢₙ = F (67/135 + 11√3/108) t⁵ + O(t⁷).**

Koefficienten framför Ft⁵ är ungefär 0,672709. En fördubbling av tiden ger därför nära 32 gånger större absolut skillnad vid mycket korta tider. Som kontroll gav simuleringen en faktor nära 32 från 0,01 till 0,02. Vid längre tider behövs fler termer.

Vi beräknade serien symboliskt i series.py, oberoende av tidsstegen. Där får tvärlänkar och längsgående länkar separata kopplingsstyrkor Q och U. Koefficienten är då (352Q + (55√3 − 84)U)/6480. Med Q = U = 12 står tvärlänkarna för **96,9 procent av den ledande termen**. Andelen gäller bara denna start och den första termen. Bidragen behöver inte vara additiva längre fram. Beräkningen använder 16 platser eftersom lika många koefficienter erhålls innan någon väg från det fem platser breda stödet kan gå runt ringen. Simuleringen använder 32.

När vi i stället börjar med tanh(qⱼ) = |zⱼ|² och alla övriga nätvariabler noll får vi olika D-derivator, +11/54 och −11/54. Skillnaden i X börjar då med **(11/81) Ft³**. Den tidiga skillnaden blir mycket lättare att mäta.

## Ett hårdare test på 30 självbildade paket

För varje självbildat paket från försök 19 skapar vi två separata kopior. Vi vänder hastigheten hos en typ av länkar åt gången i den ena kopian. Energin, hela vågen, alla lokala strömmar och nätets deformation är lika vid start. Den ändrade kopian är ett kontrollerat ingrepp. Vi har inte väntat på att två exakt matchade kopior ska uppstå spontant.

| Ändring i kopian | Första möjliga skillnad i X | Median av relativ skillnad vid t = 1 | Par över 1 % då |
|---|---:|---:|---:|
| Vänd v, längsgående länkar | t³ | 0,426 % | 7 av 30 |
| Vänd p, tvärlänkar | t⁴ | 0,143 % | 0 av 30 |

När vi vänder p har paketen dessutom **samma första tidsderivator av både D och J**. Ändå skiljer sig X för alla 30 paren vid tiden 1. Utan fält är medianen av den absoluta skillnaden i förflyttning då 0,01047 nätsteg för p och 0,000610 för v. Att startresponsen är lika säger alltså mer om den omedelbara fältpåverkan än om hela den framtida rörelsen.

### Hur kontrollerades de tidiga termerna?

Låt Δ beteckna original minus kopia. När v vänds påverkas viktens derivata direkt. Den ledande skillnaden i X blir F ΔḊ t³/3. Vid vändning av p är även vågens första derivata oförändrad. Det som först ändras är tidsderivatan av f = tanh q. Sätt

**L = (2i/M) Σ wⱼ conj(zⱼ) zⱼ₊₁ (Δḟⱼ₊₁ − Δḟⱼ).**

Då är L skillnaden i C:s andraderivata. Den ledande skillnaden i X blir F Re(L) t⁴/8. Utan fält är motsvarande termer ΔJ̇ t²/2 och Im(L) t³/6. Vi kontrollerar alla fyra uttrycken mot tidiga mätpunkter i samtliga par.

En möjlig fortsättning är att försöka förutsäga transporten från en kort historik av D och J. Vi kan då mäta hur mycket av nätets dolda rörelse som går att återskapa från vågen.

## Reproduktion

Vi använder RK4 med steg 0,005 och 0,0025. För enprocentsgränsen använder vi 0,001 och 0,0005 med linjär interpolation. Gränstiderna ändras med mindre än 0,000001. I den finare körningen ligger felet i energibalansen inklusive fältets arbete under 10⁻¹⁰. Halverad fältstyrka ändrar den omskalade förflyttningen med mindre än 2,4 × 10⁻⁷ nätsteg till och med tiden 1. För de 60 vändningarna är skillnaden vid tiden 1 mer än 100 gånger ändringen i skillnad vid förfinad upplösning, både med och utan fält.

Kör från projektets rot med Python 3.11, NumPy, SymPy, matplotlib, mistune 3 och Node. De fyra sista kommandona räcker med de lagrade mätningarna.

```
$d = 'experiments/matched_pairs'
$tmp = New-Item -ItemType Directory -Path (Join-Path $env:TEMP (New-Guid).ToString())
foreach ($s in 48,96) {
    foreach ($n in 400,464,528,592,656) { python experiments/uniform_field/form.py $s $n $tmp.FullName }
}
foreach ($s in 20,40) { python "$d/pairs.py" $s $tmp.FullName }
python "$d/series.py"
python "$d/check.py"
python "$d/figure.py"
python "$d/build.py"
node "$d/check-report.cjs"
```
