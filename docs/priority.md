# 25R · Kan länkarna själva bestämma turordningen?

[Grundhypotes](foundation.md) · [25Q](gradient.md) · [Låst protokoll](https://github.com/izaxon/dot-product-checks/blob/6b20669506ed19abf3e0749007e21d7d90c5c383/docs/25r-protocol.md) · [Bevis](25r-math.md) · [Interaktivt försök](lokal-ordning.html)

**Ja, i en begränsad mening.** Varje föreslagen ändring kan lokalt avgöra om den måste vänta. Många olika ordningar återstår. På 27 tidigare startlägen med 16 slumpföljder vardera lyckades nu alla 432 serier. Samma bitregel utan spärrar klarade noll. På nya nät från en enda tänd länk lyckades 1 895 av 196 608 körningar inom försöksgränserna.

Ladda ned [lokal-ordning.html](lokal-ordning.html) med GitHubs nedladdningsknapp och öppna filen direkt. Välj **Två grenar delar en nod**, avmarkera **Lämna grannens sista lediga nod**, välj **Tänd 10–12** och kör till slut. Jämför sedan med **Alla villkor**. Sidan innehåller de fullständiga valträden för två möten.

## Vad regeln får veta

Varje fysisk länk bär en bit. En puls känns igen på två intilliggande förgreningar med en lång och en kort gren. Den korta ligger främst. Vid ett möte ser man därför grenlängderna **2, 1, 1, 2** längs ringen. Antalet angränsande förgreningar är **1, 2, 2, 1**. När grenlängderna följer de talen pekar båda pulserna utåt.

25Q:s bitregel får ändra en entydig grens längd mot antalet angränsande förgreningar om en sådan granne har ett annat antal. Vi behåller den ömsesidiga entydigheten vid förflyttning. Tre nya, uttryckligen programmerade villkor begränsar [valen](../experiments/priority/rule.cjs).

- **F · fri ände.** Vanlig tillväxt, gallring och slutning kräver ett fritt löv inom två tända steg från en aktiv ändpunkt. En spets på en entydig gren som ingår i ett par är bunden. En tillåten grenförlängning räknas för sig.
- **V · vänta.** Ett pulspar av fästen får inte gå vidare om en gren behöver ändras inom två steg från något av fästena längs angränsande förgreningar. V1 använder ett steg.
- **R · reservation.** Låt bli en mörk nod om den är det enda återstående mörka alternativet för en annan kort gren som behöver förlängas vid ett angränsande fäste.

Inget extra minne skrivs i noderna. Ingen regel frågar efter mötesnummer, en hel ring eller nästa önskade graf. Simulatorn listar alla tillåtna händelser och väljer en likformigt. Vi har alltså fortfarande en yttre väljare och seriella uppdateringar. Framstegen är fortfarande flerlänksoperationer. Under själva vändningen ändras en bit åt gången.

## Tre frågor med olika nämnare

### 1. Är varje möjlig ordning säker vid ett möte?

Vi gick igenom hela valträdet för vart och ett av 189 sparade möten från samma 27 förlopp. De är beroende observationer. Alla nio regler hade minst en lyckad väg vid alla möten. Säkert betyder att **alla** tillåtna vägar ger rätt resultat efter fyra bitar. Medelchansen beräknas genom lika sannolikhet för varje nästa val och lika vikt för varje startläge.

| Villkor | Säkra möten av 189 | Medelchans per möte | Lyckade sjumötesserier av 432 |
|---|---:|---:|---:|
| 25Q utan tillägg | 0 | 15,85 % | 0 |
| F | 0 | 66,27 % | ej körd |
| V | 0 | 24,04 % | ej körd |
| R | 0 | 15,85 % | ej körd |
| F + V | 189 | 100 % | 432 |
| F + R | 0 | 66,27 % | 21 |
| V + R | 0 | 24,04 % | 0 |
| F + V1 + R | 0 | 66,27 % | 21 |
| F + V + R | 189 | 100 % | 432 |

Med alla villkor gav 14 möten endast en möjlig slutgraf, 21 gav två, 35 gav tre och 119 gav fyra. Vi jämför vilka namngivna länkar som lyser. Vi har inte klassificerat graferna upp till isomorfi. I **175 av 189** fall fanns alltså flera sätt att lagra samma utgående pulsform.

F och V räckte i denna samling. I ett [separat konstruerat fall](../experiments/priority/conflict.csv) med 14 noder konkurrerar två grenar om en nod. F och V ger då 2/3 chans att lyckas. R höjer den till 1. Med V1 och R samt F blir chansen 3/4.

### 2. Överlever rytmen sju möten?

Sista kolumnen gäller 27 första kontakter med samma 16 frön per graf som i 25Q. Kraven är samma växande ring, samma två grupper av grenbaser, 28 separata bitändringar, rörelse hos båda pulserna och sex positiva intervall som fördubblas exakt. Gränsen var 2 048 omskrivningar.

Bland 432 lyckade körningar med alla villkor fanns **431 olika följder av tändningar och släckningar** även när vi ignorerade vilka länkar som ändrades. Redan vid första mötet förekom alla sex ordningar med två tändningar och två släckningar.

I exempel 16 med elva ringnoder kan man välja mellan 96 lyckade vägar i första mötet. Sedan ser intervallen ut så här.

| Räknade händelser | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Förflyttningar | 7 | 14 | 28 | 56 | 112 | 224 |
| Även bitändringar | 11 | 18 | 32 | 60 | 116 | 228 |

Den exakta fördubblingen gäller förflyttningar. Varje möte kostar fyra extra steg. [Beviset](25r-math.md) förklarar båda raderna och visar varför den ena pulsen i princip kan få vänta hur länge som helst vid ensidiga val.

### 3. Kan ett sådant läge uppstå från en tänd länk?

Alla spärrar gällde från början på 24 576 nya graffrön med 18 till 28 noder i steg om två. Varje frö fick fyra slumpföljder med vardera av 25P:s två metoder för att sluta en väg. Vi krävde en första motriktad kontakt inom 64 steg och därefter samma sjumötestest. En ren ring har minst sex ringnoder och bara de två pulsernas fyra grenar som övrig tänd struktur. Möjlig betyder att de två korta grenarna kan få olika spetsar efter kortningarna.

| Slutning | Starter | Kontakt | Ren ring | Möjlig | Klar inom gränsen | Steggräns | Stopp |
|---|---:|---:|---:|---:|---:|---:|---:|
| Befintlig länk | 98 304 | 1 221 | 814 | 813 | 807 | 6 | 1 |
| Ny bro | 98 304 | 1 392 | 1 112 | 1 108 | 1 088 | 20 | 4 |
| Totalt | 196 608 | 2 613 | 1 926 | 1 921 | 1 895 | 26 | 5 |

Endast 107 rena ringar klarade även 25P:s starkare villkor. De 1 895 träffarna (0,964 %) kom från 1 793 olika graffrön. I 1 805 av träffarna hade grenar redan ändrats med bitregeln före mötet. Andelen gäller hela försöket med dess urval och gränser. Den kan inte jämföras direkt med 25Q:s annorlunda startprov.

**Separat efterprov.** De 26 avbrutna försöken kördes om med samma frön och gränsen 4 096. Alla 26 nådde målet, som mest efter 2 800 omskrivningar. De fem övriga rena ringarna saknade två förenliga val och fastnade. Det ursprungliga resultatet står kvar.

## Kontroller och slutsats

För första slumpfröet i varje gammalt startläge fick vi samma mätvärden efter omnumrering. Vi kontrollerade 756 enskilda bitbyten med oförändrade fysiska länkar. Vi prövade också 10 042 tillåtna eller blockerade förslag på nytt efter att ha skurit bort allt bortom åtta fysiska steg från förslaget. Alla gav samma beslut. I 6 755 kontroller blev grafen faktiskt mindre.

Resultatet stöder att det räcker att förbjuda lokalt oförenliga ordningar för att bevara en gemensam rytm i den här ringklassen. Det visar varken att villkoren är minimala eller att tid eller rum har uppstått ur ingenting. Ett naturligt 25S är att dela upp även själva förflyttningen i lokala delsteg och pröva om samma garanti överlever.

## Reproduktion

Kör från projektroten med Node.js och Python (testat med 26.5.1 och 3.11.9). Sista kommandot förutsätter Playwright och Chromium. Miljövariabeln CHROME_BIN kan peka på en lokal webbläsare. Sidan testades utan nät vid 360 och 1 080 pixlars bredd.

```sh
node experiments/priority/contacts.cjs
node experiments/priority/run.cjs
node experiments/priority/fresh.cjs
node experiments/priority/extra.cjs
node experiments/priority/audit.cjs
node experiments/priority/conflict.cjs
python experiments/priority/score.py
node experiments/priority/build.cjs
node experiments/priority/check.cjs
```

[Tabell](../experiments/priority/summary.csv) · [Valträdens resultat](../experiments/priority/contacts.csv) · [Serier](../experiments/priority/runs.csv) · [Nya starter](../experiments/priority/fresh.csv) · [Rena ringar](../experiments/priority/fresh_cases.csv) · [Efterprov](../experiments/priority/extra.csv) · [Kontroller](../experiments/priority/audit.csv)
