# 27A–P och 28A · Vågen väljer grannar

[Öppna filen med försöket](vagen-valjer-grannar.html) · [Mätningar](27-measurements.md) · [Matematik](27-math.md) · [Ett isolerat byte](28-result.md) · [Reproduktion](27-reproduce.md) · [Kod och data](../experiments/elastic/)

**Vågen kan ordna om ett givet nät så att dess egen rörelse avslöjar en nästan tvådelad struktur.** Vi behöver varken ange grupperna, placera noder i ett rum eller lägga in par i motfas. Ett lokalt val av vilka byten som tillåts är avgörande. Vi ser fortfarande ingen övertygande väg till långlivade rörliga paket i dessa försök.

## Vad är det enkla i modellen?

Varje nod har två reella tal, som tillsammans kan beskrivas som en liten pil. På en väg a–b–c–d får a och d byta plats som grannar till b och c. I den förenklade modellen D kan det ske utan energihopp när två skillnadspilar står vinkelrätt mot varandra. Den ena är skillnaden mellan a och d, den andra mellan b och c.

Om alla sådana byten accepteras i den ursprungliga vågmodellen R ändras nästan alla grannar, men nätets typiska avstånd ändras knappt. I D+ accepterar vi bara byten där de fyra nodernas sammanlagda kvadrerade förändringstakt ökar. [En exakt identitet](27-math.md) visar att detta samtidigt minskar olikheten mellan grannarna till samma nod. Där ligger förklaringen till att två grupper gynnas. Vi har valt en riktning i regeln. Det kostar information om vilken graf systemet kom ifrån.

## Vad avslöjar vågen?

I 27P startade vi med slumpade amplituder och faser på 256, 1024 och 2048 noder. Hälften hade två grannar och resten fyra. Avläsaren ser bara två vågbilder. Den delar in noderna i två grupper och därefter räknar vi hur många länkar som går mellan grupperna.

| Minst 95 procent mellan grupperna | Vanlig D+ | Med hänsyn till antalet grannar |
|---|---:|---:|
| Vid första avläsningen | 0/36 | 36/36 |
| Vid ny avläsning långt senare | 0/36 | 36/36 |
| Gamla grupper på den senare grafen | 0/36 | 7/36 |

[En strängare numerisk kontroll](../experiments/elastic/guard_transfer.csv) bevarade båda resultaten 36/36 och gav 5/36 för prognosen. Bland enbart nytillkomna länkar i ursprungsprovet gick 41,1 procent mellan de gamla grupperna och 96,1 procent mellan de senare avlästa grupperna. **Vi kan läsa av en egenskap hos nätet. Vilka enskilda noder som blir grannar är mycket svårare att förutsäga.**

I [28A](28-result.md) gav vi två kopior exakt samma våg och ändrade bara ett länkbyte. Den nya kopplingen blev lättare att läsa av i vågen. Vid strängare numerisk kontroll missades dock kravet på en av tre storlekar. Se även [de exakta lokala svängningarna](27-modes.md) och varför de inte räcker för partiklar.

## Beslut för grundhypotesen

[H1](foundation.md) är öppen. Vi har en lokal återkoppling i båda riktningarna mellan våg och nät. Vi tillför fortfarande startgraf, antal grannar, kontinuerlig tid och en riktad regel. Ingen effektiv dimension har etablerats. I 60 långa D+-försök klarade inte ens de sju starkaste noderna tillsammans koncentrationskravet under tillräckligt lång tid. Tröghet, möten mellan bestående paket och virvelflöde enligt samma lag återstår.

Nästa avgörande fråga är om samma lokala mekanism kan bevara en koncentration när dess bärare byts ut. Kräv först lång livslängd, följ sedan transport av intensitet och kontrollera att den kan skiljas från ren omkoppling av nätet. Behåll slumpstarter och jämför med en fryst kopia.