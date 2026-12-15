# Hur svag kan testpulsen vara?

En svag puls gör två tidigare oskiljbara tillstånd synliga i en enda avläsning av flödet. På ringen med 32 platser räcker **22,4 mikroradianer** för 99 procents beräknad träffsäkerhet i vårt brusexempel. Med två motpulser ändras den senare förflyttningen som mest med **0,61 procent av avståndet mellan de ostörda utfallen**. Gränsen beror på bruset och på vad vi redan vet om nätet.

## Vad avslöjar vågen?

I [försök 21](memory.md) byggde vi två stående vågor med samma energi, samma våg vid start och exakt samma historia av D och J. D mäter flödets omedelbara känslighet för ett fält och J mäter nettoflödet. En dold deformation q på platser där vågen är noll kan ha olika tecken utan att något av talen påverkas.

På 32 platser upprepar vi vågmönstret (1, 0, −1, 0) och normaliserar det. I varje par överför vi en liten del av amplituden från den första platsen till den tomma grannen. För en reell startamplitud A ändras paret från (A, 0) till (A cos θ, A sin θ). Rotationerna bevarar vågens totala intensitet. De är ett avsiktligt ingrepp i vågen och kan ändra systemets energi.

I båda fallen är J fortfarande noll omedelbart efter pulsen. Men flödet börjar ändras olika snabbt. Med q = ±a på de tomma platserna får vi exakt

**J̇(0⁺) = ±4 sin θ cos θ tanh(a).**

Vid starten är länkarna lika och stilla. Den jämna vågoperatorn ger ingen ändring av nettoflödet. Från den lokala potentialen återstår två gånger summan av potentialskillnaden gånger den reella grannprodukten, delat med total intensitet. På varannan kant byter både skillnaden och produkten tecken, så bidragen adderas. För ett svagt ingrepp är signalen proportionell mot θ medan andelen intensitet som flyttas är sin²θ. Vid 22,4 mikroradianer flyttas bara cirka fem tiomiljarddelar av intensiteten. Fas, nätrörelse och senare transport kan ändå påverkas mätbart.

## Så skiljer vi på mätning och störning

1. Vid tiden 0 ger vi en puls. Vid 0,1 läser vi av J en enda gång. Vi antar att avläsningen i sig bara lägger till mätbrus. Ingen extra fysisk påverkan från en detektor ingår.
2. Efter avläsningen kan vi ge motpulser. Vid tre pulser är vinklarna θ, −2θ och θ vid tiderna 0, 0,1 och 0,2. Pulserna är bestämda i förväg och är desamma för båda tecknen.
3. Vid 0,2 slår vi på samma likformiga fält F = 0,015 i alla simuleringar, även i kontrollen utan puls. Vi följer nettotransporten X under nästa tidsenhet. Även det ostörda nätet utvecklas under väntetiden. Därför skiljer sig utfallen från försöket där fältet slogs på direkt.
4. Vi tar den största av de två absoluta ändringarna i X och dividerar med avståndet mellan de två kontrollernas X. För 32 platser är kontrollvärdena +0,00022630 och −0,00010858 nätsteg. Vid 99-procentsgränsen är största ändringen 0,00000205 nätsteg. Vi mäter dessutom avståndet mellan själva vågorna, både under pulserna och efter dem.

Vi antar att +0,3 och −0,3 är lika sannolika, att deras svar är kända och att mätfelet är normalfördelat med standardavvikelse σ. Vi väljer det väntade flöde som ligger närmast avläsningen. Sannolikheten för rätt svar blir Φ(|J₊ − J₋|/(2σ)), där Φ är standardnormalfördelningens fördelningsfunktion. För 99 procent måste signalerna alltså ligga cirka 4,65σ från varandra. Detta är en sannolikhet beräknad ur modellen.

### Hur mycket behöver vi påverka?

Med σ = 0,000001 får vi följande gränser på den svaga delen av kurvan. Vi använder tre pulser och varierar den första vinkeln. På 30-ringen upprepas mönstret (1, 1, 0, −1, −1, 0). Varje tom plats paras med grannen till vänster.

| Ring | Antal par som får puls | Vinkel för 99 % | Störning av senare rörelse |
|---|---:|---:|---:|
| 32 platser | 16 | 22,43 µrad | 0,613 % |
| 32 platser | 1 | 358,89 µrad | 0,612 % |
| 30 platser | 10 | 43,78 µrad | 0,526 % |
| 30 platser | 1 | 437,84 µrad | 0,522 % |

På 32-ringen kräver en enda lokal pulsgrupp ungefär 16 gånger större vinkel för samma säkerhet. Den största ändringen av vågens tillstånd blir då cirka fyra gånger större. Flera små samtidiga ingrepp utnyttjar här det upprepade mönstret.

## Kan vi återställa vågen efter avläsningen?

Nedan använder vi samma första puls på 31,62 mikroradianer på 32-ringen. Därmed får alla fyra metoderna samma signal och samma sannolikhet för rätt svar, ungefär 99,948 procent vid σ = 0,000001.

| Följd | Största vågavstånd under mätningen | Vågens avstånd vid 0,2 | Störning av senare rörelse |
|---|---:|---:|---:|
| En puls | 3,16 × 10⁻⁵ | 3,16 × 10⁻⁵ | 2,612 % |
| Puls och omvänd puls | 3,16 × 10⁻⁵ | 8,61 × 10⁻⁷ | 1,841 % |
| Tre pulser | 3,16 × 10⁻⁵ | 6,51 × 10⁻⁷ | 0,865 % |
| Sex anpassade pulser | 9,61 × 10⁻⁴ | 3,96 × 10⁻⁸ | 0,043 % |

Sex pulser minskar den kvarvarande störningen av rörelsen ungefär 61 gånger jämfört med en enda puls. Priset är att vågens största tillfälliga avvikelse blir cirka 30 gånger större. Med målet att hålla både den tillfälliga och den kvarvarande avvikelsen små är tre pulser en rimlig kompromiss på 32-ringen. På 30-ringen ger en ensam puls mindre störning av den senare rörelsen än den enkla trepulsföljden vid 56,23 mikroradianer, 0,423 mot 0,675 procent. Samma strategi passar inte alla nät.

Vågavståndet är den euklidiska normen av skillnaden mellan vågorna efter justering av en gemensam fas. Vi tar det större värdet för de två tecknen. Vi mäter direkt efter pulserna och med intervall 0,01 däremellan. Filerna innehåller även avvikelser i intensitet, nätets tillstånd, pulsernas energibidrag och den ackumulerade transporten under mätningen.

För sex pulser bestämmer vi fem motpulser vid 0,1, 0,125, 0,15, 0,175 och 0,2 med minsta kvadratmetoden. Vi minimerar den linjäriserade slutavvikelsen i vågen och nätets fyra reella fält för båda kända starthypoteserna tillsammans, med en kvadratisk straffterm på 10⁻⁹. Metoden kräver kunskap om modellen och tillgång till beräkningar av hela tillståndet vid kalibrering. Den använder varken den verkliga avläsningen eller den senare förflyttningen för att välja motpulser. För 32-ringen är den största motpulsen cirka 55 gånger den första.

## Går det att förutsäga rörelsen vid okänd deformation?

Vi kalibrerar med 21 jämnt fördelade q-värden från −0,5 till +0,5. Vi testar sedan på de 20 mellanliggande värdena från −0,475 till +0,475. Med en enda avläsning av J interpolerar vi både q och den förflyttning som skulle ha inträffat utan någon puls. Utanför kalibreringen används närmaste ändpunkt. Den passiva jämförelsen använder medelvärdet av kalibreringens ostörda förflyttningar eftersom D och J ger samma passiva historik för alla q i varje ring.

| Ring | Första puls | Brus σ | Minskning av prognosfelet |
|---|---:|---:|---:|
| 32 platser | 31,62 µrad | 0,000001 | 68,6 % |
| 32 platser | 100 µrad | 0,000001 | 89,5 % |
| 30 platser | 100 µrad | 0,000001 | 80,2 % |
| 32 platser | 100 µrad | 0,00001 | 15,0 % |
| 30 platser | 100 µrad | 0,00001 | −29,6 % |

Felet mäts som roten ur medelvärdet av de kvadrerade felen över testvärdena och 4 096 lika sannolika intervall i brusfördelningen. På 32-ringen vid 100 mikroradianer och den lägre brusnivån minskar felet från 0,00016176 till 0,00001692 nätsteg. I sista raden gör den enkla interpolationen prognosen sämre än den passiva gissningen. Metoden väger inte ned brusiga observationer.

**Slutsatsen gäller en enda dold parameter i två symmetriska nät.** Med känt mönster och tillräcklig precision kan en svag aktiv mätning ge information som hela den passiva historiken saknar. Vi har inte visat att en godtycklig geometri kan återställas från en avläsning. Ett starkare test vore att låta två tomma platser ha olika dolda deformationer och se hur många oberoende pulser som behövs.

## Kontroller och reproduktion

Vi använder RK4 med steg 0,0025 och 0,00125. Skillnaden i avläst J är mindre än 2 × 10⁻¹¹. Vi kontrollerar gränsvinklarna med ytterligare en halvering. Balansfelet för energin inklusive pulser och fältarbete är under 2 × 10⁻¹¹ i den finare körningen. Vinklarna för 99 procent söks genom intervallhalvering mellan 0 och 0,001 radianer. Reglaget visar ett glesare urval av simulerade vinklar.

Kör från projektets rot med Python 3.11, NumPy, matplotlib, mistune 3 och Node. De fyra sista kommandona räcker med lagrade mätningar.

```
$d = 'experiments/weak_probe'
foreach ($s in 40,80) {
    python "$d/probe.py" $s
    python "$d/design.py" $s
    python "$d/predict.py" $s
}
python "$d/threshold.py"
python "$d/check.py"
python "$d/figure.py"
python "$d/build.py"
node "$d/check-report.cjs"
```
