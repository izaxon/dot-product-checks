# 27K · Kan två vågbilder förutsäga framtida grannar?

[27J](27-confirm.md) har visat en hög andel i växlande moder på 64–256 noder med K+. Försöken på större nät pågår. Vi låser här ett nytt prov utan tillgång till länkarna i avläsaren.

## Starter

Använd nya frön 275001–275012 vid n = 128, 256, 512 och 1024 i K+. Kör tre fält på varje startgraf. A och B har lika intensitet med oberoende faser (ström 1 respektive 3). C har både oregelbunden amplitud och fas, likformigt på den komplexa enhetssfären (ström 2). Ingen ordning eller tvådelning läggs in. Mät vid tid 0 och 0,5, 96 och 96,5 samt 192 och 192,5. Maxsteg 0,0025. Halvera steget separat på de tre första fröna per storlek för A. Vid stor känslighet jämför vi måtten, redovisar enskilda fall och skiljer dem från identiska banor.

## Frys avläsaren

Från två komplexa vågbilder på alla noder med känt tidsavstånd 0,5 bildas skillnaden $d_i=z_i(t+0.5)-z_i(t)$. Beräkna $\alpha=\arg(\sum_i d_i^2)/2$. Tilldela tecken efter realdelen av $d_i\exp(-i\alpha)$. Ingen grannlista, inget eget optimeringssteg över grafen och ingen träning används i avläsaren. Detta är en global efteranalys. Den väljer uttryckligen en tvådelad beskrivning. Ett teckenbyte av alla noder har ingen betydelse. Mät även $|\sum_i d_i^2|/\sum_i|d_i|^2$ som mått på hur väl en gemensam axel passar.

Motivering. Skillnaden d undertrycker långsamma moder. En mod nära frekvens sex vrids nästan ett halvt varv på 0,5 tidsenhet. En gemensam fas gånger en teckenvektor kan då få ett stort bidrag. Vi läser av en kandidat till en tvådelning, inte ett fullständigt grannskap.

## Mål och kontroller

- Huvudmått är andelen av **alla länkar vid tid 192** som går mellan olika tecken bestämda vid 96 och 96,5. Använd aldrig den senare vågen för att välja de tidigare tecknen. För starkt stöd krävs minst 95 procent i tio av tolv frön per storlek för respektive typ av start. Mät exakt tvådelning av grafen separat.
- Redovisa även samma andel enbart för länkar som vid 192 saknades vid 96,5. Ange deras antal. Frånvaro av nya länkar får inte räknas som träff. Redovisa teckenbalans, andelen för startgrafens länkar med samma avläsning och förväntat utfall om tecknen fördelas slumpmässigt med samma antal i varje grupp.
- Kontrollera indelningens beständighet genom att jämföra förutsagda tecken mellan 96 och 192 upp till global inversion. Jämför även A och B vid 96 på samma ursprungsgraf och använd A:s tecken för att förutsäga B:s framtida länkar. Om enbart startgrafen förklarar resultatet kan samma tecken förväntas fungera även där.
- Följ total energidrift, norm och fältsumma. Krav på noggrannhet som i A–B. Pröva även avläsning vid start. Ingen slutsats om partikelbildning följer av en hög andel länkar mellan grupperna. Ett nära tvådelat nät är inte heller samma konstruktion som två kopior med en tvärlänk per nod.
