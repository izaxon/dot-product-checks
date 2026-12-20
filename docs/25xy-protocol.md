# 25X–Y · Två kandidater på samma oregelbundna nät

[H1](foundation.md) · [25V](25v-protocol.md) · [24A](reduction.md)

25V och konstruktionen 25W är redan prövade på ringar. Nu jämför vi deras räckvidd med R från 24A–D. Inget av dessa test ska ensamt räknas som ett bevis för H1.

## Gemensamma grafer

Åtta sammanhängande triangelfria 64-nodsgrafer med tre grannar per nod från projektets generator, frön 250801–250808. Skapa även ett nät per frö med åtta extra länkar mellan skilda ändpunkter på avstånd minst tre, så att graderna blir tre eller fyra. Spara hela kantlistan. Inga koordinater eller utpekade ringar används under utvecklingen.

## 25X · Räcker en bit för att komma vidare?

Flytta över energin P från 25V genom att summera samma bidrag över de givna länkarna. Tillåt alla enskilda bitbyten med oförändrad energi. Detta är en övre gräns för varje lokal regel med den energin. Börja med 21 på varje riktad länk och alla andra platser tomma. Kan någon tredje plats aktiveras? Kontrollera även den exakta lokala energiskillnaden vid första aktiveringen. P:s egenskaper på en ring får inte användas som bevis för andra nät.

## 25Y · En ny sond i vågmodellen

Använd den lokala momentana Hamiltonfunktionen R med samma konstanter som i 24A–D. Slumpa oberoende faser och lika intensitet 1/64 på varje nod per graf. Oberoende start för varje frö, samma faser för dess två nät. Skillnaden mellan två riktningar hos små perturbationer är känd från 24A:s härledning. Här ska vi förutsäga en ny mätning från uppmätt respons.

1. Återställ startläget och prova en reell och en imaginär störning av storlek ±10⁻⁶ vid varje nod. Läs skillnaden i högerledet vid alla andra noder. Återskapa grannar från block med norm över 0,1. Mät fel i alla hopplängder. Pröva ett nytt, slumpat komplext störningsfält med norm 10⁻⁵. Jämför uppmätta 2 × 2-block med bästa skalära approximationen per block i Frobeniusnorm. Mål för blocken är relativt fel under 10⁻⁵ för det centrala differenssvaret på varje graf. Kontrollera även att skalär beskrivning räcker runt nollfält.
2. Utveckla samma bakgrund med R och med fasta enhetsvikter som kontroll. Mät bevarad norm och energi, starkaste andel i en sluten engrannsboll och andel av den kvadrerade kantströmmen i cykelrummet. Kör till tid 100 med tidssteg 0,01 och 0,005, läs av var 0,5. Kräv drift under 10⁻⁵ vid finaste tidssteg. Räkna koncentration över 50 procent i minst 41 följdmätningar. Fönstret får följa maximum. Detta är ett nytt screeningmått, inte 24A:s sjufönster. Använd inte en cirkulerande ström ensam som belägg för självständig virveltransport.
3. Prova interferens med små lika pulser från två grannar till samma mottagare, lika och motsatt fas. Kontrollera mot enkelstarterna vid tid 0,1. Jämför numeriken med den linjära gränsen.

Spåra antagandena om full tillgång till fält och återställningar. Välj mellan att avsluta bitspåret i nuvarande form, satsa på vågspåret eller förkasta båda för de uppmätta delmålen.
