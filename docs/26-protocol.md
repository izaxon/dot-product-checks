# 26A–D · R utan kopior eller påtvingad motfas

[Slutrapport 25](25z-result.md) · [Lag och energi](25z-math.md) · [H1](foundation.md)

Vi behåller R och M = 1. Inga koordinater, kopierade halvor, föreskrivna fasrelationer, färdiga paket eller utvalda riktningar i utvecklingen. R räknar över en given grannlista. Vi skiljer en fullständigt symmetrisk lista från slumpade glesa listor.

## 26A · Vad kan fältet skapa från noll?

Pröva analytiskt tom länklista, samma fält överallt och fullständig graf. På den fullständiga grafen med 32 noder finns inga favoriserade grannar. Kör åtta oberoende fasstarter. Redovisa om halva intensiteten kan samlas på vilka sju noder som helst under 161 följdmätningar. Pröva om det alls går att skapa en ny länk, stänga en befintlig eller välja ett litet grannskap som bär merparten av kopplingsstyrkan. Avstånd i antal hopp kan här inte mäta rörelse.

## 26B · Oparade nät

Använd 16 sammanhängande slumpmässiga tre-reguljära grafer med 32 noder. Matcha var och en med en slumpad enkel sammanhängande graf med 16 noder av grad två och 16 av grad fyra. Minimera skillnaden i andra egenvärdet för den oviktade Laplacianen bland 128 kandidater per par. Använd inga dynamiska resultat vid matchningen. Alla har 48 länkar. Spara hela urvalet av testgrafer och startvinklar.

Använd frön 260001–260016 med samma oberoende likformiga faser på varje nät inom ett par, de första åtta även i A. Startintensitet 1/32 per nod. Jämför R med fasta enhetsvikter L och med vikterna frysta vid starten F. Kör till tid 400 med observation var 0,5. Kontrollera R vid halverat steg. Följ norm, medelfält och respektive energi. Sikta på drift under 10⁻⁵ vid finaste steg. Jämför klassificeringar även om banor skiljer sig.

För varje centrum fyll sju platser i stigande hoppavstånd. Vid lika avstånd på sista skalet välj de starkaste. Kräv minst 50 procent av totalintensiteten vid 161 avläsningar i följd i det bästa sådana fönstret, som får flytta. Mät även valfria sju som övre gräns, och ett fast centrum. Jämför längsta följd, topp och beläggning över tid. Samma storlek och tid som andel i 25Z, men andra nät och fönster.

## 26C · Rörelse

Vid godkänd koncentration mät om bästa centrum färdas minst tre hopp från första centrum inom de 161 proverna och på vägen flyttar högst ett hopp per prov. Det är ett strängt mått på spårbar rörelse. Vi söker ingen identitet genom ett försvinnande.

Gör även ett riktat svarstest på alla glesa R-starter. Välj första slutet av en godkänd följd eller, separat, första tillfälliga träffen på 50 procent om ingen lång följd finns. Om även den saknas, använd högsta uppmätta värdet. Knuffa fasen med motsatta tecken längs en lokal riktning. Jämför med uppspelning av den ostörda vågens vikter vid varje delsteg. Kräv kvarvarande riktat strömsvar under tid 8–10 på minst en fjärdedel av positivt startsvar, positiv integrerad transport och fortsatt koncentration i tre kopior under hela testet. Redovisa villkoren var för sig.

## 26D · Två platser i samma fält

Sök i varje gles körning två fasta, sammanhängande trenodsgrupper med minsta avstånd mellan grupperna minst tre hopp. Vardera ska bära minst 25 procent vid 41 avläsningar i följd. Sök längsta följd även om kravet missas. Testa ömsesidigt svar efter lika stora motsatta lokala fasändringar i den ena gruppen. Mät ändring av intensitet i den andra relativt uppspelningen utan egen återkoppling. Gör om åt andra hållet. Utan varaktigt par används det första korta paret eller, om inget finns, det par och det ögonblick som maximerar den svagare andelen. Detta prövar signalutbyte i ett fält. Det får inte räknas som samverkan mellan varaktiga paket. Specificera perturbation och felkrav innan svarsförsöken.

Avsluta med ett besked per delmål, inklusive begränsningen att den underliggande grafen i R är konstant. Skilj observationer, ingrepp, efterhandsprov och bevis.
