# 25Q · Kan två pulser vända utan ett gemensamt beslut?

[Grundhypotes](foundation.md) · [25P](loop.md) · [Låst huvudprotokoll](https://github.com/izaxon/dot-product-checks/blob/d5bd2acf5a5d6fa55092a5d162e375b50bcfb637/docs/25q-protocol.md) · [Låsta efterprov](https://github.com/izaxon/dot-product-checks/blob/15a9f27bda0b32c9268376e66fa4f942b6253b32/docs/25q-followup.md) · [Bevis](25q-math.md)

**Ja, två lokala grenbyten kan ersätta den gemensamma vändningen.** Med ett krav på ömsesidig entydighet lyckades alla 432 slumpkörningar från första mötet. Slutläget efter bytena är exakt detsamma som i 25P, ända ned till varje namngiven länk.

**En bit i taget är en svårare fråga.** Det gick att genomföra sju möten på alla 27 kontaktgrafer genom att välja ordningen utifrån. Ingen av 864 slumpkörningar med bitregeln klarade hela serien. Att en följd av lokala val är möjlig räcker alltså inte för att förklara hur nätet skulle välja den självt.

## Prova ett möte

Hämta [grenbyte.html](grenbyte.html) med **Download raw file** på GitHub och öppna filen lokalt. Sidan visar första mötet i 25P:s graf 52003864. Välj mellan alla tillåtna nästa steg. Den gröna knappen använder hela trädet av möjliga fortsättningar för att hjälpa dig. Den är en observatör och ingår inte i regeln.

Välj gärna **Byt två grenar**, gör ett byte och stäng sedan av **Kräv ömsesidig entydighet**. Då kan en puls ge sig av innan den andra har vänt.

## Vad ändrades?

Varje puls bär en lång och en kort gren. Den korta ligger främst. När två pulser möts ser observatören fyra grenar med längderna **2, 1, 1, 2** längs ringen. De sitter på fyra intilliggande förgreningar. De två mittersta förgreningarna har två andra förgreningar som grannar. De yttersta har bara en var.

Vi tog bort den gamla gemensamma vändningen. Då stannade samtliga 189 undersökta möten. Vi prövade tre sätt att låta längden följa antalet angränsande förgreningar. Inget av tilläggen letar efter ett möte eller läser en riktning.

| Regel | En lokal ändring |
|---|---|
| Bit | Korta eller förläng en gren genom att släcka eller tända en enda länk. |
| Spets | Flytta den yttersta noden från en längre gren till en kortare på den tätare sidan. Flytta en släckt kontakt tillbaka. |
| Byte | Om en längre gren sitter glesare än en kortare granne, byt grenarnas fästen. |

För Bit krävs att en angränsande förgrening har annan täthet. För Spets och Byte jämförs två intilliggande förgreningar. I alla fallen är målet för mätningen **1, 2, 2, 1**. Då pekar båda pulserna utåt.

Vid vanlig rörelse måste den korta sidan kunna identifiera den långa. Vi prövar också **ömsesidig entydighet**. Den långa sidan måste då ha exakt en kort partner för att paret ska få gå framåt. Villkoret lägger inte till någon förtur. Bildandet av grenar, gallringen, slutningen av vägen samt själva rörelsen och tillväxten finns kvar från 25P. En bit i taget gäller bara omfördelningen.

## Följden av lokala val avgör

Vi återskapade sju kontaktlägen från vardera av 25P:s 27 lyckade körningar. Lägena är besläktade. För varje enskilt möte räknade vi samtliga tillåtna förlopp fram till fullbordad omfördelning eller första avvikelse. Därefter körde vi från vart och ett av de 27 första mötena med 16 slumpordningar per variant.

| Regel | Ömsesidighet | Möjligt av 189 | Lyckas i alla ordningar av 189 | Medelchans vid ett möte | Sju möten av 432 |
|---|---|---:|---:|---:|---:|
| Bit | Nej | 189 | 0 | 14,16 % | 0 |
| Bit | Ja | 189 | 0 | 15,85 % | 0 |
| Spets | Nej | 168 | 0 | 58,76 % | 0 |
| Spets | Ja | 168 | 165 | 88,54 % | 1 |
| Byte | Nej | 189 | 0 | 50 % | 2 |
| Byte | Ja | 189 | 189 | 100 % | 432 |

Medelchansen avser likformigt val bland händelser i varje steg, följt av lika vikt för varje ursprungligt kontaktläge. Den kan inte upphöjas till sju för att förutsäga hela serien för Bit eller Spets. De ändrar även vilka kontakter som är tillgängliga vid senare möten.

Ett godkänt förlopp måste bevara de två grupperna av grenbaser och samma ring. Båda grupperna ska förflytta sig mellan första och sjunde mötet. De sex positiva intervallen ska fördubblas exakt i antalet framsteg. Ett för tidigt framsteg eller en annan händelse som bryter denna följd räknas som avvikelse. Vi säger inget om andra rytmer som kan bildas senare i ett avbrutet försök.

### Varför fungerar Byte?

Efter det första bytet finns på ena sidan en lång gren med en kort gren på vardera sidan. Utan ömsesidighet kan den ena pulsen gå direkt. Då finns två lika sannolika val. Med ömsesidighet måste den vänta eftersom den långa grenen har två möjliga partner. Det enda återstående valet är att den andra sidan byter plats på sina grenar. Båda ordningarna ger exakt den gamla vändningen. [Härledningen](25q-math.md) gäller hela den prövade klassen av rena ringar med 25P:s tillräckliga villkor.

### Vad visade försöket med en bit i taget?

Ett riktat efterprov hittade en enkel konstruktion. Släck först de två yttersta spetslänkarna. Undersök sedan om de två korta grenarna kan nå varsin mörk nod. De behöver **två olika noder**. Det räckte i alla 189 kontaktlägen. De släckta länkarna finns kvar och kan användas igen när de korta grenarna nästa gång ska bli långa. [Beviset](25q-math.md) visar varför en fungerande följd kan fortsätta utan övre gräns.

Vi spelade upp sju möten på var och en av de 27 startgraferna med en extern väljare som samordnade bitvalen och lät pulserna turas om att gå. Samtliga 756 bitändringar verifierades var för sig. I 8 264 av 11 214 framsteg fanns även andra typer av tillåtna händelser. Den styrda ordningen gör en viktig del av arbetet.

## Från en enda tänd länk

På de 27 tidigare utvalda starterna med samma slumpfrön gav Byte med ömsesidighet 24 lyckade serier. I 23 av de 27 fallen var grafen vid första kontakten exakt samma som tidigare. De fem övriga regelvarianterna gav inga godkända serier från dessa enskilda startfrön. Det rör sig om ett litet urval valt efter 25P:s utfall.

I ett separat efterprov med Byte och ömsesidighet började vi om från en enda tänd länk på 24 576 nya graffrön med fyra händelseföljder och två sätt att sluta vägen. Första motriktade kontakt måste infalla inom 64 steg och uppfylla 25P:s tillräckliga villkor.

| Slutningsregel | Körningar | Kontakt som klarade villkoren | Sju möten inom 2 048 steg från kontakt | Ytterligare träffar med höjd gräns |
|---|---:|---:|---:|---:|
| Befintlig länk | 98 304 | 82 | 77 | 5 |
| Ny bro | 98 304 | 52 | 49 | 3 |
| **Totalt** | **196 608** | **134** | **126** | **8** |

Alla åtta återstående fall hade klarat sex möten när steggränsen nåddes. Med exakt samma frön och en separat utökning till 4 096 steg klarade de sju. Den längsta serien krävde 3 164 steg. I 87 av de 126 ursprungliga träffarna hade grenbyten skett redan före första kontakten. Regeln används alltså även när strukturen håller på att bildas. Urvalsvillkoren skiljer sig från 25P.

## Slutsats och nästa fråga

Det går att ersätta det gemensamma beslutet med två lokala åtgärder. Båda kan göras först. Det är en förenkling av samordningen. Den robusta varianten har fortfarande samma sammanlagda omkoppling som förut. Själva framsteget kräver flera samtidiga länkändringar och är fortfarande programmerat.

**25R** bör pröva om en lokal regel kan välja de två skilda noderna i bitförsöket och skydda ändringarna från konkurrerande aktivitet. Mät både fortsatt rytm och kostnaden i ytterligare minne, räckvidd eller förtur. Använd samma slumpmässiga val som nu och håll den externa väljaren utanför modellen.

## Reproduktion

Kör från projektroten på grenen `research/wave-flow`. Testat med Node.js 26.5.1 och Python 3.11.9.

```sh
node experiments/gradient/contact.cjs
node experiments/gradient/run.cjs
node experiments/gradient/direct.cjs
node experiments/gradient/fresh.cjs
node experiments/gradient/extra.cjs
node experiments/gradient/audit.cjs
python experiments/gradient/score.py
node experiments/gradient/build.cjs
node experiments/gradient/check.cjs
```

Sista kommandot kräver Playwright och Chromium. Ange vid behov sökvägen via `CHROME_BIN`. Sidan testades offline vid 360 och 1 080 pixlars bredd. Två körningar gav identiska sju datatabeller före sammanställning. Båda möjliga ordningarna för Byte kontrollerades också med omnumrerade noder.

[Sammanställning](../experiments/gradient/summary.csv) · [Kontakter](../experiments/gradient/contacts.csv) · [Serier](../experiments/gradient/runs.csv) · [Tidigare starter](../experiments/gradient/starts.csv) · [Riktade bitföljder](../experiments/gradient/directed.csv) · [Nya starter](../experiments/gradient/fresh.csv) · [Kontaktfall](../experiments/gradient/fresh_cases.csv) · [Utökad gräns](../experiments/gradient/extra.csv)
