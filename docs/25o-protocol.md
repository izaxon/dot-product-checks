# 25O · Kan förgreningarna bildas av sig själva?

[25N](edge.md) · [Grundhypotes](foundation.md)

Vi prövar en tänd ring utan sidogrenar i ett trevalent nät. Alla andra länkar börjar släckta. Ringens längd är given. Inga pulser, ändar, förgreningar, riktningar, roller eller tidpunkter får placeras ut. Målet är att två pulser ska uppstå i samma komponent, båda gå framåt och återkomma till sju gemensamma vändningar med exakt fördubblade intervall.

## Regel före mätning

Grad avser endast tända länkar. Behåll 25N:s rörelse och möten oförändrade. Lägg till två lokala val som var och en ändrar en enda länkbit.

- Tänd en släckt länk mellan en nod av grad ett eller två och en nod av grad noll om nollnoden har en granne som själv har grad noll och vars tre grannar alla har grad noll. Det räcker med ett sådant vittne. Räkna varje möjlig länk en gång.
- Släck länken mellan ett löv och en nod av grad tre när förgreningen saknar en annan förgrening direkt intill och lövets båda andra grannar har positiv grad.

Villkoren använder varken pulsläsaren, ringlängden eller en fasväxling. De är valda för att ge grenar möjlighet att växa i ett släckt område och för att gallra ensamma korta grenar vid en tät gräns. Valet är en modellhypotes. Välj likformigt bland alla möjliga bitändringar, framsteg och möten. Ingen regel stängs av under huvudförsöket. Ett möte räknas en gång.

## Urval och bedömning

Pröva ringlängder 6, 8, 12 och 16 med 10, 14, 18, 24 och 32 övriga noder. Per kombination används 512 frön, totalt 10 240 körningar. Frö är 7000000 + 100000 gånger ringlängden + 1000 gånger antalet övriga noder + löpnummer 1–512. Komplettera lediga anslutningar med en slumpad parning som ger en enkel sammanhängande fysisk graf utan trianglar. Slumpström för händelser använder fröet plus 4000000. Kör till stillastående, godkänd serie eller 2 048 omskrivningar.

En träff kräver att samma två pulser går att följa från första mötet till sjunde mötet utan avbrott. Följ deras korta löv och långa sidogrenar. Båda ska ha flyttat minst en gång mellan möte ett och sju. Kräv sex positiva mellanrum i parets sammanlagda framsteg med exakt fördubbling från det första. Andra möten med någon av dem eller förlust av deras form bryter serien. Registrera dessutom om antalet framsteg i hela nätet och alla regelsteg ger samma fördubbling. Redovisa fall med någon förgrening, gallring, någon läsbar puls, förflyttning, möte, träff, stopp och stegtak. Kontrollera grafens utveckling och omnumrering på träffarna.

Som jämförelse används samma starter med enbart 25N och med gallringen borttagen. Upprepa dessutom huvudregeln med tre nya händelsefrön på samtliga grafer som gav träff i huvudserien, med ytterligare 1, 2 och 3 miljoner adderade till händelsefröet. Redovisa dessa villkorade resultat separat. En träff visar möjlig självstart på en förberedd väg. Den visar varken att vägen uppstår av sig själv eller att den inbyggda mötesregeln kan tas bort.
