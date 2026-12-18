# 25R · Förhandsprotokoll för lokal ordning

[25Q](gradient.md) · [Grundhypotes](foundation.md)

Kan 25Q:s bitregel klara sju möten utan en extern väljare som känner till rätt fortsättning? Behåll 25Q:s ömsesidiga entydighet, en bit per omfördelning och alla gamla händelsetyper från 25P. Ingen klocka, lagrad roll, stegräknare, nodidentitet eller jämförelse med en framtida graf får styra regeln. Välj likformigt bland de händelser som återstår efter lokala villkor. Skilj en säker mängd nästa steg från en unik total ordning.

## Tre lokala villkor

Använd 25Q:s aktiva grader, entydiga sidogrenar med längd l ett eller två samt antalet angränsande förgreningar c. En gren behöver ändras när l skiljer sig från c och den har en angränsande förgrening med en annan täthet.

- **F · fri ände.** Ett löv är bundet när det är spetsen på en entydig sidogren vars fäste gränsar till ett annat fäste med en entydig sidogren. Andra löv är fria. Vanlig tändning, gallring och slutning får bara ske om det finns ett fritt löv inom två tända länkar från minst en av händelsens gamla aktiva ändpunkter. En tändning som också är en tillåten grenförlängning behandlas som grenförlängning.
- **V · vänta.** Stoppa ett framsteg om en gren behöver ändras vid något av de två fästena eller inom två steg därifrån längs angränsande förgreningar. Testa även avstånd ett.
- **R · reservation.** En förlängning får inte ta den enda just nu mörka grannen till en annan kort gren som behöver förlängas vid ett angränsande fäste. Inga reservationer skrivs i nätet. När två grenar har alternativ får båda försöka.

Konstruera inte en särskild regel som känner igen ett möte. Kontrollera kostnaden i läsavstånd, tilläggsvillkor och minne. De vanliga framstegen är fortfarande flerlänksoperationer.

## Tester

1. Återskapa samma 189 kontaktlägen som i 25Q. Enumerera hela trädet fram till fyra bitändringar, mål, stopp eller en avvikelse. Jämför 25Q utan tillägg, alla åtta kombinationer av F, V, R inklusive tom mängd samt full regel med V på avstånd ett. Ange möjliga, säkra och genomsnittlig träffchans. Undersök om olika ordningar kan ge olika namngivna slutgrafer. Pröva om det går att bevisa ett villkor för fortsatt rytm.
2. Starta vid de 27 första mötena med samma 16 frön per graf som i 25Q. Pröva kontrollen, full regel, var och en av de tre enskilda borttagningarna samt full regel med kortare V. Kräv sju omfördelningar med samma två grupper av grenbaser och samma ring. Varje omfördelning ska ändra exakt fyra bitar en i taget. Båda pulserna ska förflytta sig mellan första och sjunde mötet. Kräv exakt fördubblade positiva intervall i antalet framsteg. Avbryt vid första avvikelse eller efter 2 048 omskrivningar. Redovisa stegräkningen inklusive bitbyten separat. Kontrollera omnumrering.
3. Prova full regel från en enda tänd länk på nya grafer. Använd 25Q:s nya startprov med bas 150 000 000, alltså sex storlekar, 4 096 graffrön per storlek, fyra händelsefrön och båda slutningsvarianterna. Låt alla villkor gälla redan från start. Första motriktade kontakt inom 64 steg ska vara en ren aktiv ring med minst sex ringnoder och precis två motriktade pulser. Ta med alla sådana ringar oavsett om mörka noder eller möjliga extra slutningar uppfyller 25P:s starkare villkor. Redovisa också hur många som uppfyller det. Kör samma sjumötestest från kontakten. Redovisa hur många fall som alls kan välja två skilda spetsar efter att de gamla släckts. Ett negativt resultat här är väsentligt även om alla förberedda fall lyckas.
4. Om de äldre fallen inte skiljer villkoren åt, konstruera ett litet motexempel för att förstå gränsen. Särredovisa det från samtliga slumpserier.
