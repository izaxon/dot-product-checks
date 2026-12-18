# 25J · Kan pulserna hitta tillbaka till en gemensam rytm?

18 december 2026 · [25I](twin.md) · [Lokal regel och sats](25i-math.md)

Vi undersöker stabiliteten hos fördubblingen i 25I. Starta alltid på prismat med riktningarna 0→1 och 4→5. Beräkna s ostörda gemensamma steg. Störningen är ett ingrepp utifrån. När den är över återgår vi till exakt samma samtidiga lokala regel som i 25I.

## Två serier

- **Förskjutning.** För varje s från 0 till 31, låt endast A ta ytterligare d steg, för varje d från 1 till 16. B står kvar på sin riktning och följer den ärvda länken om en ändnod delas. Vid s = 0 motsvarar detta en försenad start. Registrera separat om riktningen är upptagen vid återstart, då kan vi inte starta två pulser där.
- **Ändrad graf.** Efter s = 0, 2, 4, 8, 16, 32, dela en enda nod till en triangel utan att flytta någon puls till en annan länk. Pröva varje nod i grafen en gång som separat försök, även ändnoderna. Följ båda ärvda riktningarna.
- Kör också utan ingrepp för varje använt s. Facit är alla tvåpotenser från 2 med s subtraherat, räknat från återstarten.

## Mätning

Följ varje giltigt par 2 048 gemensamma steg efter ingreppet. Följ även vardera pulsen ensam från samma återstartsgraf. Registrera alla vändtider och kontrollera om pulserna någonsin delar ändnod under mätningen inklusive start- och sluttillstånd. Särredovisa kontaktfria par.

**Förhandskravet för fördubbling** är ett gemensamt slut på vändserierna med minst fem samtidiga vändningar i följd, utan extra vändning hos någon puls mellan dessa eller efteråt. Första mellanrummet måste vara minst två steg. Varje följande mellanrum måste vara exakt dubbelt så långt och nästa förväntade vändning ligga efter mätfönstret. Fas och första mellanrum får ändras. Pröva även samma krav på de två ensamkontrollerna tillsammans.

Skilj mellan följande utfall bland godkända par.

1. Minst en **ensidig vändning** efter återstart före den gemensamma följden. Detta är vårt strikta mått på återhämtning efter en observerad skillnad.
2. Inga ensidiga vändningar men serierna skiljer sig från ostört facit. De kan ha bytt gemensam fas direkt.
3. Båda följer ostört facit hela tiden.

En återhämtning genom ömsesidig påverkan kräver dessutom att båda pulserna avviker från sina egna ensamkontroller, att dessa kontroller ihop missar fördubblingskravet och att paret är kontaktfritt. Granska den lokala mekanismen i minst ett sådant fall om det finns. Redovisa också lika vändserier utan fördubbling, inklusive inga vändningar eller ständig retur, så att passiv likhet inte misstas för återhämtning.

Detta är en ändlig prövning av en specifik rytm under gemensam uppdateringstakt. Ett negativt resultat utesluter varken andra rytmer eller senare återkomst. Ett positivt resultat innebär inte konvergens av hela grafer. Längre körningar, nya ingrepp och andra mått märks som efterprov.
