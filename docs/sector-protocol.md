# Tillbaka till dubbelspalten · fråga och stoppvillkor

21 december 2026. Före beräkning av nya fältmått på befintliga data. [Ursprunglig representation](representation-study.md) · [Försök 27P](27-transfer.md) · [H1](foundation.md).

**Fråga.** Kan mekanismen i normaliserad D+ själv ge den exakta lokala representation med ett reellt amplitudtal per nod som användes i schackbrädesförsöket, och behålla den genom sitt eget grannbyte? Vi skiljer på att lagra den aktuella vågen och att låta andra vågor interferera på samma nät. Vi rör varken regel eller tidigare kriterier. En slutsats om denna representation avgör inte om en annan typ av cellulär automat är möjlig.

## Formellt mål

Tillåt en gemensam fas och en lokal axel per nod. Varje nodvärde är ett reellt tal längs sin axel. För schackbrädet tillåts två vinkelräta axlar. Vid exakt representation av ett helt linjärt försöksrum ska en och samma kod klara alla enkla källor och samtidiga lika starka källpar, på alla noder under ett öppet tidsintervall. Mät också bara intensitet för att pröva om faskravet kan kringgås. En förutbestämd eller återspelad grafhistoria är ett separat linjärt prov. Den fria, tillståndsberoende historien kräver ett eget argument. Länkar, fasreferenser, klocka och eventuellt minne ska anges.

En exakt nödvändig betingelse som nästan säkert bryts för startfördelningen räcker för att avsluta denna kandidat. Ett explicit motexempel räcker för att avvisa en universell garanti. Ange villkor även för det positiva fallet.

## Kontroll mot sparade data

Använd samtliga 36 normaliserade huvudkörningar i P vid 256, 1024 och 2048 noder samt samma 36 med marginal för nästan neutrala byten och nio med halverat maxsteg. Inga nya frön. Detta är en efteranalys, inte ett oberoende bekräftelseprov. Mät vid 0, 96,5 och 192,5. För de två senare tiderna används exakt P:s grupptilldelning från de två senaste bilderna. Jämför följande.

1. Andelen länkar mellan grupper, och om grafen faktiskt är tvådelad.
2. Minsta relativa kvadratiska projektionsfel för fältet med givna grupper och bästa gemensamma fas.
3. En generös undre gräns genom att tillåta helt fria grupper och bästa fas i varje bild, utan hänsyn till vilka som är grannar. Kontrollera optimeringen med uttömmande små fall.
4. Avvikelsen mellan energi och tre gånger intensiteten, dess bevarande och förhållandet till en exakt schackbrädesvåg. Kontrollera även den konstanta vågen och ett känt positivt fall.

Redovisa medianer och minsta fel. Ingen godtycklig tolerans får ersätta den matematiska frågan om exakthet. Ett fel i amplitudrepresentation är inte ett uppmätt fel i en detektor. Avsluta med ett granskningsbart manus och beslut, utan fortsatt sökning över nya regler.