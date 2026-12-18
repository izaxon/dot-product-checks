# 25R · När räcker lokal ordning?

[Resultat](priority.md) · [Regel](../experiments/priority/rule.cjs) · [Förflyttning](../experiments/edge/law.cjs)

## Sats för en ren ring

Anta en enkel graf med tre fysiska länkar per nod. En länk är tänd eller släckt. Aktiv grad räknar bara tända länkar. En mörk nod har aktiv grad noll.

Anta att hela den tända delgrafen är en ring med minst sex noder och fyra på varandra följande fästen med var sin separat sidogren. I ringens ena läsriktning har grenarna längderna **2, 1, 1, 2**. En grens bas är dess första nod utanför ringen. En lång gren har också en yttersta nod, spetsen. De båda korta baserna heter här A och B. Namnen används bara i beviset.

Låt D(A) och D(B) vara de grannar som nås från respektive bas via en släckt länk och som är mörka eller blir mörka om båda långa grenarna kortas. Inga andra bitar ändras när dessa mängder beräknas.

**Med F, V på avstånd två och R kan varje fortsatt följd av tillåtna enskilda händelser slutföra mötet precis när båda mängderna är icke-tomma och deras union har minst två element.** I så fall behövs exakt fyra bitändringar. Villkoret återkommer vid varje nytt möte. Påståendet gäller båda slutningsvarianterna. Det förutsätter att simulatorn fortsätter när en händelse är tillåten.

## Varför fyra steg räcker

1. **Avgränsning.** Varje löv sitter på en entydig gren vars fäste gränsar till ytterligare ett sådant fäste. Det gäller även när en gren kortas eller förlängs. F stänger därmed vanlig tillväxt, gallring och slutning. De särskilda grenändringarna finns kvar.
2. **Väntan.** Antalet angränsande förgreningar är c = (1, 2, 2, 1). Varje fäste har en granne med ett annat c. En möjlig förflyttning använder två intilliggande fästen. Från detta par ligger varje kvarvarande avvikelse inom två steg längs fästena. V stoppar därför samtliga förflyttningar medan någon längd avviker från c.
3. **Framsteg.** Summan av de fyra absoluta skillnaderna mellan grenlängd och c börjar på fyra. Varje tillåten bitändring minskar summan med ett. En kvarvarande kortning är alltid tillåten. En förlängning får ta en mörk granne bara om den inte förbrukar den andra ännu korta basens sista tillgängliga val. Har den andra basen inga val just nu kan den bara vara beroende av en ännu ej frigjord spets. Den kan då inte förlora denna spets genom den aktuella förlängningen.
4. **Inget dödläge vid möjligt val.** När båda kortningarna är klara kan det finnas två, en eller noll kvarvarande förlängningar. Med två kvar finns ett val av olika spetsar enligt mängdvillkoret. Varje kant i ett sådant val klarar R. Med en kvar har föregående steg skyddat minst ett val. Med noll kvar är mötet klart. Om mängdvillkoret saknas kan inga fyra bitändringar ge två olika nya spetsar. V och F förhindrar andra lösningar i detta läge.

Slutlängderna blir alltså **1, 2, 2, 1**. Vilka fysiska länkar som lyser kan fortfarande skilja sig. Mängdvillkoret används av observatören. Själva regeln läser bara vilka val som är lediga just nu.

## Varför nästa möte också fungerar

Båda yttre korta grenarna har nu ett entydigt långt stöd inåt. Från vardera finns ett vanligt ringsteg utåt. Efter ett sådant steg är fästena separerade i två par. Inom varje par har båda c = 1. Ingen har då en granne med avvikande c, så längdskillnaden utlöser ingen bitändring. Alla löv är fortfarande bundna. Endast förflyttningar återstår tills paren åter är intill varandra.

I [apply](../experiments/edge/law.cjs) flyttas grenarnas fästen ett steg. En vanlig ringnod infogas bakom pulsen och en ny mörk nod kompletterar de fysiska länkarna. Den främre luckan minskar med ett och den bakre ökar med två. De två korta baserna har kvar var sin släckt länk till sin tidigare spets. Dessa två länkar kan inte väljas som den långa basens eller ringmålets släckta länk i en förflyttning, eftersom deras ändar är korta baser, mörka noder eller spetsar. De gamla spetsarna är olika. Vid nästa möte är de antingen mörka eller spetsar på någon av de två långa grenarna. I båda fallen ingår de i nästa mötes möjliga val för sina tidigare baser. Detta ger induktionssteget, även om en frigjord spets direkt återanvändes vid förra mötet.

## Vad som fördubblas

Med m ringnoder vid första mötet finns m − 4 vanliga noder framför det utgående paret. Varje förflyttning förbrukar en och tillför en ny ringnod bakom. Nästa möte har därför 2m − 4 ringnoder. Mellan möten med startindex j = 0, 1, … blir antalet förflyttningar

$$d_j = 2^j(m-4).$$

Räknar vi även grenändringarna blir intervallet $d_j + 4$. Sju färdiga möten kräver $63(m-4)+28$ händelser från första kontaktens början. Ett godtyckligt val kan hela tiden gynna ena pulsen. Beviset garanterar möten och intervall, men båda pulsernas rörelse kontrolleras separat i försöket. Varken samtidiga skrivningar eller fysisk tid omfattas av satsen.

## Varför de två spärrarna behövs här

- **För kort väntan.** Från 2112 kan tre bitar ge 1222. Paret längst till vänster kan då gå utåt om det bara granskar ett steg från sina två fästen. Den sista långa grenen till höger ligger två steg bort. Det visar en gräns för just denna väntregel.
- **Konkurrens.** I [exemplet med 14 noder](../experiments/priority/conflict.cjs) får bas 10 välja 12 eller 13 medan bas 11 bara kan ta 12. Kortningarna frigör inga ytterligare val för dem. Utan R är ett av tre lika sannolika första förlängningsval förödande, oavsett när kortningarna sker. Med R blockeras just 10–12. [Alla 24 tillåtna ordningar lyckas](../experiments/priority/conflict.csv).

## Hur lokalt?

En övre gräns är åtta fysiska länkar från kandidathändelsens aktiva ändpunkt eller ändpunkter. För F kan man gå två tända steg till ett löv, två tillbaka till ett tänkbart fäste, ett till grannfästet, två ut längs en möjlig gren och ett för att läsa slutnodens grad. V läser upp till två steg från fästesparet plus grenarnas lokala form. R går från bas till fäste och grannfäste, granskar grannens gren och dess mörka alternativ. Även 25Q:s matchning av grenar och framsteg ryms inom gränsen. På små grafer kan åtta steg omfatta allt. Minimal radie är en öppen fråga.
