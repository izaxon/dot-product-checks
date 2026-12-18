# 25O · När pulser föds

[Grundhypotes](foundation.md) · [25N](edge.md) · [Låst huvudprotokoll](https://github.com/izaxon/dot-product-checks/blob/82b3b3227ad9bf4902f783cb8fbd763ccddac7aa/docs/25o-protocol.md) · [Låst efterprov](https://github.com/izaxon/dot-product-checks/blob/b311461f8798b5bb3e45feb8a6502432f2f86c21/docs/25o-followup.md) · [Bevis](25o-math.md)

**Två pulser kan uppstå på en väg där det från början inte finns en enda förgrening.** Det hände sällan. I 7 av 10 240 körningar bildades ett par som rörde sig och vände tillsammans sju gånger med exakt fördubblade intervall. När paret väl nått ett visst tillstånd kan vi bevisa att mötena fortsätter så länge simuleringen går.

### Prova två framtider från samma start

Hämta [pulsstart.html](pulsstart.html) med **Download raw file** på GitHub och öppna filen lokalt. Välj **Sex tändningar**. Båda körningarna har samma nät, samma ursprungliga bitar och lika många nya tända länkar. I A bildar de två långa och två korta grenar i rätt ordning. I B bildar de tre grenar med en annan placering och utvecklingen stannar.

I A sker mötena efter sammanlagt 3, 10, 24, 52, 108, 220 och 444 framsteg. Mellanrummen blir **7, 14, 28, 56, 112, 224**. Välj sedan **Se trestegscykeln** och gå tre steg framåt. C visar ett annat nät där samma tillstånd återkommer utan förflyttning.

## Vad lades in från början?

Varje nod har tre grannar. Varje odirigerad länk bär en bit. En ring har tänts i förväg. Alla övriga länkar är släckta och den fysiska grafen är enkel, sammanhängande och triangelfri vid start. Ingen nod har en särskild roll. Varje nod på ringen har precis två tända länkar. Alla andra har noll. Därmed är både förgreningar och de riktade mönstren från 25N uteslutna vid start.

Vi behöll 25N:s rörelse, tillväxt och gemensamma vändning. Två [nya lokala val](../experiments/sprout/rule.cjs) får ändra en bit var. En tändning ansluter en mörk nod vid gränsen mot ett tillräckligt stort mörkt område. En släckning gallrar ett kort löv vid en ensam förgrening om lövets andra grannar är aktiva. [Protokollet](25o-protocol.md) anger de exakta villkoren.

Simulatorn väljer likformigt bland tillåtna händelser. Alla regler gäller hela tiden. Det finns ingen signal som växlar från att bygga till att röra sig. Riktningen läses ur ordningen mellan en lång och en kort gren. Rörelse och vändning är fortfarande föreskrivna lokala byten av flera länkar. Vändningen kräver en gemensam operation. Det som nu uppstår är den struktur som får dessa regler att börja verka.

## Huvudförsök

Vi använde samma 10 240 startgrafer i varje kolumn. Ringarna hade 6, 8, 12 eller 16 noder och det fanns 10, 14, 18, 24 eller 32 ytterligare noder. Varje kombination fick 512 frön. Varje rad anger antal körningar. En läsbar puls kan vara tillfällig eller blockerad.

| Händelse eller utfall | 25O | Utan gallring | Enbart 25N |
|---|---:|---:|---:|
| Förgrening bildades | 10 174 | 10 174 | 0 |
| Minst en gallring | 116 | 0 | 0 |
| Läsbart pulsmönster | 5 999 | 6 004 | 0 |
| Minst ett framsteg | 2 729 | 2 731 | 0 |
| Minst ett möte | 100 | 98 | 0 |
| Godkänd serie | **7** | **7** | **0** |
| Stannade utan fler möjliga val | 10 177 | 10 177 | 10 240 |
| Nådde 2 048 steg utan godkänd serie | 56 | 56 | 0 |

De sista tre raderna delar upp samtliga körningar. För godkänt följde vi samma korta löv och långa sidogrenar genom sju vändningar. Båda pulserna måste gå framåt under serien. De sex positiva intervallen mättes i parets sammanlagda framsteg. Alla sju träffarna kom från samma frön även utan gallring. I huvudserien krävde varje träff sex tändningar och noll släckningar. Vi har inget belägg här för att gallringen förbättrar träffchansen.

Ett särskilt motexempel visar varför transportkravet behövs. I graf 7618264 följdes nio tändningar av **2 039 vändningar utan ett enda framsteg**. Alla noder, länkar och bitar återkom exakt efter tre byten. Det är en återkommande lokal aktivitet utan växande väg.

## Hur mycket avgör händelseordningen?

Tre andra följder per lyckad graf gav först 0 av 21. Vi låste därefter ett större efterprov. De sju utvalda graferna gav 14, 6, 8, 7, 16, 2 respektive 6 träffar på vardera 1 024 nya försök. Totalt blev det **59 av 7 168**. Samma startgraf kan alltså lyckas igen, men de flesta händelseföljder leder någon annanstans.

Vi valde också tre lovande storlekar från huvudserien och tog nya graffrön. Alla hade 14 noder utanför ringen. Varje graf fick fyra händelseföljder.

| Ringnoder | Nya grafer | Träff på första följden | Träffar i alla fyra försöken sammanlagt | Grafer med träff | Grafer med minst två träffar |
|---|---:|---:|---:|---:|---:|
| 6 | 4 096 | 15 | 62 | 60 | 2 |
| 8 | 4 096 | 21 | 69 | 69 | 0 |
| 12 | 4 096 | 5 | 18 | 17 | 1 |
| **Totalt** | **12 288** | **41** | **149** | **146** | **3** |

Det ger 149 träffar under 49 152 körningar. De fyra körningarna per graf delar samma kopplingar. Området är utvalt efter huvudserien och frekvensen gäller detta urval. Den kan inte direkt jämföras med 25N:s sökning i oberoende länkbitar.

## Varför kan rytmen bli varaktig?

I de 7 ursprungliga, 59 upprepade och 149 nya träffarna med huvudregeln uppfylldes samma [tillräckliga villkor](25o-math.md) före första mötet. Villkoret härleddes i efterhand. Det ingår inte i simulatorns val.

- Det tända nätet består av en ring och exakt två motriktade pulser.
- Varje mörk nod har en granne med tända länkar. Den grannen får inte vara mellannod på någon av de två långa grenarna.

Då saknas plats för en ny tändning och ingen förgrening är ensam nog att gallras. Rörelsen bevarar dessa egenskaper. När pulserna går framåt lägger de till lika många nya platser bakom sig som de passerar framför sig. Det förklarar fördubblingen.

I alla 215 träffar fördubblades intervallen även i hela nätets framsteg. I ingen av dem fördubblades de om vi räknade alla regelsteg inklusive vändningarna. Det är en lag för transporten i modellen. Vi har inte visat att fysisk tid uppstår.

**Nästa gräns.** Tändningarna kan bara ansluta en ny nod. De kan aldrig sluta en ny väg. Antalet oberoende cykler i det tända nätet bevaras. För 25P är ett skarpt test att börja med öppna vägar, tillåta ett lokalt val som kan sluta en cykel och därefter kräva samma pulspar och sju möten utan att en ring placeras ut.

## Reproduktion

Kör från projektroten på grenen `research/wave-flow`. Testat med Node.js 26.5.1 och Python 3.11.9. Beräkningarna använder standardbiblioteken och projektets egna moduler.

```sh
node experiments/sprout/run.cjs full
node experiments/sprout/run.cjs old
node experiments/sprout/run.cjs uncut
node experiments/sprout/follow.cjs
node experiments/sprout/audit.cjs
python experiments/sprout/score.py
python experiments/sprout/build.py
node experiments/sprout/check.cjs
```

Sista kommandot kräver Playwright och Chromium. Ange vid behov sökvägen i `CHROME_BIN`. Sidan testades offline vid 360 och 1 030 pixlars bredd. Två körningar gav identiska sju CSV-filer. Alla 215 träffar och de sju träffarna utan gallring granskades stegvis mot en full sökning efter tillåtna val, kontroll av grafen och omnumrering. Kontrollen av period tre ingår i sidbygget.

[Huvudserie](../experiments/sprout/full.csv) · [25N](../experiments/sprout/old.csv) · [Utan gallring](../experiments/sprout/uncut.csv) · [Första omkörningar](../experiments/sprout/repeats.csv) · [Efterprov per graf](../experiments/sprout/orders.csv) · [Efterprovets träffar](../experiments/sprout/hits.csv) · [Stegkontroll](../experiments/sprout/audit.csv)
