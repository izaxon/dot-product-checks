# 25N · Kan en bit per länk bära en gemensam rytm?

[Grundhypotes](foundation.md) · [25M](self.md) · [Låst huvudprotokoll](https://github.com/izaxon/dot-product-checks/blob/ca055faca8552ac870bdcfe70604e1d25bf8d6d0/docs/25n-protocol.md) · [Låst efterprov](https://github.com/izaxon/dot-product-checks/blob/b232a80a490580556c8068ce884613fbca58c691/docs/25n-followup.md) · [Härledningar](25n-math.md)

**Ja, om nätet redan har rätt förgreningar.** Två pulser färdas längs en ring. För varje steg förlänger de vägen bakom sig. När de möts vänder de och får gå hela den nya vägen. Därför behöver de tillsammans precis dubbelt så många framsteg till varje nytt möte. Ingen räknare i nätet håller reda på hur långt det är kvar.

Öppna [en-bit.html](en-bit.html) lokalt i webbläsaren. På GitHub kan du hämta filen med **Download raw file**. Den fungerar offline. Prova att låta bara en puls gå framåt och jämför med växlande förtur. Bilden visar den aktiva ringen ur tre utvalda slumpstarter. Cirkeln är ett sätt att rita länkarna. Regeln får inga koordinater.

## Vad kostar förenklingen?

Varje nod har tre grannar. Varje länk har en bit, tänd eller släckt. En puls består av två närliggande förgreningar längs en tänd väg. Den långa sidogrenen har två länkar, den korta en. Den korta ligger främst. Rollen som framände kan alltså flytta från nod till nod utan lagrat nodtillstånd.

[Regeln](../experiments/edge/law.cjs) känner igen denna form. Ett framsteg flyttar grenarna en plats och lägger till två noder, en på vägen och en som bara har släckta länkar. Antalet tända länkar ökar med ett. Vid ett möte vänder båda pulserna genom ett gemensamt lokalt byte av flera länkar. Vändningen är inbyggd. Talföljden för mötena följer av vägens tillväxt.

Vi behöver ingen gemensam klocksignal. Simulatorn väljer vilken tillåten händelse som utförs härnäst. Till skillnad från 25L tillåter vi en odelbar ändring av flera länkar vid mötet. Själva kopplingarna lagrar information och nätet får växa obegränsat. Försöket visar varken att lagringskostnaden är minimal eller att fysisk tid uppstår.

## Förberedda par

Vi prövade 68 kombinationer av ringlängd och avstånd, två slumpmässiga kompletteringar med släckta länkar per kombination och fyra sätt att ge förtur. Alla 544 körningar gav sju gemensamma vändningar på exakt förutsagda platser i följden av framsteg. Förgreningarna flyttade över ursprungliga noder i alla körningar.

| Förtur | Sju träffar enligt formeln | Båda gick framåt | Helt utan trianglar |
|---|---:|---:|---:|
| Bara A | 136/136 | 0 | 7 |
| Bara B | 136/136 | 0 | 9 |
| Växelvis | 136/136 | 136 | 20 |
| Slumpvis | 136/136 | 136 | 14 |

Alla grafer började utan trianglar. I 494 körningar skapades någon gång en triangel i det fysiska nätet. Regeln söker aldrig efter trianglar. De 50 återstående körningarna visar att de kan undvaras även under förloppet.

Med åtta noder på ringen och tre lediga platser framför pulserna blir antalet framsteg vid mötena 3, 10, 24, 52, 108, 220 och 444. Skillnaderna är **7, 14, 28, 56, 112, 224**. Räknar man också vändningarna som steg blir skillnaderna 8, 15, 29, 57, 113 och 225. Vilken aktivitet vi räknar spelar alltså roll.

## Kan det starta av sig självt?

På 192 startgrafer från 25M valde vi varje länkbit slumpmässigt vid tre sannolikheter för tänt. Vi körde tills inget mer kunde hända eller tills vi nådde 4 096 omskrivningar.

| Sannolikhet | Starter | Minst ett framsteg | Nådde stegtaket | Något möte |
|---|---:|---:|---:|---:|
| 25 % | 192 | 0 | 0 | 0 |
| 50 % | 192 | 54 | 2 | 0 |
| 75 % | 192 | 23 | 0 | 0 |

De 384 helt släckta eller helt tända kontrollerna stod stilla. Av de 77 starter som rörde sig stannade 75 efter högst sju steg. I de två övriga, med frön 2518062 och 2519021, fanns en ensam puls på en ring med fyra noder och tre grennoder. Den återkom till samma nod efter 6, 18, 42, 90, 186, 378, 762, 1 530, 3 066 och 6 138 egna steg i en förlängd kontroll. Även en ensam puls kan alltså visa fördubblade intervall. Den behöver en observatör som känner igen startnoden.

### Efterprov på nya nät

Vi sökte sedan efter de förutsagda startformerna i 1 048 576 bitdragningar på **512 nya grafer** med 48 noder vardera. Varje graf fick 2 048 dragningar med 50 % sannolikhet för tänt. Vi undersökte startlägena och simulerade de funna formerna. Flera starter delar samma fysiska graf.

| Form i det tända delnätet | Komponenter | Bitstarter | Grafer | Utfall |
|---|---:|---:|---:|---|
| Ensam puls | 4 961 | 4 950 | 511 | Alla gav fyra förutsagda återkomster |
| Motriktat par | 41 | 41 | 39 | Alla gav sju förutsagda möten |
| Medriktat par | 42 | 42 | 40 | Separat kontroll i högst 32 steg |

Det motriktade paret fanns alltså redan från början i ungefär **en av 25 600** bitstarter i detta urval. Sökningen gäller en bestämd ringform och säger inget om frekvensen av andra möjliga former.

Som extra kontroll lät vi hela nätet utvecklas i 4 096 steg med fyra slumpmässiga händelseföljder per motriktat par. Samtliga **164 av 164** följde förutsägelsen när vi räknade parets egna framsteg. Fördubblingen höll i **162 av 164** när vi räknade alla framsteg i nätet. På graf 421, dragning 20, hann en annan tänd komponent röra sig mellan mötena i två körningar. I en av dem blev de lokala mötestalen 1, 7, 19, 43 och de globala 2, 9, 21, 45. Det finns alltså en gemensam rytm för paret utan att hela nätet behöver följa den.

## Vad vi har lärt oss om grundhypotesen

[Beviset](25n-math.md) ger ett hinder för självorganisation. Om vi räknar enbart tända länkar bevarar varje steg både antalet ändar och antalet förgreningar. Även hur de hänger ihop bevaras om vi bortser från vägarnas längder. En ren ring kan därför aldrig bygga en sådan puls. I slumpförsöken hade de lyckade ringarna redan rätt struktur.

**Nästa test, 25O.** Tillåt lokala ändringar som kan skapa och ta bort förgreningar. Börja med tillstånd som saknar pulsmönstret. Mät om de själva bildar ett rörligt par som sedan klarar samma sju möten. Undvik att skriva in det färdiga paret som resultat av en enda operation.

## Reproduktion

Kör från projektroten på grenen `research/wave-flow`. Testat med Node.js 26.5.1 och Python 3.11.9. Beräkningarna och sidbygget använder standardbiblioteken och projektets egna moduler.

```sh
node experiments/edge/run.cjs
node experiments/edge/scan.cjs
node experiments/edge/audit.cjs
python experiments/edge/score.py
python experiments/edge/build.py
node experiments/edge/check.cjs
```

Sista kommandot kräver Playwright och Chromium. Ange vid behov sökvägen till Chromium i `CHROME_BIN`. Sidans tre fall testades offline vid 360 och 1 030 pixlars bredd. Omnumrering av noderna gav identiska resultatrader för alla 1 504 körningar i huvudserien inklusive kontroller. En ny körning återskapade samtliga fem CSV-filer byte för byte.

[Förberedda par](../experiments/edge/prepared.csv) · [Slumpstarter och kontroller](../experiments/edge/noise.csv) · [Funna komponenter](../experiments/edge/search.csv) · [Hela nät](../experiments/edge/whole.csv) · [Sammanställning](../experiments/edge/summary.csv)
