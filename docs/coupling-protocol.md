# 24C · Kan en vågkoncentration påverka en annan utan kantminne?

**Protokoll v1, 16 december 2026.** Villkoren fastställs före mätning. Bygger på [15](interaction.md), [24A](reduction.md) och [24B](impulse.md).

## Hypotes och nolltest

Vi prövar om en lokal fasändring i ett paket påverkar transporten i ett annat genom den momentana viktlagen R. En enda komplex amplitud per nod utvecklas. Platserna A och B används för beredning och mätning. De får inga separata dynamiska identiteter eller inbördes krafter.

Om vikterna är föreskrivna och gemensamma för alla faser blir utvecklingen linjär även för tidsberoende vikter. Med start z = b + exp(iφ) a blir lösningen u(t) + exp(iφ) v(t). Varje kvadratisk observation med fasoberoende koefficienter har då formen c₀ + c₁ cos φ + s₁ sin φ. Detta gäller även tidsintegrerade strömmar genom fasta kanter. En andra harmonisk i fasen är alltså förbjuden i den klassen. Den slutsatsen gäller inte en flyttbar mätregion eller en kvot med varierande nämnare.

## Beredning

Använd dubbelringen med 96 tvärpar, alla 192 noder och g = 12. För ett enda paket tas den reella jämviktsprofilen från [15](../experiments/interaction/model.py), beskuren till radie 3 och omnormerad till kvadrerad norm ett. Fördela den med motsatta tecken och faktorn 1/√2 på de två ringarna. Summera två sådana profiler i samma fält, vid A = 0 och B = d. Total kvadrerad norm är två. Vrid endast A med φ = 2πk/32 för k = 0,…,31. Ingen kant berör båda stöden. Kontrollera identisk startintensitet, energi och noll initial ström. Följ till t = 20 med prov varje 0,25.

**Huvudfall** är d = 12 vid T = 10. Övriga avstånd 10, 16, 20 och 24 är sekundära. Upprepa d = 12 även med beskärningsradie 5. För mätningen används alltid sju platser.

## Kontroller

- R följer vågen lokalt, med q cosh²q = 6|zᵢ − zⱼ|² och vikt 1 − ½ tanh q. Ingen självständig kantvariabel lagras.
- P spelar vid varje RK4-delsteg upp alla vikter från den ostörda R-körningen med φ = 0 för samma beredning. Interferens är möjlig. Ingen vikt kan reagera på ändringen av φ.
- Pᵦ spelar endast upp vikterna för kanter med minst en ändpunkt inom tre steg längs ringarna från B, inklusive tvärkanter. Övriga kanter är levande. Jämförelsen med R testar om återkoppling i mottagarområdet spelar roll. Pᵦ är fortfarande olinjär utanför området.
- Bryt i en egen kontroll vid d = 12 båda ringarna mitt i båda luckorna. Utan förbindelse får ingen fasändring påverka mottagaren. Kontrollera även att R och P sammanfaller vid φ = 0.

## Primärt mått och beslut

Sätt Y(φ,T) till tidsintegralen av strömmen 2w Im(zᵢ* zⱼ) summerad längs de sex inre länkarna i vardera ringen i B:s fasta sjufönster. Positiv riktning är ökande platsnummer, alltså bort från A längs den kortare vägen. Integrera samtidigt med vågen. För varje modell mäts H₂ = 2 |medel över φ av Y exp(−2iφ)|. Jämför också den största absoluta skillnaden E = max över φ |Y_R − Y_P|.

Vi räknar huvudtestet som positivt om samtliga följande villkor klaras vid båda tidsstegen.

1. H₂ i R är minst 0,00001 och E är minst 0,001 i modellens transportenheter. Detta är valda upplösningskrav.
2. H₂ i P, största absoluta avvikelse R mot P vid φ = 0 samt variationsbredden hos Y i det brutna nätet är under 10⁻⁹.
3. I R finns minst 0,50 intensitet av ursprungligen 1 per paket inom vardera fasta sjufönstret vid alla prov för alla faser fram till T = 10. Annars kan vi på sin höjd uttala oss om fältets lokala transport.

Använd RK4 med 0,005 och 0,0025. Kräv normdrift under 10⁻⁶ för alla och energidrift under 10⁻⁶ för slutna R-körningar, båda i absoluta enheter. I huvudfallet ska H₂ i R och E var för sig stämma inom 1 % mellan stegen och H₂ i R också inom 1 % jämfört med en separat 64-fasskattning vid finare steg. Vid kontrollfel eller skilda beslut är testet numeriskt oavgjort. Inga faser eller avstånd får gallras. Deterministiska fasprov ger inga statistiskt oberoende försök.

Redovisa även första harmoniska, Y vid lika och motsatt fas, bidraget från R jämfört med Pᵦ och intensitetens första moment kring B i det fasta fönstret. Verifiera lokal kontinuitet med randströmmarna. Som kontroll av symmetrin ska utbytta roller med spegling ge motsatt tecken. Rapportera tidsberoende och känslighet för startprofil. Ett utslag betyder en styrbar förändring av lokal transport. Det visar i sig varken en ny kraft, en intakt partikelidentitet eller en kanal utan vågspridning.
