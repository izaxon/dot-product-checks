# 25J · Kan två pulser hitta takten igen?

18 december 2026 · [Grundhypotes](foundation.md) · [25I](twin.md) · [Låst protokoll](https://github.com/izaxon/dot-product-checks/blob/ce0e31e971bfa28611ba5f4ca0f35e81ea817c85/docs/25j-protocol.md) · [Bevis](25j-math.md)

**Ja, i ett särskilt fall.** När vi delade en extra nod före start vände bara den ena pulsen i steg 2. Från steg 5 vänder de tillsammans för alltid vid 5, 11, 23, 47, 95, … i modellen. Körde vi dem var för sig på samma startgraf vände båda vid varje steg under hela mätningen.

Denna återhämtning inträffade i två spegelvända starter. En ren tidsförskjutning gav ingen återhämtning enligt det strikta förhandskravet. Ett efterprov visade däremot en andra sorts gemensam rytm.

![Två pulser efter en extra delning och deras ensamkontroller](rytm.png)

Välj [rytm.html](rytm.html) och **Download raw file** på GitHub. Öppna den nedladdade filen för att jämföra alla 829 körningar utan nätanslutning. Logaritmisk skala gör det lätt att se en fördubbling. Exakta vändtider finns under diagrammet.

## Vad vi prövade

Vi började på prismat i 25I med två tända riktningar, 0→1 och 4→5. Ingreppet var antingen en paus för B medan A gick vidare eller en extra delning av en nod till en triangel. En vilande puls följde sin ärvda länk när nätet ändrades. Efter ingreppet fick båda den vanliga gemensamma uppdateringstakten. Varje försök jämfördes med två ensamkörningar på exakt samma graf vid återstarten.

- **512 pauser** efter 0 till 31 gemensamma steg med alla pauslängder 1 till 16. Alla riktningar var lediga vid återstarten av B.
- **284 extra delningar** efter 0, 2, 4, 8, 16 eller 32 steg. Varje nod prövades separat.
- **33 ostörda kontroller** för samtliga starttider. Alla följde 25I exakt.

Vi mätte 2 048 gemensamma steg efter varje ingrepp. En godkänd följd krävde minst fem på varandra följande gemensamma vändningar med exakt fördubblade mellanrum, första mellanrummet minst två steg, utan extra eller saknade vändningar till slutet. **Återhämtning** krävde dessutom en tidigare vändning hos bara den ena pulsen. För att tillskriva den ömsesidig påverkan skulle båda avvika från sina ensamkontroller, kontrollerna tillsammans missa kravet och pulserna aldrig dela ändnod.

## Förhandsbestämda resultat

| Utfall | Paus | Därav kontaktfria | Extra delning | Därav kontaktfria |
|---|---:|---:|---:|---:|
| Återhämtning efter olika beslut | 0 | 0 | 2 | 2 |
| Ny exakt rytm utan tidigare skillnad | 168 | 69 | 0 | 0 |
| Ostörd vändserie | 0 | 0 | 22 | 22 |
| Båda fortsätter utan att vända | 54 | 54 | 0 | 0 |
| Båda vänder i varje steg | 0 | 0 | 0 | 0 |
| Annan identisk serie | 14 | 0 | 20 | 20 |
| Olika serier utan exakt återhämtning | 276 | 207 | 240 | 134 |
| **Totalt** | **512** | **330** | **284** | **178** |

Kontaktfri betyder fyra olika ändnoder vid alla 2 049 mättillfällen. Alla 192 störda par med godkänd fördubbling avvek på båda sidor från ensamkontrollerna. Inget av deras kontrollpar klarade fördubblingen. I de 168 pausfallen hade pulserna lika vändserier från återstarten. Ett försprång vid återstart är alltså inte samma sak som en observerad skillnad i vändbeslut.

De två strikta fallen kom av att dela 3 eller 6 före första steget. De är samma mekanism under spegling och ger ett existensexempel. **Ingen av de 278 extra delningarna efter att den ursprungliga rytmen börjat gav strikt återhämtning.** Vi har därför begränsat stöd för att en redan etablerad rytm skulle reparera sig efter en störning.

## Vad avgjorde det första olika beslutet?

När nod 3 delats i förväg vänder båda i steg 1. B:s delning av 5 bryter då triangeln vid 4. A ser i steg 2 exakt två grannar som ingår i trianglar och fortsätter. Utan B hade det varit tre, vilket hade fått A att vända. B ser bara en sådan granne och vänder. Tre steg senare har de byggt två lika långa kedjor förbundna i båda ändar. Om endera pulsens senaste delning utelämnas inför steg 5 fortsätter den andra i stället för att vända. [Lokala vägval och bevis](25j-math.md).

## Efterprov · den andra rytmen

Ge A fyra stegs försprång från start. Vid första gemensamma steget vänder endast B. Därefter vänder båda vid samma steg utan att dela ändnod.

| Gemensam vändning | 4 | 9 | 19 | 38 | 76 | 151 | 301 | 600 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Steg till nästa | 5 | 10 | 19 | 38 | 75 | 150 | 299 | 598 |

Det är lätt att förbise skillnaden mellan 19 och 20. I ena änden av varje kedja finns en förbindelse till den andra kedjan. Där får pulserna varandra att vända. I motsatt ände har de var sitt lokalt stopp. Då vänder de ett steg tidigare, även om den andra pulsens senaste delning tas bort.

Vi letade efter minst fem gemensamma avslutande vändningar efter olika beslut bland pausfallen som missade förhandskravet. Fyra fall hade denna växling, med (steg före paus, pauslängd) lika med (0, 4), (1, 3), (3, 7) och (7, 15). Endast det första var kontaktfritt. De fyra ligger kvar bland de 276 fallen utan exakt återhämtning.

### En gemensam matematisk struktur

Låt g vara antalet steg mellan två vändningar. Nästa mellanrum är **2g om pulserna just färdats från en förbindelse och 2g−1 om de färdats från ett stopp**. Förbindelser i båda ändar ger exakt fördubbling. Ett stopp och en förbindelse ger växlande mellanrum. [Härledningen](25j-math.md) gäller när kedjevillkoren är uppfyllda.

Vi kontrollerade grafen vid första vändningen i respektive följd. Alla 225 exakta fall, inklusive 33 kontroller, hade kedjor med två förbindelser. De fyra extra fallen hade ett stopp och en förbindelse. Detta är en förklaring i efterhand. Vi har ingen allmän regel för vilka starter som bygger kedjorna.

Både delningen av 3 och pausen på fyra steg kördes vidare till 32 768 steg. Alla vägval kontrollerades. Vid vardera av 13 gemensamma vändningar i respektive följd kontrollerades också kedjorna och ett ingrepp på en sida i taget. Båda körningarna kunde återställas till graf och riktningar vid återstart efter omnumrering. [Kontroll per vändning](../experiments/phase/witness.csv).

## Vad detta säger om grundhypotesen

Nätet kan bära en gemensam rytm utan ett stegtal i vägvalsregeln. Hela nätet behöver inte ha spegelsymmetri. Lika långa lokala kedjor och deras ändar räcker. Mätningen avser vändningar, inte fullständig synkronisering av alla tillstånd. Pulserna, det gemensamma tidssteget och störningarna är införda. Resultaten visar varken uppkomsten av fysisk tid eller allmän stabilitet. Startfallen är ett ändligt urval med symmetrier.

En möjlig nästa prövning är att förutsäga vilka störningar som leder till lika långa kedjor **innan** den första gemensamma vändningen, med ett separat urval för test.

## Reproduktion

Från rotmappen på research/wave-flow med Node.js och Python 3.11 eller senare. Beräkningen använder standardbibliotek. Sista kommandot för skärmbild och gränssnittstest kräver även Playwright och Chromium. CHROME_BIN kan ange webbläsaren.

```sh
node experiments/phase/run.cjs
python experiments/phase/score.py
node experiments/phase/witness.cjs
node experiments/phase/audit.cjs
python experiments/phase/build.py
node experiments/phase/check.cjs
```

[Vändtider](../experiments/phase/turns.csv) · [Klassificering](../experiments/phase/scores.csv) · [Kedjor](../experiments/phase/chains.csv) · [Källkod](../experiments/phase/)

Nyckeln är kind, s och p för ingrepp, antal steg före ingreppet och pauslängd eller nodnummer. contact är första gemensamma ändnodens tid, tomt betyder kontaktfri. I a, b, soloA och soloB skiljer snedstreck vändtiderna åt. Bindestreck anger ett slutet intervall och ett tomt fält inga vändningar. start är första steget i längsta godkända avslutningen. strict kräver samtliga återhämtningskontroller. Python söker bakåt och den separata JavaScript-kontrollen prövar möjliga startpunkter framåt.
