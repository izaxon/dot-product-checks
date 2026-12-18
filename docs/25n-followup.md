# 25N · Låst efterprov av ringar som redan finns i bruset

[Första protokollet](25n-protocol.md)

I första serien gav 2 av 576 slumpstarter oavbruten tillväxt genom 4 096 steg. Båda hade redan vid starten en isolerad tänd ring med fyra ringnoder, ett löv vid framänden och en två länkar lång sidogren vid bakänden. Inga slumpstarter gav ett mötande par.

För att skilja en tillfällighet från en regel prövar vi följande förutsägelser på nya grafer. Det är ett efterprov av en hypotes som valts efter de första resultaten.

- En tänd komponent som är en enkel ring med minst fyra ringnoder och exakt ett sådant riktat mönster ska gå runt utan stopp. Om m är antalet ringnoder vid start, ska framänden återkomma till sin ursprungliga nod efter (m+2) gånger 1, 3, 7 och 15 egna framsteg. Vi använder en passiv observatör på ursprungsnoden. Ingen markering ges till regeln.
- En enkel tänd ring med exakt två sådana mönster vända mot varandra, med minst en vanlig nod mellan dem längs båda bågarna, ska ge huvudtestets sju vändningar.
- Använd 512 nya enkla, sammanhängande och triangelfria trevalenta grafer med 48 noder, grafnummer 1–512 och frö 4000000 plus grafnummer. Ge varje graf 2 048 oberoende dragningar av länkbitar med p = 1/2, i kantlistans ordning. Använd en ström per graf med frö 5000000 plus grafnummer. Totalt 1 048 576 bitstarter på 512 olika grafer. Ingen ny serie får läggas till för att hitta ett önskat utfall.
- Leta efter formerna i det ursprungliga tända delnätet. Kontrollera alla funna former med den fullständiga regeln och de verkliga kalla länkarna. Använd lokala steg inom den berörda komponenten. Detta är en sökning efter förutsagda startformer, inte en miljon fullständiga körningar. Särredovisa antal komponenter, bitstarter och fysiska grafer med träff. Sökningen efter två mönster avser först längder och placering, redovisa även de medriktade fallen.

En träff visar att mönstret kan finnas av slump vid start. Den visar inte att tillväxtregeln bygger det från något enklare.
