# 25Q · Förhandsprotokoll för lokal omfördelning

[25P](loop.md) · [Grundhypotes](foundation.md)

Vi tar bort 25N:s gemensamma vändning. Frågan är om en lokal skillnad i omgivning räcker för att pulserna ska kunna fortsätta åt var sitt håll. Behåll 25P:s övriga val, inklusive vanlig rörelse, tillväxt, gallring och respektive slutningsregel. Inga nya tillstånd får lagras på noderna. Detta är ett konstruktionstest av valda regler. Vi prövar inte här om själva framsteget kan uppstå.

## Lokala alternativ

Grad räknar tända länkar. En förgrening har grad tre. Dess täthet c är antalet direkt angränsande förgreningar längs tända länkar. Läs en sidogren endast om det finns exakt en entydig väg till ett löv med längd ett eller två, utan mellanliggande förgrening. Låt l vara dess längd. Följande regler får inte fråga om två pulser möts eller läsa några klockor.

- **Stopp.** Inget tillägg. Kontrollera om de kvarvarande reglerna tillåter något steg.
- **Bit.** Vid en förgrening med en angränsande förgrening av annan täthet får l gå ett steg mot c. Förkorta genom att släcka den yttersta länken. Förläng genom att tända en enda släckt länk från lövet till en mörk nod. Varje val gäller en enda länk. En identisk bitändring som redan är möjlig genom 25O räknas en gång.
- **Spets.** För angränsande förgreningar med längre gren på den glesare sidan får den yttersta noden flyttas till den korta grenen. Flytta samtidigt en släckt kontakt tillbaka så att trevalensen bevaras. Tillåt varje enkel giltig omkoppling en gång. De två grenarnas första noder sitter kvar.
- **Byte.** Samma täthetsvillkor. Byt i stället fästen för de två sidogrenarna. Detta är en svagare förenkling. Ett byte kan motsvara halva den gamla vändningen.

Prova varje tillägg med originalets villkor för framsteg samt med ömsesidig entydighet. Vid ömsesidighet får den långa grenens förgrening bara ha en angränsande förgrening med kort gren för att gå framåt. Den korta måste redan kunna läsa sin partner enligt 25N. Alla övriga val förblir tillåtna. Inga förturer mellan olika slags händelser.

## Tester

1. Återskapa samtliga sju möten i var och en av de 27 träffarna från 25P. Undersök de 189 tillstånden precis före vändningen. De delar historia och är inte oberoende försök. Räkna exakt alla lokala förlopp fram till önskat utgående mönster, ett för tidigt framsteg, stopp eller annan händelse. Kräv samma fyra grenfästen längs samma ring, med längderna 1, 2, 2, 1 i stället för 2, 1, 1, 2 och övrigt aktivt nät intakt. Tillåt högst fyra ändringar för Bit och två för Spets eller Byte. Redovisa möjlig, säker för alla ordningar och sannolikhet vid likformigt val. Jämför också hela den namngivna grafen med 25P:s resultat.
2. Starta vid vart och ett av de 27 första mötena. Kör 16 slumpordningar per tillägg och rörelsevillkor. Numrera rader i hits.csv från 1 och försök från 0. Använd frö 90000000 + 100 gånger radnumret + försöksnumret. Kräv sju lyckade lokala omfördelningar, samma två grupper av grenar under transporten, båda i rörelse under serien, alla framsteg längs samma ring och exakt fördubblade positiva intervall i antalet framsteg. Första omfördelningen räknas som nummer ett. Stoppa vid avvikelse eller efter 2 048 omskrivningar. Kontrollera även intervall i samtliga regelsteg.
3. Prova framgångsrika varianter från den ursprungliga enda tända länken på de 27 utvalda starterna med samma slumpfrön som i 25P. En lyckad återspelning ska nå första kontakten och genomföra samma sju möten. Särredovisa hur ofta de första kontaktgraferna är identiska. Undersök även om resultatet kan visas för en hel klass av tillstånd. Redovisa vad som fortfarande är inbyggt i regeln och vad som faktiskt förenklats.
