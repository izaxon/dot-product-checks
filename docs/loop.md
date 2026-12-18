# 25P · Från en enda tänd länk till en växande ring

[Grundhypotes](foundation.md) · [25O](sprout.md) · [Låst protokoll](https://github.com/izaxon/dot-product-checks/blob/97b010686e33c442fa2ca060c4acc0c5b3e25c90/docs/25p-protocol.md) · [Bevis och exakt efteranalys](25p-math.md)

**Ja, den slutna vägen kan bildas under körningen.** I ett fall såg vi hela följden i ren form. En enda tänd länk växte till en öppen väg. Två nybildade noder slöt vägen till en ring. Först därefter växte sidogrenarna ut, två pulser började röra sig och intervallen mellan deras möten fördubblades.

Vi började med ett fysiskt nät som redan hade kopplingar och cykler. Ingen aktiv ring var utpekad. Reglerna för att sluta vägen, flytta mönstren, förlänga vägen och vända vid möten är fortfarande inbyggda. Resultatet visar en möjlig ordningsföljd i modellen och säger inget om huruvida fysisk rumtid uppstår på detta sätt.

## Se vägen bildas

Hämta [sluten-vag.html](sluten-vag.html) med **Download raw file** på GitHub och öppna filen lokalt. Välj **Öppen väg** och sedan **Ett steg**. Sidan återger graf 52003864 i första körningen, vald efter försöket för att visa den tydligaste träffen.

| Regelsteg | Händelse |
|---:|---|
| 0 | Länken 4–17 är den enda tända av 30 fysiska länkar. |
| 4 | Vägen har sex noder. Ändarna 5 och 13 har ingen direkt länk men delar den mörka grannen 10. |
| 5 | Bron 5–20–21–13 sluter en ring med åtta noder. Noderna 20 och 21 är nya. Alla sidogrenar saknas. |
| 8 | En lång och en kort sidogren på de nya noderna ger den första läsbara pulsen. |
| 11 | Ett andra grenpar bildar en motriktad puls. Från och med nu är fortsatt rytm garanterad om förloppet fortsätter. |
| 15 | Första gemensamma vändningen, efter tre framsteg. |
| 462 | Sjunde vändningen, efter totalt 444 framsteg. Ringen har vuxit från 8 till 452 noder. |

Mötena inträffar efter 3, 10, 24, 52, 108, 220 och 444 framsteg. Mellanrummen är **7, 14, 28, 56, 112, 224**. Räknas även vändningsoperationerna blir mellanrummen 8, 15, 29, 57, 113 och 225. Rytmen avser mängden transport.

## Vad fick nätet göra?

Alla starter hade en enda tänd länk i ett slumpat, sammanhängande nät med tre grannar per nod. Varje odirigerad länk bär en bit. Det finns inga nodroller eller koordinater. Simulatorn väljer likformigt bland tillåtna lokala händelser.

[25O](sprout.md) kunde ansluta en ny nod eller gallra ett löv men bevarade antalet oberoende tända cykler. Vi lade till ett av två lokala val och lät alla gamla val fortsätta gälla. En ände är en nod med precis en tänd länk.

- **Befintlig länk.** Två ändar som redan är grannar kan tända länken mellan sig.
- **Ny bro.** Två ändar utan direkt kontakt som har en gemensam mörk granne kan kopplas ihop via två nya noder. De nya noderna sätts in på var sin släckt länk och binds samman. Tre länkar tänds i en enda operation. Alla noder behåller tre grannar.

[Regeln](../experiments/loop/rule.cjs) läser aldrig av om ändarna hör till samma aktiva komponent. Från en enda startlänk är de alltid i samma komponent. Därför ökar vart och ett av dessa val den aktiva cykelrangen med exakt ett.

## Huvudförsök

Vi använde 24 576 graffrön med 18, 20, 22, 24, 26 eller 28 noder. Fyra händelseföljder per graf och tre varianter gav 294 912 körningar. Samma startgraf, startlänk och händelsefrö återanvändes i jämförelsen. De fyra följderna på en graf delar kopplingar och startlänk.

| Utfall | Kontroll 25O | Befintlig länk | Ny bro |
|---|---:|---:|---:|
| Körningar | 98 304 | 98 304 | 98 304 |
| Sluten väg inom 64 steg | 0 | 51 685 | 86 887 |
| Slutning före rörelse och vändning | 0 | 49 298 | 84 006 |
| Graffrön med minst en slutning | 0 | 23 191 | 24 566 |
| Godkända serier med sju möten | 0 | 16 | 11 |
| Graffrön med godkänd serie | 0 | 16 | 11 |
| Därav första läsbara puls strikt efter slutningen | 0 | 7 | 3 |
| Därav helt grenfri ring vid slutningen | 0 | 0 | 1 |

**Det är lättare att skapa en ring än att få den att bära ett beständigt pulspar.** Bron gav fler slutningar. Vi har för få lyckade serier för att rangordna reglerna efter hur ofta de ger rytm. Den starkaste observationen gäller möjligheten att få alla steg i rätt ordning.

I 10 av de 27 godkända serierna syntes första läsbara pulsen strikt efter slutningen, i 5 samtidigt och i 12 redan innan. I 26 av 27 fanns sidogrenar när ringen slöts. Att en puls kan läsas av innebär inte att den kan gå framåt. Ingen godkänd serie hade rörelse eller vändningar före slutningen.

### Krav för godkänd serie

Vi krävde en enda ring med minst sex noder skapad före första rörelse eller vändning. Alla framsteg måste förlänga samma ring. Inom 64 steg och före första mötet måste nätet uppfylla [villkoret för fortsatt rytm](25p-math.md). Vi följde sedan samma två mönster genom sju gemensamma vändningar inom 2 048 steg. Båda skulle gå framåt mellan första och sjunde vändningen. Samtliga sex mellanrum skulle vara positiva och fördubblas exakt. Inga av de 27 serierna gav exakt fördubbling om alla regelsteg räknades.

Vi avbröt när kraven blev omöjliga att uppfylla, vid stillastående eller vid steggränsen. Andra geometrier och senare uppkomna rytmer kan alltså ha förbisetts. Resultaten gäller det låsta testet.

## Hur känslig var den renaste träffen?

Efter huvudförsöket räknade vi systematiskt på just graf 52003864. Vi krävde en enkel väg, en slutning utan grenar och sedan exakt sex vanliga tändningar som ger ett beständigt par. Med broregeln kunde 28 av de 30 olika startlänkarna nå detta tillstånd. Med likformigt vald startlänk och likformiga val bland alla lagliga händelser blir sannolikheten för denna snäva klass cirka **1 på 74 674** på den utvalda grafen. [Beräkning och begränsningar](25p-math.md) gäller denna efteranalys. Den är ingen oberoende skattning för nya nät.

## Reproduktion

Kör från projektroten på grenen `research/wave-flow`. Testat med Node.js 26.5.1 och Python 3.11.9.

```sh
node experiments/loop/run.cjs
python experiments/loop/score.py
node experiments/loop/audit.cjs
node experiments/loop/exact.cjs
python experiments/loop/build.py
node experiments/loop/check.cjs
```

Första kommandot skapar sex stora CSV-filer lokalt. De finns komprimerade i repot. I en ren kopia kan första kommandot hoppas över för att läsa arkiven. Sista kommandot kräver Playwright och Chromium. Ange vid behov sökvägen via `CHROME_BIN`.

Två fulla körningar gav identiska resultat i tio CSV-tabeller. Vi kontrollerade varje steg i alla träffar, inklusive en separat återvinning av ringen genom att skala bort löv. Vi kontrollerade tillåtna val, sammanhang, enkelhet, trevalens, antal tända länkar och cykelrang. Omnumrering gav identiska mätvärden. Visningen testades offline vid 360 och 1 080 pixlars bredd.

[Sammanställning](../experiments/loop/summary.csv) · [Träffar](../experiments/loop/hits.csv) · [Stegkontroll](../experiments/loop/audit.csv) · [Exakt efteranalys](../experiments/loop/exact.csv) · [Rådata och kod](../experiments/loop/)

**Nästa test, 25Q.** Pröva om en kortare lokal regel kan få rörelse och återkommande möten att överleva när den gemensamma vändningen tas bort. Ett bra första kontrollfall är att använda samma tillstånd precis före mötena i 25P och låta bara en ände åt gången ändra sin omgivning.
