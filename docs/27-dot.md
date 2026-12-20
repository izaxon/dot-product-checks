# 27L · En skalärprodukt som bestämmer när grannar får bytas

[27J](27-confirm.md) har visat tecken på en växande växlande mod med K+ på 64–256 noder. [27K](27-blind.md) pågår. I 128 noder kan de tidiga tecknen förklara många senare länkar men träffandelen för de nytillkomna är nära hälften. Nu tar vi bort den olinjära vikten i R. Testet avser en enklare lag.

## Enklare modell

En komplex amplitud per nod och en enkel kubisk graf som får förändras. Mellan byten följer fältet $i\dot z=Lz$ med vanlig oviktad Laplacian. För en väg a–b–c–d får ab och cd bli ac och bd vid en transversal nollpassage för den reella skalärprodukten av $z_a-z_d$ och $z_b-z_c$. Nya länkar ska saknas före bytet. Fältet ändras inte vid händelsen. Behåll lokal jämförelse av K, nu med $K=\|Lz\|^2$. D+ kräver strikt större K efter bytet, D− strikt mindre och D0 accepterar båda. Ingen jämförelse med målfärg, triangelantal, frekvensband eller dimension används under utvecklingen.

Härled kopplingen till spridningen av en nods grannvärden, ge en övre gräns för K och pröva om en lokal monotoni tvingar fram ett perfekt tvådelat nät. En konvergerande skalär måste skiljas från en konvergerande graf. När vikterna är konstanta är fältutvecklingen linjär på varje enskild graf. Hela lagen med byten är fortfarande tillståndsberoende.

## Prövning

- Använd samma oberoende frön och grafer som i J vid 64, 128, 256, 512 och 1024 noder för en parad jämförelse. Följ D+ och D− till tid 96 med maxsteg 0,0025. Jämför med R-baserade K+ och K− samt kontrollen U i J. Kör även D0 till tid 96 på 64 och 128 noder. Kontrollera D+ och D− med halverat maxsteg på de tre första fröna vid varje storlek.
- Använd J:s kriterier för grafens största egenvärde och vågens höga frekvensband i D+. För D− pröva J:s halveringskrav mot U vid tidiga och sena tider. Redovisa också spektralgap och hur mycket av den låga andelen som ligger utanför den konstanta moden. Om den renodlade modellen når målen har vi stöd för att de olinjära vikterna är överflödiga för just dessa mått i urvalet.
- Gör ett utomstående prov på nya frön 276001–276016 med 128 och 512 noder, till tid 192, endast D+. Lås i förväg det enkla avläsningsmåttet från K, med de två bilderna vid tid 96 och 96,5. Bedöm den dåvarande grafen och grafen vid 192 separat. Kräv minst 95 procent mellan grupperna i minst 13 av 16 fall vid båda storlekar. Särredovisa återigen nytillkomna länkar och gör dessutom en kontroll där tecknen slumpas om med gruppstorlekarna bevarade och jämför med exakt slumpmedel.
- Bevaka $H=z^*Lz$, norm, summa och monotoni i K. Verifiera oberoende på loggade tillstånd att den korta skalärprodukten är noll, att hoppets tecken stämmer för den fulla summan och att den förenklade lokala formeln ger samma hopp. Ange hur mycket avrundning och integration kan påverka resultatet.
