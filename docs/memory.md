# Räcker två tal med minne?

En kort historik av D och J gav betydligt bättre prognoser för självbildade vågpaket. På **31 nya paket** minskade felet en tidsenhet framåt med **91,5 % för fri rörelse** och **87,4 % för fältets bidrag**. Men inte ens en oändligt lång historik utan yttre påverkan kan alltid avslöja hur nätet reagerar på ett nytt fält.

## Vad kan vi förutsäga?

I [försök 20](matched-pairs.md) såg vi att två paket med samma nettoflöde J och samma omedelbara fältrespons D kan utvecklas olika. Nu får prognosen även se hur de två talen har ändrats under de senaste sex tidsenheterna. Den får ingen direkt information om vågens form, nätets deformation eller rörelse.

Vi mäter två storheter separat. Fri rörelse är vågens nettotransport utan ett pålagt fält. Fältets bidrag är halva skillnaden mellan förflyttningarna i två körningar med motsatta fält. På så sätt kan vi skilja den rörelse som skulle ha inträffat ändå från den del som byter tecken när fältet vänds.

Först delade vi de 30 självbildade paketen från [försök 19](uniform-field.md) i tre grupper. Vi tränade på 15, valde modellinställningar på 5 och testade på de sista 10. En tidsenhet framåt gav historik 82,3 % lägre fel för fri rörelse och 85,9 % lägre fel för fältets bidrag. Därefter behöll vi modellvalen och startade 256 nya simuleringar. Av dem uppfyllde 31 det tidigare bestämda kravet på ett samlat paket. De står för resultaten nedan.

| Tid framåt | Lägre fel för fri rörelse | Lägre fel för fältets bidrag |
|---:|---:|---:|
| 0,25 | 99,8 % | 95,9 % |
| 0,5 | 98,8 % | 91,9 % |
| 1 | 91,5 % | 87,4 % |
| 2 | 56,0 % | 73,7 % |
| 3 | 66,1 % | 46,8 % |

Vi jämför två linjära prognoser av samma typ, en som ser D och J nu och en som även ser deras historik. Felet är roten ur medelvärdet av de kvadrerade avvikelserna, RMSE. Procenttalen anger hur mycket det felet sjunker. Exempelvis innebär 91,5 % att cirka 8,5 % av det gamla prognosfelet återstår. Vid tiden 1 gjorde historiken prognosen bättre för 30 av 31 paket i fri rörelse och för 28 av 31 när vi mätte fältets bidrag.

### Behövs båda talen?

| Information vid prognosen | Fel för fri rörelse | Fel för fältets bidrag |
|---|---:|---:|
| D och J nu | 0,010971 | 0,00013051 |
| Enbart J med historik | 0,000766 | 0,00026310 |
| Enbart D med historik | 0,016423 | 0,00001814 |
| D och J med historik | 0,000930 | 0,00001643 |

Alla fel är i nätsteg en tidsenhet framåt. **J:s historik var bäst för fri rörelse. D:s historik gav nästan hela förbättringen för fältets bidrag.** Det passar med att J beskriver flödet och D dess omedelbara känslighet för fältet.

Varje modell fick välja historiklängd på valideringsgruppen. Modellen med båda talen använde 17 mätningar över 2 tidsenheter för fri rörelse och 9 mätningar över 1 tidsenhet för fältets bidrag. Modellen med enbart J använde 49 mätningar över 6 tidsenheter för fri rörelse. Resultatet visar därmed ingen allmän fördel med att kasta bort D.

### Brus ger en praktisk gräns

Vi antog oberoende mätfel med medelvärde noll och samma absoluta standardavvikelse i D och J. Vid 0,0001 blev förbättringen med minne 75,0 % respektive 73,2 % en tidsenhet framåt. Vid 0,001 blev den 66,4 % respektive 55,8 %. Modellen får känna till brusnivån. Vi räknar ut den förväntade kvadratiska förlusten direkt genom att lägga till brusvariansen gånger summan av de kvadrerade vikterna i ursprungliga enheter. Det undviker variation från slumpmässiga brusdragningar.

## Ett exakt motexempel med samma historik

Anta att vi kan mäta D och J utan mätfel hela vägen tillbaka i tiden. Räcker det för att veta vad ett nytt fält gör? Vi testar den frågan på en annan familj av vågor än de självbildade paketen.

På en ring med 32 platser upprepar vi mönstret (1, 0, −1, 0) åtta gånger och normaliserar vågen. Vid påslaget är alla länkhastigheter noll. På de platser där vågen är noll sätter vi tvärlänkarnas deformation q till +0,3 i den ena körningen och −0,3 i den andra. Övriga deformationer är noll. Båda tillstånden har samma energi. Vi kan följa vart och ett bakåt med de vanliga ekvationerna utan fält.

**Varför är hela den passiva historiken identisk?** På varje plats där vågen är noll kommer två lika stora bidrag med motsatt tecken. De tar ut varandra. Alla längsgående länkar ser samma kvadrerade vågskillnad, så deras vikter förblir lika. Alla platser med våg har samma lokala potential och får samma fasvridning. Mönstret bevaras i båda tidsriktningarna. Varje grannprodukt innehåller därför en nolla. Följaktligen är D = J = 0 vid alla tider före påslaget, hur olika de dolda deformationerna än utvecklas inom denna symmetri.

När fältet vrider länkarna får de två bidragen olika fas. Platser som tidigare var tomma får nu våg, och först då spelar deras lokala deformation roll för nettotransporten. Vid t = 1 mäter vi **+0,00016002 och −0,00004861 nätsteg**. Tecknen är motsatta. Effekten är liten i absoluta tal.

Vi kontrollerade även ett fall där D är skilt från noll. På en ring med 30 platser upprepar vi (1, 1, 0, −1, −1, 0). Länkarna inom varje lika par ser ingen vågskillnad och behåller sin enhetsvikt. Bidragen till varje tom plats tar åter ut varandra. Då är D = 1 och J = 0 under hela den passiva historiken. Efter tre tidsenheter i fältet skiljer sig förflyttningarna med 3,71 % av deras medelvärde.

### Hur kan skillnaden kontrolleras matematiskt?

Låt a = 0,3 och låt A vara amplituden på en granne till en tom plats, med motsatt tecken på den andra grannen. Länkfasen Ft ger där en pådrivning 2A sin(Ft) vid ledande ordning. Amplituden på den tomma platsen börjar därför som AFt². Den lokala potentialskillnaden 2 tanh(a) ger en skillnad i den imaginära amplituden på 2A tanh(a) Ft³/3. När vi summerar bidragen från de två kanterna till varje tom plats och integrerar flödet får vi

**X₊ − X₋ = (2/3) (antal tomma platser / antal upptagna platser) tanh(a) F t⁴ + högre ordningar.**

Här avser plus och minus tecknet på den dolda deformationen. Formeln gäller de två angivna startmönstren. Vi kontrollerar koefficienten mot korta tidssteg i båda ringarna. Den är skild från noll. Varje metod som bara får de två passiva mätserierna och det kommande fältet som indata måste ge samma prognos för båda medlemmarna i ett par. Då kan den inte ha exakt rätt för båda.

**Gränsen gäller passiv observation följd av en ändrad drivning.** Motexemplet gäller stående vågor. Det avgör inte om en ändlig historik räcker för någon särskild familj av självbildade paket. Det säger inte heller att fri rörelse alltid är omöjlig att förutsäga.

## Metod och kontroller

- Vi läser D + iJ = (2/M) Σ wⱼ conj(zⱼ) zⱼ₊₁ med wⱼ = 1 − tanh(uⱼ)/2 och total intensitet M. Inga yttre fält används under observationsperioden. Därefter gör vi tre separata framåtkörningar med F = 0 och ±0,015.
- Grupperna bestäms av stigande startnummer. Tränings- och valideringspaket ger 25 prognostillfällen var, från tiden 288 till 300 med steg 0,5. Fönster inom ett paket överlappar. Inget paket delas mellan grupper. Testpaketen ger en prognos vardera vid tiden 300.
- För de tidigare paketen rekonstruerar vi den ostörda historiken bakåt från tiden 300. För de 256 nya starterna, nummer 720–975, registreras den direkt framåt innan fältet slås på. Urvalet kräver minst halva intensiteten inom sju platser vid varje halvt tidssteg från 280 till 300 och ett cirkulärt första moment med belopp minst 0,35 vid 300. Det begränsar vilka vågor resultaten gäller.
- Vi använder linjär regression med kvadratisk regularisering och separata prognoser för varje tid och mål. Medelvärden och skalor kommer från träningen. Vi väljer mellan 2, 5, 9, 17, 33 och 49 mätningar med intervall 0,125, inklusive nuläget. Jämförelsemodellen har en enda mätning. Regulariseringen väljs bland tiopotenser från 10⁻¹² till 10. Bara de fem valideringspaketen styr valet. Vi tränar ingen modell på motexemplen.
- Vi halverar tidssteget från 1/96 till 1/192. Samma 31 nya paket väljs. I den nya gruppen ändras RMSE för D och J med minne med mindre än 0,005 % relativt mellan upplösningarna. Vi kontrollerar även energibalans inklusive fältarbete, intensitet, historik och prognosernas överensstämmelse med försök 19.

## Reproduktion

Kör från projektets rot med Python 3.11, NumPy, matplotlib, mistune 3 och Node. De fyra sista kommandona räcker med lagrade mätningar. Första delen återskapar starttillstånden från försök 19.

```
$d = 'experiments/memory'
$env:OPENBLAS_NUM_THREADS = '1'
$tmp = New-Item -ItemType Directory -Path (Join-Path $env:TEMP (New-Guid).ToString())
foreach ($s in 48,96) {
    foreach ($n in 400,464,528,592,656) { python experiments/uniform_field/form.py $s $n $tmp.FullName }
    python "$d/observe.py" $tmp.FullName $s "$($tmp.FullName)/seen$s.npz"
    python "$d/forecast.py" $tmp.FullName $s
    foreach ($n in 720,784,848,912) { python "$d/replicate.py" $n $s $tmp.FullName }
    python "$d/forecast.py" $tmp.FullName $s --replica
}
python "$d/blind.py"
python "$d/check.py"
python "$d/figure.py"
python "$d/build.py"
node "$d/check-report.cjs"
```
