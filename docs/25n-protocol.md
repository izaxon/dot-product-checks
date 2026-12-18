# 25N · Förhandsprotokoll för en enda lokal omskrivningsregel

[25M](self.md) · [H1](foundation.md)

Kan ett trevalent nät med en odirigerad bit per länk bära transport, tillväxt och gemensamma vändningar med samma regel? Vi skiljer ett konstruktionstest från ett självstartstest. Portnummer, nodminnen, meddelandeköer och stegräknare får inte användas av regeln. Grafen själv och bitarna är tillståndet. Ett lokalt byte får ändra flera närliggande länkar i ett atomärt steg. Här prövas inte 25L:s villkor om en leverans till en enda nod.

## Kandidat

Räkna bara tända länkar när vi talar om aktiv grad. På en tänd väg har en vanlig nod aktiv grad två. Ett riktat mönster består av två angränsande noder av aktiv grad tre. Den bakre har en tänd sidogren av längd två till ett löv, den främre en av längd ett. Ordningen mellan grenarna ger riktningen. Kräv entydig lokal tolkning. Från den främre noden prövas en av två grenar i samma regel.

- Finns en vanlig nod framför, flytta mönstret fram ett steg och lämna en extra vanlig nod på den passerade vägen. För varje sådan utökning tillkommer även en nod utan tända länkar för att behålla trevalensen. Den passiva delen ska redovisas.
- Möts två giltiga mönster med de korta grenarna mot varandra, byt plats på kort och lång gren inom vardera mönstret. Detta är en gemensam lokal omskrivning. Inget villkor läser avstånd till nästa möte. Andra lägen utan giltig omskrivning står stilla.

Ingen triangel krävs eller söks. Kontrollera om trianglar ändå skapas. Registrera hur mycket som måste läggas in för att få den riktade strukturen. En vanlig vidarekoppling utan flytt av den aktiva förgreningen till en tidigare vanlig nod räknas inte som transport.

## Två tester

1. **Förberedda fall.** Tänd ring med längd 6, 8, 12, 16, 24 och 32. Lägg två motriktade mönster på ringen så att det finns minst en vanlig nod framför och minst en bakom mellan mönstren. Pröva alla sådana fördelningar. Komplettera till en enkel sammanhängande trevalent graf utan trianglar från start med slumpmässiga släckta länkar. Pröva minst två kompletteringar per fall. Kör med ensidig förtur till vardera mönstret, växlande förtur och slumpval. Observatören får ange förtur mellan lagliga händelser och mäta mönstren men får inte ge dem riktning eller skapa nya. Kräv sju gemensamma vändningar, verklig förflyttning över gamla noder och en växande väg. Antalet framsteg mellan avslutade vändningar ska fördubblas exakt från första hela mellanrummet. Samma start ska ge samma antal framsteg till varje möte oavsett förtur. Mät även förflyttning per mönster. Stegtak 4 096 omskrivningar.
2. **Utan förberedda mönster.** Återanvänd de 192 ursprungliga triangelfria startgraferna från 25M. Pröva oberoende bitar med sannolikhet 1/4, 1/2 och 3/4 för tänt, en bitdragning per graf och nivå. Inga extra grenar eller pulser. Välj likformigt bland giltiga lokala händelser. Följ högst 4 096 omskrivningar eller till stillastående. Redovisa start med möjliga steg, faktisk transport, tillväxt, möten, låsning och eventuella vändserier. En träff kräver att samma två mönster kan följas och att de uppfyller kravet på sju vändningar i sin komponent. Kör också helt släckt och helt tänt som kontroller.

Granska omnumrering, trevalens, enkelhet, sammanhang, frånvaro av lagrade roller och om ett gemensamt mönster kan härledas matematiskt. Skilj framsteg från totalantalet omskrivningar inklusive vändningar. Redovisa även förändring i antalet tända länkar. Prova mer avskalade regler eller starkare villkor separat som efterprov.
