# 25T · Ett fast intervall med fri valordning

[Rapport](25t-result.md) · [Tabell](../experiments/unified/rule.json) · [Ändlig kontroll](../experiments/unified/proof.py)

## Sats

Anta den fasta försöksringen med $n\geq 11$ platser och var sin tvåbitarsgren. Endast sidobitarna kan ändras. Använd 25T:s frysta huvudtabell med radie fyra. Starta med två motriktade pulser 21 respektive 12 och i övrigt tomma grenar. Låt $g$ vara antalet tomma platser framför dem, räknat från den ena korta grenen till den andra. Utför en valfri tillåten bitändring åt gången så länge det går.

Då uppstår 2112 efter exakt $4g$ ändringar. Fyra ändringar senare har samma fyra platser formen 1221. Därifrån upprepas mötena obegränsat med intervallet

$$T(n)=4(n-4)+4=4n-12.$$

Detta är en sats om händelser under den specificerade regeln. Den säger inget om hur lång tid ett bitbyte tar. Den gäller huvudtabellen. Varianten med delade villkor undersöks separat.

## 1. Vad observatören får bokföra

En ensam puls åt höger går igenom **210 → X10 → X11 → X21 → 021**. Den spegelvända följden gäller åt vänster. Skriv $p,q\in\{0,1,2,3\}$ för antalet påbörjade delsteg sedan respektive puls senast låg på två platser. De är hjälpvariabler i beviset. Den körande regeln läser bara ett ord om nio platser.

Under rörelse anger $g$ avståndet mellan grundpositionerna, före eventuella påbörjade steg. En puls med positiv fas behöver plats för sitt tredje tecken även om detta är 0. Den andra pulsen får inte samtidigt ta den platsen. Vi kräver därför

$$g\geq [p>0]+[q>0].$$

För $g>0$ får en påbörjad puls fortsätta. En vilande puls får börja bara om det finns en ledig plats utöver de redan upptagna. Tabellen kan begränsa dessa val ytterligare. Minst ett korrekt val måste finnas. När en puls slutför sitt fjärde steg återgår dess fas till noll och $g$ minskar med ett. Den bakre luckan växer lika mycket.

Vid $g=0$ är båda faserna noll. De fyra positionerna har formen 2112. Varje tillåten ändring måste rätta en avvikelse från 1221 och övriga positioner måste förbli tomma. Formen 1221 är nästa rörelsestart, nu med $g=n-4$ om man läser runt ringens andra sida.

## 2. Varför en ändlig kontroll räcker

[Kontrollen](../experiments/unified/proof.py) genererar alla tillåtna kombinationer ovan, även sådana som tabellen aldrig kommer att nå. Vid kontakt tas alla 15 ofullbordade kombinationer av långa och korta grenar med. För varje läge beräknas de faktiska bitförslagen direkt ur tabellen. Testet kräver en icke-tom delmängd av de korrekta förslagen. Det kontrollerar också tom bakgrund och en ensam puls. Alla krav är uppfyllda för varje storlek från 11 till 24. [Antal kontroller per storlek](../experiments/unified/proof.json).

För $n>24$ upptar de två pulsblocken högst sex platser inklusive reserverade tecken. De två mellanrummen har tillsammans minst 19 tomma platser. Minst ett av dem innehåller alltså minst tio nollor. Stryk en nolla i detta mellanrum. Det återstår minst nio, lika många som i ett helt läsfönster.

Ingen läsning kan se båda ändarna av detta mellanrum över de nio nollorna. Alla fönster med något annat än nollor återfinns relativt samma ände efter förkortningen. Endast antalet rent tomma fönster kan ändras. Deras beslut är alltid vila. Om det är den främre luckan som förkortas finns fortfarande gott om plats för båda pulserna. Om det är den bakre ändras inga villkor på rörelsen. Samma argument gäller den enda stora luckan vid kontakt eller ensam puls. Induktion över ringlängden ger därför alla lokala krav för varje större ring.

## 3. Varför ingen valföljd kan fastna

Under rörelsen betraktar observatören heltalet

$$D=4g-p-q.$$

Ett vanligt delsteg ökar en fas med ett och minskar $D$ med ett. Vid sista delsteget sjunker $g$ med ett och en fas går från tre till noll. Även då minskar $D$ med ett. Platsvillkoret medför att $D$ är positivt för $g>0$. Det kan bli noll först vid en fullständig kontakt. Eftersom minst ett val finns och varje val minskar $D$ kommer kontakten efter precis $4g$ bitbyten från rena startpulser.

Vid kontakt tar antalet felaktiga grenlängder över som räknare. Det går från fyra till noll med ett per bitbyte. Därefter gäller åter startvillkoren på samma ring. Varken $D$ eller räknaren vid kontakt lagras i nätet.

## 4. Varför en radie på tre missar ett avgörande val

Betrakta **21012** med en enda plats kvar framför pulserna. Om vänstra pulsen tar första steget blir formen **X1012**. Den högra pulsens yttersta 2 ligger fyra platser från den ändrade biten. Med läsavstånd tre ser den därför samma sak före och efter ändringen. Efteråt får den inte börja, eftersom den sista platsen redan behövs för vänster puls. Därför fick den inte heller börja före ändringen. Speglingen utesluter på samma sätt vänstra pulsen. Inget första steg återstår.

Fyra räcker för den valda följden. Detta är en gräns för just den här kodningen och kravet att skydda en påbörjad förflyttning. Andra rörelseföljder eller mer minne kan ändra gränsen.

## 5. Oberoende kontroll av utfallen

[Verifieraren](../experiments/unified/verify.py) läser bitar direkt utan sökprogrammets faser, mallar eller hjälpräknare. Den identifierar rotationer men håller isär spegelbilder. En kant till den färdiga formen 1221 avslutar ett intervall. Samma form har också utgående kanter när den används som start. Topologisk sortering av den återstående grafen utesluter cykler utan ny vändning. Baklänges summering räknar möjliga valföljder med multiplicitet, även när två val ger samma roterade läge.

På 16 platser finns 2 415 919 104 valföljder fram till kontakt från ett bestämt utgående par. Därefter finns fyra möjliga vändningsföljder. Produkten blir 9 663 676 416. En separat kontroll utan rotationer hittar nio olika platser där de fyra grenarna kan mötas. Vägarna är inte nödvändigtvis lika sannolika.
