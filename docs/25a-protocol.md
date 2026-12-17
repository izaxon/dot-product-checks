# 25A · Förhandsprotokoll för informationsgränser

17 december 2026 · [Grundhypotes H1](foundation.md) · [Senaste jämförelse 24D](spontaneous.md)

Vi pausar 24E. H1 står kvar. Detta är ett avgränsat delproblem om hur lite information som kan bära fortplantning, lokalt minne och stabilitet. De analytiska konstruktionerna nedan är valda före kontrollkörningen. Den öppna mätfrågan gäller alla starter med fyra pulser i det angivna urvalet.

## Antaganden och påståenden att kontrollera

En homogen kedja med diskreta synkrona steg, radie ett och tomt vilotillstånd. Tom bakgrund utanför försöksområdet. Ingen slump, fasväxling mellan regler eller dold historik i utvecklingen. Mätning får använda en extern logg.

1. Sålla alla 256 binära regler med tre indata på periodiska kedjor av längd 3–8. Kräv injektivitet på varje längd. Ge en separat analytisk motivering för överlevarna på godtycklig längd.
2. En isolerad puls ska flytta exakt ett steg per tick i valfri riktning. Räkna hur många ingångsfall som måste kunna skiljas åt efter ett möte på en enda plats. Pröva även två lokala minneslägen. Kräv då att omvärlden vid själva ankomsten inte redan har fått en kopia av informationen, oavsett minnesläge. Ange precis hur gränsen beror på detta antagande.
3. I konstruktionen strömmar en vänsterbit och en högerbit från respektive granne till varje plats med en vilande bit. Sålla alla 8! lokala permutationer. Kräv i ordning bevarat antal rörliga ettor, orört minne vid tom ankomst, spegelsymmetri, fri passage för ensam puls i blankt minne, oförändrat minne vid ensam puls, läsbar skillnad mellan minneslägen och ändrat minne vid dubbel ankomst från blankt läge. Räkna även minsta antal AND i kretsar med fria XOR och konstanter för den valda funktionen.
4. Konstruktionen som ska testas vänder en ensam puls där minnet är satt. Två samtidiga pulser byter minnesläget och fortsätter. Ingen puls lämnar ingen förändring. Testa invers, spegling och bevarande av antal pulser på alla ringtillstånd av längd 3–6. Jämför med två kontroller där skrivning respektive avläsning stängs av.

## Kan vågorna själva skapa ett bestående avgränsat förlopp?

Hypotesen är att två skilda kollisioner kan skapa två reflekterande platser och därmed binda rörelse mellan sig. Det är en följd som förutses av konstruktionen. Frekvensen och perioderna räknas efter att detta protokoll sparats.

- Räkna alla val av fyra olika startplatser i ett intervall med N = 8, 12, 16, 20, 24. Varje plats har en puls med någon av två riktningar. Alla minnen är tomma. Nämnaren är 16 gånger binomialkoefficienten N över 4. Inga starter väljs ut efter resultatet.
- Följ en oändlig i övrigt tom kedja. En utgående puls som har lämnat intervallet kan aldrig återvända. Kontrollera denna avgränsning med en utökad simulering. Mät när det fullständiga inre tillståndet upprepas exakt. Ett bundet förlopp kräver minst en kvarvarande rörlig bit och period minst två. Ett statiskt spår räknas inte. Rapportera period, antal bundna pulser och andel starter, även för kontrollerna. Om en gräns på 10 000 steg nås rapporteras fallet separat som oavgjort.
- Detta är en strukturerad fördelning av förberedda pulser. Vi testar varken uppkomst av själva pulserna ur brus, fri rumsbildning, kvantinterferens eller fysikalisk energi i försöket. Minne, uppdateringsordning och kedja måste räknas med.
