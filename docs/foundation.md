# Kan samma lokala regel ge rum, vågor och flöden?

**Grundhypotes H1 · version 1 · 15 december 2026**  
[Granskning av försöken](evidence-audit.md) · [Litteratur och närliggande resultat](related-work.md) · [Nästa prövning](reduction-protocol.md)

Tänk att vi får reda på vilka delar av ett system som påverkar varandra, men aldrig var de ligger. Kan vi låta systemet utvecklas och sedan mäta oss fram till ett rum, se interferens och virvlar där och följa klumpar som rör sig och påverkar varandra? Hur mycket av detta måste vi lägga in från början?

## Vad vi försöker visa

> **H1.** Det finns en och samma lokala, energibevarande utvecklingsregel på ett nät av relationer utan givna rumskoordinater som i olika tillstånd eller skalgränser ger en mätbar geometri med effektiv dimension, våginterferens, transport med virvelbildning och långlivade lokaliserade paket som uppvisar tröghet och påverkar varandra genom de förändrade relationerna.

Detta är en **existenshypotes för en matematisk modell**. Vi har ännu inget fullständigt exempel. Ett positivt resultat skulle visa att mekanismen räcker under redovisade villkor. Unikhet, minsta möjliga informationsmängd och överensstämmelse med naturen kräver egna argument. Ett misslyckat försök utesluter den prövade modellen inom angivna villkor. Ett klassomfattande motbevis måste täcka hela den angivna klassen.

Hypotesen sammanfattar en riktning som vuxit fram under arbetet. Försöken till och med 23 var utforskande. De ska inte räknas som förhandsregistrerade bekräftelser av dagens formulering. Tid är tills vidare en given ordningsparameter. Om tid eller kausal struktur kan härledas får bli en senare fråga.

### Vad betyder en och samma regel?

- **Lokalitet.** Varje element uppdateras från ett fast antal grannskapssteg, oberoende av nätstorleken. En global invers, sortering eller optimering får användas för efteranalys. Används den under utvecklingen måste dess egen dynamik redovisas. Lokal koppling i kontinuerlig tid innebär inte automatiskt en strikt maximal signalhastighet.
- **Oberoende av namn.** Omnumrering av noder före utvecklingen ska bara numrera om resultatet. Koordinater och ritningar får användas efteråt. En given ring, orientering, cellstruktur eller förfinad sfär är information som ska räknas.
- **En mekanism.** Samma tillståndstyper, ekvation och dimensionslösa parametrar ska användas. Olika starter och mätningar är tillåtna. Att välja en vågekvation i en körning och en flödesekvation i nästa visar att de delar underlag. För H1 måste de observerade lagarna kunna härledas eller mätas ur samma utveckling. En dold omkopplare mellan fristående modeller uppfyller inte kravet.
- **Bokföring.** Skriv ned energin H, frihetsgraderna, alla källor och alla aktiva ingrepp. Visa dH/dt = 0 analytiskt i det slutna fallet. Följ numerisk drift och lösningsfel separat. Ström av norm, energiflöde och transport av virvelstyrka är olika mätningar.
- **Startvillkor.** Ange vad som valts med kännedom om önskat utfall. En utvald lösning kan visa möjlighet. Robust uppkomst kräver även ett redovisat urval av mindre förberedda starter och negativa kontroller.

**Starkare mål H1s.** Vågen och de observerbara relationerna ska kunna läsas ur samma minimala dynamiska tillstånd. Första konkreta kandidaten tillåter ett par reella tal per nod och inga oberoende kantvariabler. Att skriva z = x + iy med två reella tal avlägsnar ingen frihetsgrad. En sparad historik, klockfas, mask eller tabell räknas också. På sikt vill vi även ta bort den förutbestämda nätformen. En godtycklig graf utan koordinater kan redan innehålla nästan all rumslig information.

## Var står vi?

| Fråga | Nuvarande stöd | Vilket test skulle flytta gränsen? |
|---|---|---|
| A. Kan samma matematik bära flera beteenden? | Ja under villkor. 04–10 kopplar rotation, fas, bevarande och grafens operatorer. | Visa att en enda lokal tidsutveckling ger beteendena i skilda observerbara gränser. |
| B. Kan en våg forma sitt medium och skapa rörliga strukturer? | Ja i den kopplade modellen 12–16. Start, nät och extra kantvariabler spelar roll. 17–20 begränsar enkla rörelselagar. | Ta bort en mekanism i taget. Kontrollera transport, respons och samverkan på samma parametrar även utanför den valda ringen. |
| C. Kan relationerna identifieras utifrån? | I vissa fall. 07, 11 och 21–23 visar både rekonstruktion och exakt osynlighet. | Förutsäg svaret på en ny, undanhållen puls. Ange vad som kan identifieras upp till symmetri, med och utan återställning. |

C är ett eget kunskapsmål. Att en observatör kan läsa ut en okänd sfär visar inte hur sfären bildades. Att två observationer är otillräckliga säger inte heller hur många frihetsgrader den underliggande lagen måste ha.

## Den gemensamma matematiken och dess gräns

Välj tillfälligt riktning på varje kant. Låt D ta differensen mellan ändpunkterna och W vara en diagonal matris med positiva kantvikter. Då gäller

```text
L = Dᵀ W D
x* L y = Σ wᵢⱼ (xᵢ − xⱼ)* (yᵢ − yⱼ).
```

Högerledet är en viktad skalärprodukt mellan skillnader. Den förklarar varför samma geometri kan återkomma i en energiform, en vågfrekvens och en utjämningshastighet. En egenmod med egenvärde λ får fasfaktorn exp(−iλt) i vågmodellen och faktorn exp(−νλt) vid diffusion. I flödets Poissonproblem får samma mod vikten 1/λ när λ > 0.

Steget från denna identitet till H1 är stort. I [10](network.md) tillkommer ett riktat utbyte och lösningen av Lψ = ω. En positiv kvadratisk form anger inte ensam vilket håll som är medurs. Exempelvis kan en symmetri av oktaedergrafen byta två hörn i en given triangelyta och fixera det tredje. En helt antisymmetrisk skalär trippelvikt som är invariant under symmetrin måste vara lika med sitt negativa, alltså noll. Det gäller varje sådan triangel. En dynamisk fas eller ett tillstånd som bryter symmetrin kan bära informationen. Resonemanget gäller fasta, symmetriinvarianta triangelvikter.

Även diffusion kräver precision. På en ändlig sluten vågmodell med bevarad norm är strikt normförlust för hela tillståndet omöjlig. Om vi hävdar diffusion på stor skala ska vi visa vilken storhet som utjämnas, vad som döljs när vi medelvärdesbildar och vart energin tar vägen.

## Ett hinder som redan kan bevisas

**Begränsade vikter på en fast graf kan inte byta dess asymptotiska volymtillväxtdimension.** Detta ger en gräns för försöken 12–16 och nästa kandidat.

Låt alla kanter bestå och låt 0 < c ≤ w ≤ C < ∞ oberoende av tid och nätstorlek. Sätt kantlängden till 1/√w som i [12](feedback.md). Skriv d₀ för minsta antal hopp och dᵥ för minsta väg med dessa längder i ett fryst tillstånd. Varje väg med m kanter har längd mellan m/√C och m/√c. Minimering ger

```text
d₀/√C ≤ dᵥ ≤ d₀/√c
B₀(x, r√c) ⊆ Bᵥ(x, r) ⊆ B₀(x, r√C).
```

Om log |B₀(x,r)| / log r har ett gränsvärde för ett oändligt nät har den viktade versionen samma gränsvärde. I vår modell kan vi välja c = 1/2 och C = 3/2. En allt större dubbelring kan alltså få andra gångavstånd men behåller sin linjära tillväxt på skalor långt under ringens omkrets. På ett enda ändligt nät mättas bollarna. En lutning över några få steg kan ändras av vikterna.

En parallell kontroll gäller den **frysta** laplacianen. För varje x ligger x*Lᵥx mellan c och C gånger x*L₀x. Min–max-principen ger samma gränser för varje ordnat egenvärde. Följaktligen ligger spåret av exp(−tLᵥ) mellan spåren för L₀ vid Ct och ct. Detta är inte ett bevis om spridning i ett tidsvarierande medium. Spektral dimension, topologisk dimension och volymtillväxt måste mätas var för sig.

Bakgrund om tillväxt och spektral jämförelse finns i [litteraturöversikten, avsnitt 4](related-work.md).

**Konsekvens.** Om målet är att ändra tillväxtexponenten behöver vi tillåta något utanför denna klass, exempelvis ändrad konnektivitet eller vikter utan gemensam positiv undre gräns. Ingetdera garanterar framgång. Vi kan fortfarande undersöka lokal krökning och mätbar respons i dagens klass.

## Vad skulle räknas som framsteg?

| Delmål | Observation och jämförelse | Vad som skulle tala emot kandidaten |
|---|---|---|
| Geometri | Härled grannrelation eller avstånd med en sond. Förutsäg en annan sond, vid annan fas eller från ny nod. Mät dimension över växande nät och redovisa den obearbetade grafens värde. | Avståndet kräver facit, olika sonder kräver oförenliga vikter eller dimensionen följer helt av konstruktionen. |
| Våg | Mät en fasberoende korsterm mot två enkelstarter. Kontrollera gränsen vid liten amplitud. | En additiv intensitetsmodell förklarar hela signalen. |
| Virvelflöde | Definiera orienterade slingor och cirkulation. Följ virveltransport, energiutbyte mellan skalor och avvikelse från en vald flödeslag vid förfining. Jämför med passiv transport. | Enbart spridning, pålagd rotation eller en ström utan självständig virveldynamik. |
| Paket och tröghet | Mät koncentration, varaktighet, formöverlapp och svar på motsatta små impulser. Ta med alla starter. | Frysning, linjär spridning eller byte mellan toppar förklarar rörelsen. |
| Samverkan | I ett fält jämförs liveutveckling med uppspelad ostörd koppling. Variera fas och avstånd. | Skillnaden försvinner vid förfining eller förklaras helt av vanlig interferens. |

## Arbetsordning

1. **Försök 24A** prövar bara om långlivad koncentration överlever utan självständiga kantoscillatorer. [Protokollet](reduction-protocol.md) låser mätning, kontroll, frön och beslut före körning.
2. **Därefter** går en fungerande kandidat vidare till respons och enfältsinteraktion. Om den faller, skilj förlorat minne från ändrad startenergi och ändrad respons. Dokumentera den fallna versionen innan någon ny regel läggs till.
3. **Separat spår för rum och flöde.** Pröva oregelbundna nät och jämför med passiv transport. Redovisa varje antagande som tillför dimension, orientering eller en icke-lokal lösning. Gör inga anspråk på storskalig dimensionsändring i den begränsade viktklassen.
4. **Vilande mätspår.** Tomografi utan återställning är fortfarande intressant. Den får ett eget protokoll när frågan om nödvändiga tillstånd är klarare.

Ändras ett mål, mätetal eller villkor ska nästa version ange datum, vilket resultat som motiverade ändringen och hur den gamla versionen klarade sitt eget test. Ett negativt resultat ska ligga kvar.
