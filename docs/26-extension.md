# 26E–F · Uppföljning efter de korta topparna i 26B

[Grundplan](26-protocol.md) · [25Z](25z-result.md)

## 26E · Isolera vad vi tog bort

I 26B nåddes gränsen kort men aldrig under 161 mätningar. För att kontrollera modell, storlek och urval återanvänder vi exakt de åtta basgraferna med grad tre från 25Z och deras faser. Nu har samtliga jämförelser 64 noder, grad fyra och 128 länkar. Kör en korsad jämförelse med två nät och tre fasstarter per frö.

1. Återskapa den tidigare dubbla grafen eller använd en ny enkel sammanhängande slumpgraf med grad fyra utan kopior. Det andra valet ändrar även spektrum och cykler.
2. Använd antingen de ursprungliga motfaserna i samma ordning, en slumpmässig permutation av samma 64 faser eller helt oberoende likformiga faser. Permutationen bevarar fasfördelning och totalfält. Den bevarar inte startenergin på länkarna. Den oberoende starten tar dessutom bort den tvådelade fasfördelningen.
3. Mät bästa 14 valfria noder, halva intensiteten i 161 följdmätningar var 0,5 till tid 400. Detta är ett generöst övre tak för varje rumsligt fönster med 14 noder. Kör fulla R vid 0,01 och 0,005. Jämför gamla positiva kontroller med 25Z. Särredovisa alla kombinationer, även misslyckanden. Ingen ny körning används för att justera gränser.

## 26F · Vad kan vi säga oberoende av körlängd?

Härled en övre gräns för koncentration ur bevarat komplext medelfält och norm. Testa om den ger en spärr för en annan oförberedd start med små oberoende fasavvikelser kring en enda gemensam fas. Skilj den från de breda fasfördelningarna i A–E. Utred också hur starkt R kan ändra kopplingsstyrkan för en enskild länk och för en hel grupp, även med obegränsad tid.
