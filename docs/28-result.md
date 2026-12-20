# 28A · Ett enda byte lämnar ett mätbart avtryck

[Plan före de nya körningarna](28-protocol.md) · [Resultat 27](27-result.md) · [Reproduktion](27-reproduce.md)

**Bedömning.** Om vi utför ett enda valt byte och sedan låser nätet går det oftare att läsa av de nya grannarnas motsatta grupptillhörighet i vågen. Effekten i median är 16–21 procentenheter. Det förutbestämda kravet på hur ofta detta ska fungera håller inte genom hela den numeriska kontrollen.

## Varifrån frågan kom

I [27P](27-transfer.md) kan den normaliserade vågen läsas som två grupper. Av 53 802 länkar som är kvar från 96,5 till 192 går 53 574 mellan de ursprungliga grupperna. Bland de 6 102 nytillkomna gäller det bara 2 508, alltså **41,1 procent**. Gör vi en ny avläsning med vågbilder vid 192 och 192,5 går **5 862 av samma 6 102** mellan de nya grupperna, 96,1 procent. Den andra bilden ligger efter grafen vi frågar om. Det är avläsning i efterhand. Efter bästa globala namnbyte på grupperna har 3 609 av 39 936 nodvärden fått ändrat grupptecken. Detta är summor över 36 körningar.

En lokal förklaring till den svaga prognosen är att bytet ab, cd till ac, bd alltid skapar länkar inom två hopp på den gamla grafen. Om alla tre länkarna på vägen a–b–c–d går mellan grupperna får bägge nya länkarna ändpunkter i samma grupp. Av nytillkomna par som låg två steg från varandra redan vid avläsningen går endast 265/2696 mellan de gamla grupperna. För övriga nya par är det 2243/3406. Många byten kan ha inträffat sedan avläsningen. Denna uppdelning förklarar varför hälften kan vara en dålig jämförelse för nya länkar. [Data per körning](../experiments/elastic/parity.csv).

### Tidsordning, en efteranalys av samma körningar

Vi följer par som saknas vid 96,5 och först observeras därefter senast vid 160. En tidigare förbindelse före 96,5 är möjlig. Vi räknar varje par en gång, även om det försvinner igen. Vågens två bilder slutar vid angiven tid i förhållande till den första observationen. Tiden för det exakta bytet ligger normalt mellan två observationer.

| Urval | Antal | −0,5 | 0 | +0,5 | +2 | +32 |
|---|---:|---:|---:|---:|---:|---:|
| Alla nytillkomna i fönstret | 9 816 | 48,8 % | 64,0 % | 75,3 % | 75,8 % | 68,6 % |
| Därav även länkade vid 192 | 4 790 | 50,9 % | 68,3 % | 82,4 % | 86,6 % | 92,9 % |

Den andra raden använder framtida information i urvalet. [Tidsdata](../experiments/elastic/timing.csv).

I en kopia från mätningen närmast före varje första observation låste vi alla länkar en tidsenhet. Samma par fick då motsatta tecken i 5 111/9 816 fall vid +0,5 mot 7 387/9 816 när byten fortsatte. Det levande nätet fick högre andel i alla 36 körningarna. Vid halverat maxsteg på nio av dem blev antalen 1 203 respektive 1 754 av 2 361. Detta jämför hela förändringsförloppet och föranledde följande separata försök. [Fryst kontroll](../experiments/elastic/freeze.csv).

## Nya starter med ett enda byte

Vi väljer första bytet i varje icke-tomt halvintervall under 96,5–160. Från den senaste sparade vågen kan vi då beräkna tillståndet vid bytet på en oförändrad graf. Samma fält får utvecklas i två kopior under 0,5, den ena med den gamla grafen och den andra med exakt detta enda byte. Vi jämför **samma två tillkommande par** i båda fallen med avläsaren från 27K. Varje mätvärde per start är andelen av dessa par som får olika tecken. Inget par väljs med hjälp av de senare mätvärdena.

I den första serien valdes 2 626 av 5 753 händelser. Varje start bidrog med 29–118 valda händelser. Tabellen visar medianen av skillnaderna inom körningar i procentenheter. Kravet är minst tio procentenheter i minst tio av tolv körningar på varje storlek.

| Noder | Ursprungligt urval | Skillnad | Klarar | Med marginal | Skillnad | Klarar |
|---:|---:|---:|---:|---:|---:|---:|
| 256 | 506 | +16,49 | 10/12 | 472 | +20,53 | **9/12** |
| 512 | 843 | +17,23 | 12/12 | 820 | +17,23 | 12/12 |
| 1024 | 1 277 | +15,99 | 10/12 | 1 263 | +18,07 | 10/12 |

På de borttagna länkarna är tecknet det omvända i alla 36 starter i båda serierna. Med halverat maxsteg klarar de första tre starterna vid varje storlek kravet i båda serierna. Detta är en mindre kontroll på samma frön.

### Fem fall där strikt ökning inte kunde verifieras

I den första beräkningen rapporterades fem byten med praktiskt taget noll förändring av K. En oberoende rekonstruktion gav till och med svagt negativt värde för fyra. Samtliga hade en femcykel a–b–c–d–x–a med grad två på a,b,c,d.

Här kan vi visa att det exakta hoppet är noll. Skriv $K=6H-9M+\|B'z\|^2$ enligt [normaliseringen](27-math.md). I grannsummeledet har alla fyra ändpunkter samma vikt. De två yttre grannsummorna byter bara plats eftersom a och d har samma yttre granne x. De två inre ger en ändring proportionell mot skalärprodukten av $y_a-y_d$ och $y_b-y_c$. Den är noll vid bytet. Dessa fem händelser är därför numeriska fel i tolkningen av strikt ökning.

Vi lät de ursprungliga värdena stå kvar och körde om hela förhistorien från start med villkoret $\Delta K>10^{-10}$. Detta kan även förkasta små riktiga ökningar. I omkörningens 2 555 valda byten var minsta oberoende beräknade ökning över $3,2\cdot10^{-7}$ och största absoluta energiskillnad under $7,8\cdot10^{-12}$. Flera ändrade banor kan förklara att antalet över en fast gräns skiftar trots högre median. Den strängare serien missar kravet vid 256. Vi betraktar därför den kvantitativa hypotesen som **ofullständigt bekräftad**.

[Första körningen](../experiments/elastic/single.csv) · [Med marginal](../experiments/elastic/guard_single.csv) · [Analys](../experiments/elastic/single.py)

Avtrycket gäller en våg som själv har deltagit i valet av bytet. Vi isolerar effekten av att sedan utföra det. Avläsningen visar en ändring i relationen mellan våg och grannskap. Den identifierar varken alla grannar eller en växelverkan mellan två självständiga partiklar.