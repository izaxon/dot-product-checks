# 25U · Fri rörelse utan exempel på möten

[Grundhypotes](foundation.md) · [25T](25t-result.md)

## Låsning före det första tvåpulsprovet

Kan en lokal regel som valts enbart för att bära en puls också ge växelverkan när två pulser närmar sig? Vi har redan gjort sökningen för fri rörelse. Denna version fryser [alla 124 olika regler](../experiments/blind/rules.json), [koden](../experiments/blind/train.py) och testplanen före tvåpulsprovet. Jämförelsen gäller denna begränsade klass.

På en fast tänd ring med 24 platser och två sidobitar per plats krävs en entydig rörelse 210 → 021 med fyra bitbyten på tom bakgrund. 0 är ingen gren, 1 tänd innerlänk, 2 båda, X endast ytterlänken. Alla 24 ordningar av de fyra bitarna och radierna 2, 3 och 4 prövas. Ett lokalt villkor anger ett antal bitar som måste ha givna värden. Spegelbilden ger samma beslut. För varje delsteg väljs alla villkor som läser minsta möjliga antal bitar utan att ge otillåtna uppdateringar i exemplen med en puls. Kombinera ett villkor per delsteg. Ingen ytterligare regel för okända grannskap. Samma bit föreslås bara en gång även vid flera träffar. Om båda bitarna kan ändras är de två separata val.

284 kombinationer ger 124 olika svarsfunktioner efter jämförelse på alla 262 144 möjliga nioplatserord. Varje funktion väger en gång. Kostnaden är 13 eller 14 lästa bitvillkor summerat över de fyra testerna före spegling. Inga tvåpulsförlopp eller tabeller från 25T används i sökningen.

## Tester på de frysta reglerna

1. Kontrollera tom bakgrund och en ensam puls i båda riktningarna på ringar med 12, 16, 19 och 31 platser. Jämför med 25T som positiv kontroll.
2. **Huvudtest.** Börja i direkt kontakt 2112 på en annars tom ring med 16 platser. Beräkna exakt om någon respektive alla tillåtna ordningar ger 1221 på samma platser efter fyra bitbyten. Ingen korrigering av regeln. För kandidater som alltid vänder, pröva samma krav på återkommande möten som i 25T på alla avstånd. Utan en möjlig vändning i fyra steg kan inget förlopp uppfylla hela 25T-kravet.
3. **Öppet utfall.** Starta med 21, sex tomma platser, 12 och sex tomma platser. Följ alla tillåtna steg från denna start. Identifiera rotationer men behåll spegelbilder. Redovisa möjliga stopp, nåbara cykler, kontakt 2112 och utgående 1221 med tom bakgrund. Avbryt vid 20 000 olika lägen per regel. Ett oavslutat träd ger inte stöd för frånvaro.
4. **Slumpval.** Kör 64 följder per regel från samma åtskilda start med likformigt val bland tillåtna bitar, högst 512 bitbyten. Redovisa stopp och fortsatt aktivitet separat. Mät även ett svagare tecken på återbildning. Efter en ren motriktad form med högst två tomma platser framför pulserna ska en sådan form med minst nio platser framför dem återkomma. Detta kan ske utan exakt 2112 eller 1221. Det är ett mönstermått och ger ingen partikelidentitet. Behåll även nollresultat.

Undersök vad eventuella låsningar och cykler består av. Skilj en möjlig bana från ett förlopp som tvingas fram av alla tillåtna val. Övriga studier särredovisas. Pulsformen, en redan tänd ring, en yttre väljare och seriella ändringar kvarstår. Ingen energilag har lagts till.
