# 25S · Varför behövs ett tillfälligt spår?

[Försöket](relay.md) · [Förhandsprotokoll](25s-protocol.md) · [Sökning](../experiments/relay/search.py)

## En undre gräns på en jämn ring

Betrakta en tillräckligt stor ring med likadana tvåbitarsgrenar på varje plats. Ringlänkarna är tända hela tiden. Vi skriver 0, 1, 2 för en gren med noll, en eller två tända länkar från ringen utåt. X är den fristående tända ytterlänken. Bakgrunden är 0. En uppdatering inverterar en sidobit. Alla platser följer samma regel och ett spegelvänt grannskap får samma beslut om inre respektive yttre bit. Vi kräver ett enda tillåtet bitbyte vid varje delsteg av en ensam puls.

Att gå från 210 till 021 kräver minst fyra bitbyten. Båda bitarna på plats ett, ytterbiten på plats två och innerbiten på plats tre skiljer sig. Ett annat antal måste vara fyra plus ett jämnt tal, eftersom extra ändringar av en bit måste återställas.

**Om den tända delgrafen ska vara sammanhängande är fyra omöjligt.** Vid fyra byten måste näst sista läget vara ett av följande.

| Före sista bytet | Sista ändring | Varför det inte går |
|---|---|---|
| 121 | Släck vänstra ettan | Spegling tillåter också höger ettas släckning |
| 011 | Förläng den första ettan | De två ettorna är spegelbilder i den tomma omgivningen |
| 020 | Tänd till höger | Vänster och höger är likvärdiga |
| X21 | Släck den lösa spetsen | X är frånkopplad |

I de tre första fallen existerar en spegling av hela ringen som lämnar tillståndet oförändrat men flyttar den sista skrivningen till en annan plats. Detta argument gäller oavsett läsavstånd. Slumpmässig symmetribrytning skulle ändra kravet på entydighet.

## Sex räcker

Den första [sexstegsregeln](../experiments/relay/detour.json) läser tre platser åt vardera håll. Läs varje rad nedan i båda riktningarna. Invertera den angivna biten vid den mittersta platsen. Övriga grannskap lämnas i fred. Tabellen är oordnad.

| Lokalt ord | Bit |
|---|---|
| 0000002 | Inre |
| 0000110 | Inre |
| 0001000 | Inre |
| 0011100 | Yttre |
| 0012001 | Yttre |
| 0121001 | Inre |

På en i övrigt tom ring blir följden

**000210 → 100210 → 100110 → 100111 → 100121 → 100021 → 000021**

En kort gren tre platser bakom den långa bevarar asymmetrin. Vid mitten av följden ser de tre intilliggande ettorna likadana ut, men den extra grenen syns från deras mitt. När 21 har återbildats släcks den extra grenen. Ingen nod behöver föra räkning på stegen. Varje läge har exakt ett tillåtet bitbyte på försöksringen.

Varje sjätte läge är en translation av det föregående sjätte läget. Regeln är translationsinvariant, så förloppet upprepas. [Kontrollen](../experiments/relay/detour.py) går i båda riktningarna runt ringar med 6–32 platser. Regeln fungerar från och med nio platser. För större ringar kan inget nytt lokalt ord uppstå. Det aktiva fönstret är högst sex platser brett, och två läsavstånd tillför sex platser totalt. Ytterligare nollor ger endast tomma läsningar. Det bevisar optimaliteten **sex bitbyten** i den angivna modellen på ringar med minst nio platser. Det är ingen gräns för alla representationer av rörelse.

## Överföring till en fysisk graf med tre länkar per nod

Anta en enda tänd ring med enkla sidogrenar av längd högst två och i övrigt släckta länkar. På ringen finns exakt två tända riktningar från varje plats som kan följas tre steg utan att gå tillbaka. Utanför ringen finns högst en sådan riktning. [Grafregeln](../experiments/relay/graph.cjs) hittar på detta sätt de relevanta grannarna lokalt. En ny tändning tillåts bara till en mörk nod. Regeln kan läsa upp till sex fysiska länkar från den bedömda ringplatsen, inklusive kontrollen av tända vägar. Den orienterade numreringen nedan används enbart i analysen.

Låt den långa grenen stå på plats 0 och den korta på 1 vid start. Index räknas modulo ringlängden i riktningen från lång till kort. Låt $b_i$ vara platsens enda fysiska granne utanför ringen om den finns. För den första sexstegsregeln och minst nio ringplatser gäller följande kriterier.

1. Alla baser $b_i$ måste finnas. Den första långa grenens yttersta nod får inte vara $b_{-3}$ eftersom den första korta markeringen måste få plats där.
2. För varje $i$ måste $b_{i-3}, b_i, b_{i+1}, b_{i+2}$ vara fyra olika noder. Alla behövs samtidigt i läget 100111. Det innebär också att en kort gren aldrig spärrar en annan gren som behövs under steget.
3. Precis när en lång gren skapas på plats $i$ är de andra upptagna baserna $b_{i-4}, b_{i-1}, b_{i+1}$. Ta alla fysiska grannar till $b_i$ utanför ringen och stryk dessa tre. Kalla återstoden $D_i$. Detta är exakt regelns fria val av yttersta nod.
4. Nästa tillfälliga markering behöver $b_{i-3}$. Efter att den har tänts kortas den långa grenen igen. Därför är just $b_{i-3}$ det enda möjliga hindret bland valen i $D_i$ innan den nya spetsen frigörs.

**Obegränsad rörelse är möjlig** om 1–2 gäller och varje $D_i$ innehåller minst ett alternativ skilt från $b_{i-3}$. **Alla val är säkra** om dessutom inget $D_i$ innehåller $b_{i-3}$. Nödvändigheten följer av att samtliga platser måste passeras. Tillräckligheten följer genom att upprepa de sex stegen, där föregående spets släcks före nästa förlängning. På kortare ringar fastnar redan den ideala tabellregeln i de testade storlekarna 6–8.

[Efterprovet](../experiments/relay/holdout.cjs) beräknar kriterierna från de fysiska länkarna och jämför med en separat genomgång av alla nåbara tillstånd. Det använder aldrig kriterierna för att välja händelse.

## Tillväxt

För en fast graf med V noder och E länkar kan ingen följd av bitinverteringar ändra V eller E. Antalet tända länkar kan ändras, men är begränsat av E. En växande aktiv ring kan i princip använda en reserv av befintliga länkar. 25R:s fysiska tillväxt med två nya noder per framsteg är omöjlig här. Försöket jämställer inte bitbyten med sekunder eller förflyttningar med partiklar.
