# 25E · Kan ordning i signalerna bli ordning i nätet?

17 december 2026 · [H1](foundation.md) · [25D](rewire.md)

Vi behåller uppdateringen från 25D oförändrad. Vi skiljer tre frågor åt. Går ett lokalt samband mellan pulser att avläsa i kopplingarna? Finns det kvar senare? Ändras den omärkta geometrin i större skala? En återkommande korrelation avser här ett mönster som upprepas på många platser i starten. Ingen ny signal matas in under försöket.

## Urval och frön

N = 128, 256, 512 och 1024. För varje storlek används 24 frön 250500–250523 med storleksspecifika slumptalsströmmar. Para 3N halvkanter efter likformig pseudorandomiserad blandning. Avvisa öglor, dubbla kanter och osammanhängande nät. Vid ideal slump ger detta likformig fördelning på namngivna sammanhängande enkla trevalenta grafer. Inga koordinater eller fördefinierade ringar används.

På varje graf välj m = N/32 inducerade vägar a–b–c–d–e–f med slumpmässig girig sökning. Vägarna har skilda noder. Mittkanterna ab och ef ska vara fria från trianglar även via andra grannar. Ingen ändpunkt till en mittkant får vara granne med en annan vägs mittkantsändpunkt. Vid misslyckande pröva ny ordning på samma graf upp till 100 gånger. Redovisa eventuella bortfall. Urvalet används bara för att förbereda och läsa av experimentet. Det är ingen del av dynamiken.

## Fyra parade starter med k = 4m pulser

- **A, fritt.** Dra k olika riktade kanter likformigt utan återläggning.
- **B, lokala par.** En puls ankommer vid steg 1 till var och en av a, b, e och f från någon av dess två grannar utanför mittkanten. Välj alla fyra ingångar oberoende med lika sannolikhet.
- **C, upprepat samband.** Samma som B, men låt e ta emot från d precis när b tar emot från c. Samma samband används på varje väg med en oberoende bit per väg. Ingångarna till a och f är fortfarande fria.
- **D, motkontroll.** Som C men med omvänd bit vid e. Dela valen vid a, b och f mellan B, C och D. C och D har samma fördelning på varje enskild ingång och lika stor begränsning av mönstren.

Givet graf och valda vägar är log₂ av antalet möjliga startmönster log₂ binom(3N,k), 4m, 3m och 3m. Redovisa skillnader mot A och vilken sidoinformation som behövs. Slumpen för vägarna räknas inte som en del av den villkorade kostnaden. Låst graf är gemensam referens för alla grafmått.

## Mätning

Följ 2N steg, mät vid start, 1, 2, 3, 4, 8, N och de sista 16 stegen inklusive 2N. Kontrollera pulsantal, antalet byten och att exakt invers återställer pulser och graf. Spara även andel startkanter kvar.

1. **Avläsning med kända platser.** Mät andelen vägar där kanterna bc och de antingen båda finns kvar eller båda saknas. Vid steg 1 förutses 1 för C och 0 för D direkt av regeln. För varaktig avläsning krävs C minus D minst 0,25 i medel över sista 16 stegen och positiv skillnad på minst 20 av 24 nät vid både 512 och 1024 noder. Redovisa också per fas modulo 8 för att upptäcka återkomst. Detta är en läsare med kännedom om startvägarna.
2. **Form utan nodnamn.** Beräkna Dₙ, medelvärdet av kortaste avstånd över alla olika nodpar, medelstorlek på bollar med radie 4 och 8 inklusive centrum samt antal fyrkanter. Ta tidsmedel per nät i sista fönstret innan jämförelse. Primär jämförelse är C mot A. Rapportera även B mot A, C mot B och C mot D.
3. **Förhandskrav för tecken på långsammare rumstillväxt.** Vid både 512 och 1024 noder krävs att samma minst 20 av 24 parade nät per storlek har minst 5 % längre medelavstånd och minst 5 % mindre bollar med radie 4 i C jämfört med A. Dessutom ska log₂ av kvoten mellan medianavstånden vid 1024 och 512 i C överstiga motsvarande lutning i A med minst 0,10. Gränserna är praktiska val. Även en träff skulle kräva fler skalor för en dimensionsslutsats. Frön är upprepningar, tidpunkter och vägar inom ett nät räknas inte som oberoende försök.

Pröva även analytiskt om permutationsegenskapen i 25D sätter en gräns för att skapa en positiv täthet av korta cykler ur likformiga trevalenta nät, även med fritt valda pulsmönster. Håll bevisets antaganden skilda från försöksurvalet. Eventuella extra analyser ska märkas som efterprov.
