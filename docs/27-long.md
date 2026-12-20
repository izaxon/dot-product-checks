# 27M · Hur länge håller ordningen och vad kan två vågbilder avslöja?

[27K](27-blind.md) har visat att tecken ofta delar den aktuella grafen väl i 128 och 256 noder. Det är svårare att förutsäga länkar som ännu inte finns. I den enklare [skalärproduktslagen D+](27-dot.md) har vi sett starkt bidrag från det högsta bandet i mindre nät. Detta är ett nytt långtidsprov med andra frön. D+ får inga nya regler.

## 1. Sök en rumslig skala

Använd n = 64, 128, 256, 512 och 1024 med tolv frön 277001–277012 per storlek. Samma startmetod som B, lika intensitet och oberoende faser. Maxtidssteg 0,0025. Kör till tid 2048. Mät vid 0, 96, 192, 384, 768, 1536 och 2048. Mät medelavstånd, bollstorlek med radie tre, trianglar, exakt tvådelning, största egenvärde, spektralgap och andel i de två yttre frekvensbanden. Registrera hur ofta nätet fortfarande byter grannar.

Använd återigen gränserna +10 procent för medelavstånd och −10 procent för bollstorleken på samma nät. Här krävs minst tio av tolv vid 512 och 1024 samt ökning i log₂-lutning minst 0,10 från start till sista mätningen mellan dessa två storlekar. Se även om de lågfrekventa moderna ligger nära den enhetliga moden utan att vara identiska med den. Hög frekvensordning behöver inte innebära en lång rumslig skala.

## 2. Pröva avstånd som förutsägelse

Från enbart $z(t)$ och $z(t+0.5)$ beräknar vi för alla par

$$
P_{ij}=|z_i(t)-z_j(t+0.5)|^2+|z_j(t)-z_i(t+0.5)|^2.
$$

Låga värden ger hög rang. Motivet är att en långsam komponent ändras lite medan en snabb komponent nära frekvens sex nästan byter tecken under ett halvt tidssteg. Grannar kan då få liknande värden efter ett sådant tidsskift. Jämför med $|z_i(t)-z_j(t)|^2$ utan tidsskift. Ingen graf används för att sätta poängen. Läs t = 0, 96, 768 och 1536. Jämför med grafen vid t+0,5 och med framtida grafer vid tid 96, 192, 1536 respektive 2048.

- Redovisa AUC, sannolikheten att ett länkat par får bättre rang än ett olänkat, med halv poäng för lika värde. Redovisa även träffandel bland lika många par i toppen som det finns länkar. Basnivå för den senare är 3/(n−1).
- Det svårare provet begränsar utvärderingen till par som ännu inte är grannar vid t+0,5. Räkna antal nytillkomna länkar och deras AUC mot kvarstående icke-länkar. Kontrollera även AUC mot andra icke-länkade par på avstånd två vid lästiden. Det är en mycket snävare kontroll eftersom ett nytt byte länkar grannar till grannar. Om inget positivt eller negativt par finns redovisas måttet som saknat.
- Primär lästid är 96. För att kalla poängen användbar för den aktuella grafen krävs AUC minst 0,8 och minst 0,1 bättre än utan tidsskift i minst tio av tolv fall vid både 512 och 1024. För att kalla den användbar för nya länkar krävs AUC minst 0,7 i minst tio av tolv vid bägge storlekarna. Särredovisa den snävare kontrollen och faktiska träffar i toppen. En bra rangordning är inte en fullständig rekonstruktion.
- Mättiderna därefter är ett prov på varaktighet. Håll isär ett nät som nästan slutat ändras och ett nät där nya länkar förutsägs.
