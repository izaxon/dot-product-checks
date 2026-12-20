# 27O · Kan en lokal störning växa genom omkopplingarna?

I [27L](27-dot.md) går det att läsa av en nära tvådelning ur två vågbilder. Nu vill vi skilja information som sprids på ett givet nät från ett förlopp där information ändrar nätet och nätet i sin tur ändrar vågen. Vi använder D+ eftersom dess kontroll har en exakt referens.

## Intervention

Välj en länk bc. Låt $p=z_b-z_c$ och $u=\sum_{j\sim b,j\ne c}z_j-\sum_{j\sim c,j\ne b}z_j$. Spegla p kring linjen genom u i det komplexa planet. Låt mittvärdet av de två nodvärdena stå kvar. Därmed bevaras p:s belopp och den reella skalärprodukten mellan p och u. Det bevarar norm, fältsumma och exakt den oviktade energin. Jämför två kopior efter denna enda lokala ändring. Noderna utanför paret är identiska vid starten. Det är ett ingrepp, inte något fältet påstås göra av sig självt.

Använd fröna från 27M vid n = 128, 512 och 1024. Två mättillfällen per start, direkt vid tid 0 och från en kopia av det system som har utvecklats till tid 96. Välj en länk likformigt från alla med $\|\delta z\|\sqrt n$ mellan 0,25 och 0,5, utan att läsa framtida svar. Om ingen finns, välj den icke-triviala som ligger närmast 0,375. Detta är ett globalt urval för mätning. Bara fältvärdena på två noder ändras. Kontrollera de tre invarianterna i ögonblicket och följ därefter båda kopiorna vid samma tidssteg. Registrera alla mätpunkter var 0,5 i 96 tidsenheter. Maxsteg 0,0025. Halvera det på de tre första fröna per storlek och starttyp. Starta båda kopiorna från sparade värden även vid omkörningen. Jämför också den ostörda omstarten med originalet.

## Exakt kontroll och utfall

Om båda kopiorna tvingas följa samma graf, även om den varierar i tiden, är deras differens en lösning av samma linjära vågekvation. Normkvoten $G(t)=\|z'(t)-z(t)\|/\|\delta z(0)\|$ förblir exakt ett. Vi behöver inte frysa grafen i den analytiska kontrollen. Ett G större än ett i modellen med självständiga byten visar förstärkning av skillnaden genom olika nätförlopp. Detta är inte ökad totalenergi.

Mät G vid tid 96, första mättid med olika grafer, andel olika länkar vid slutet, halva summan av absoluta intensitetsskillnader, samt hur mycket skillnad som ligger på noder minst tre hopp från ingreppet i den ostörda startgrafen. Kräv G minst två och minst tio procent olika länkar vid slutet i minst tio av tolv fall per storlek. Särredovisa de två starttiderna. De är inte oberoende upprepningar. Bedöm om utveckling före ingreppet innebär annan känslighet. Avstånd till de två noderna används bara för efteranalys. Inget påstående om maximal utbredningshastighet görs.
