# 25L · En länk i taget

[Grundhypotes](foundation.md) · [25K](clock.md) · [Låst förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/438e4b2d5d83c61a6b7faa215dc24d7ffb8b3f67/docs/25l-protocol.md) · [Regel och härledning](25l-math.md)

**Två pulser kan behålla fördubblingen när varje nod fattar sitt beslut separat.** Från det speglade prismat räckte det att varje puls, innan den fortsatte, fick besked över en enda länk om att den andra hade vänt och säkrat sin väg tillbaka. Denna lokala väntan är införd i modellen.

[grannpost.html](grannpost.html) kör försöket i webbläsaren. Välj **Download raw file** på GitHub och öppna filen lokalt. Välj nyaste kanal först och jämför leverans 11, 12 och 13.

## Vad vi ändrade

I 25K kunde två mottagare läsa samma gamla grannskap och dela sig i samma händelse. Nu levereras ett meddelande till en nod åt gången. Noden kan dela sig själv, bilda tre nya hörn och skicka vidare till sina grannar. Inget meddelande hoppar över en nod. Kommunikationslänkarna behåller meddelandenas ordning i varje riktning.

Vi byggde en regel för de ringar av trianglar som uppstår från den här prismastarten. Varje triangel har två kanthörn och ett inre hörn som beviljar den första ansökan om tillträde. Vid ett möte vänder pulserna efter var sitt besked om att triangeln på andra sidan har brutits upp. Med kvittens väntar de dessutom på besked om att motparten har vänt och reserverat sin returväg. Utan kvittens kan en puls ge sig av så snart den egna vägen är klar.

### Samma mönster med ett nytt mått

Det gamla kravet på samtidiga vändningar är omöjligt när bara en nod får agera. Vi bestämde därför i förväg att vändningarna skulle ske på **två följande delningar**, en per puls. Andra meddelanden får levereras däremellan. De tio paren ska ligga vid (3, 4), (7, 8), (15, 16), …, (2 047, 2 048) utan extra vändningar. S räknar delningar och kan också läsas ur nodantalet som (N − 6) / 2. Ingen beslutsregel läser S.

## Huvudresultat

| Val av nästa kanal | Antal | Godkända utan kvittens | Godkända med kvittens |
|---|---:|---:|---:|
| Äldsta tillgängliga | 1 | 1 | 1 |
| Nyaste tillgängliga | 1 | 0 | 1 |
| Förtur för A:s eller B:s trafik | 2 | 2 | 2 |
| Lika chans för varje tillgänglig kanal | 64 | 59 | 64 |
| 90 procent förtur för äldsta | 32 | 32 | 32 |
| 90 procent förtur för nyaste | 32 | 0 | 32 |
| **Totalt** | **132** | **94** | **132** |

Med kvittens hade alla 1 320 vändpar också det lokala grafmotivet från 25K. Mellan två vändningar i samma par förekom upp till sex andra leveranser. Med nyaste kanal först gjorde A 1 364 delningar och B 684. Trots skillnaden kom varje vändpar på förväntad plats. I dessa körningar fanns som mest två väntande meddelanden per riktad länk.

Utan kvittens saknades en vändning på rätt plats i 38 fall. Vi avbröt enligt protokollet vid första avvikelsen. Därför vet vi inte om de senare hade återgått till en gemensam rytm. Ingen körning avbröts av tom kö eller leveransgränsen. Testerna är valda ordningar på ett och samma frö till grafen. Kvoten 94/132 är ingen generell sannolikhet.

### Varför räcker inte en aktuell bild av nätet?

Som kontroll beräknade vi också vart den gamla portregeln skulle skicka pulsen precis före varje enskild delning. I de godkända körningarna skilde sig detta val från meddelanderegelns i exakt 20 av 2 048 delningar per körning. Det visar att vi har ändrat dynamiken. I 25L kan en nod agera på sparad information från grannen även om grannens delning redan hunnit ändra nätet. Startroller, lokalt minne och reservationer är en del av kostnaden.

## Efterprov

- Alla leveransordningar fram till fjärde delningen prövades. Med kvittens klarade 348 av 348 det första paret. Utan kvittens klarade 434 av 520 det. Antalen möjliga förlopp skiljer sig eftersom kvittensen ändrar vilka meddelanden som kan skickas. Längre ordningar har inte samma sannolikhet som kortare under slumpmässiga val.
- En separat regel med **en bits nyttolast per meddelande och tolv lokala tillstånd** återgav besluten i alla 132 körningar med kvittens. Vi jämförde 820 911 leveranser, bland annat mottagare, port, delningar, puls och vändbeslut. Vi kontrollerade även samtliga 264 huvudkörningar efter omnumrering av noderna.
- [Härledningen](25l-math.md) förklarar varför varje passage fördubblar antalet återstående block oavsett vem som går mest, under antagandet att väntande meddelanden till slut levereras i ordning. Händelsernas fördelning mellan pulserna kan variera.

## Var vi står

Vi har ett nät som växer utan givna koordinater. Pulsers lokala förändringar styr varandras rörelse. Denna gemensamma rytm kan bevaras med skilda beslut och kommunikation mellan direkta grannar. Vi har flyttat samordningen till ett lokalt protokoll. Vi förutsätter fortfarande att meddelanden levereras, att en enskild delning är odelbar och att varje puls får vänta in sin granne vid mötet.

Det finns inget mått på sekunder. Vi har inte visat att en klocka uppstår spontant från godtyckliga nät, att modellerna i 25K och 25L är generellt ekvivalenta eller att regeln uppfyller hela H1. En skarp nästa fråga är om samma slags ringar och portroller kan bildas utan att väljas vid start.

## Reproduktion

Kör från rotmappen på research/wave-flow med Node.js och Python 3.11 eller senare. Beräkningarna använder standardbibliotek. Sista testet använder Playwright och Chromium, med valfri sökväg via CHROME_BIN.

```sh
node experiments/mail/run.cjs
node experiments/mail/audit.cjs
node experiments/mail/prefix.cjs
python experiments/mail/score.py
python experiments/mail/build.py
node experiments/mail/check.cjs
```

[Alla körningar](../experiments/mail/runs.csv) · [Sammanställning](../experiments/mail/summary.csv) · [Exempel per par](../experiments/mail/pairs.csv) · [Första mötet](../experiments/mail/trace.csv) · [Alla inledningar](../experiments/mail/prefix.csv) · [Kontroller](../experiments/mail/audit.csv) · [Källkod](../experiments/mail/)

I rådata betyder ack = 1 kvittens. D räknar leveranser, S delningar och A respektive B den egna pulsens delningar. turns listar delningarna där någon vände. maxBetween anger antalet mellanliggande leveranser som mest inom fullbordade par. diffA och diffB är antal avvikande portval vid direkt jämförelse med grafen före delningen. fail anger pass vid träff och missingTurn vid utebliven vändning. Två fullständiga körningar gav identiska CSV-filer.
