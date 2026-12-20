# 25T · Samma rytm, olika mötesplatser

[Grundhypotes](foundation.md) · [25S](relay.md) · [Förhandsprotokoll](https://github.com/izaxon/dot-product-checks/blob/79add9c6922fc556c5c483b3e0df471c7d211033/docs/25t-protocol.md) · [Bevis](25t-math.md) · [Simulator](samma-rytm.html)

**En enda lokal tabell räcker för att två förberedda pulser ska röra sig, mötas, vända och fortsätta.** På en ring med 16 platser kan nästa möte börja på nio olika ställen. Samtliga 9 663 676 416 möjliga valföljder från färdig vändning till färdig vändning tar exakt 52 bitbyten. Den som väljer mellan tillåtna steg påverkar mötesplatsen, men kan inte ändra intervallet.

Ladda ned [samma-rytm.html](samma-rytm.html) och öppna filen direkt. Ringarna börjar likadant. A och B väljer i motsatt ordning när flera bitar får ändras. Dra reglaget till steg 48 och sedan 52. Byt till **25T · tre delade villkor** för efterprovet eller till **25S** för jämförelsen.

## Vad ligger i modellen?

Ringen är fast och redan tänd. Varje plats har två sidolänkar med en bit vardera. 0 betyder släckt gren, 1 tänd innerlänk, 2 båda tända och X enbart tänd ytterlänk. Den lösa spetsen X från 25S är tillåten. En ensam puls går genom formerna **210 → X10 → X11 → X21 → 021** eller deras spegelbilder.

Varje plats läser fyra grannar åt båda håll och sin egen gren. Det lokala ordet och dess spegelbild ger samma beslut om mittplatsen. Beslutet är vila, invertera innerbiten eller invertera ytterbiten. En yttre väljare utför ett tillåtet bitbyte åt gången. Uppdateringen har inga anrop för rörelse eller möten, inga positionsnummer och ingen lagrad fas.

Vi valde startformen, de önskade förflyttningarna och målet **2112 → 1221** vid kontakt. Resultatet visar att dessa krav går att förena i en lokal regel. Vändningen är ett mål i sökningen. Vi har inte visat att den uppstår spontant ur en regel som bara tränats på fria pulser.

## Huvudprov

På en ring med 24 platser prövades fyra förflyttningsföljder från 25S och fem läsavstånd. När samma läsning förekom på flera ställen förkastades varje bitbeslut som skulle ge ett fel någonstans. Därefter krävdes minst ett säkert steg i varje läge utom tom bakgrund. Fyra av tjugo kombinationer fungerade. De hade radie fyra eller fem och började med att lämna en lös spets. [Sökresultat](../experiments/unified/search.json).

Den [valda tabellen](../experiments/unified/rule.json) har 53 aktiva ord efter gallring. Radie tre räckte inte när två pulser ville ta den sista lediga platsen. [Beviset](25t-math.md) förklarar varför fyra räcker för den valda följden och visar att intervallet gäller på alla ringar med minst elva platser.

| Ringplatser | Startavstånd | Nåbara lägen upp till rotation | Tillåtna övergångar | Bitbyten mellan färdiga vändningar |
|---:|---:|---:|---:|---:|
| 12 | 9 | 95 | 142 | 36 |
| 13 | 10 | 111 | 174 | 40 |
| 16 | 13 | 159 | 270 | 52 |
| 19 | 16 | 207 | 366 | 64 |
| 31 | 28 | 399 | 750 | 112 |
| 64 | 61 | 927 | 1 806 | 244 |

Alla 137 startavstånd klarade samtliga valföljder. Vi hittade varken stopp eller cykler som undvek nästa möte. På varje storlek klarade även en ensam puls båda riktningarna. Ingen valföljd från en färdig vändning kunde lämna den ena pulsen helt orörd fram till nästa kontakt. I [efterkontrollen](../experiments/unified/proof.json) gav 10 platser fyra stopp och 9 platser sex stopp.

**Kontroller.** 25S:s valda fyrastegsregel gav fem stopp på 16 platser över alla startavstånd. När vi tog bort ett ord i taget från 25T misslyckades 38 borttagningar på samtliga sex storlekar. De återstående 15 orden behövdes i den bredare uppsättningen krav under sökningen men användes aldrig från de rena startlägena i testen. Vi gör inget anspråk på minsta möjliga tabell. [Verifiering och borttagningar](../experiments/unified/checks.json).

## Efterprov · Går det att återanvända själva besluten?

Huvudtabellen har en svaghet jämfört med vår ursprungliga ambition. Av de 38 ord som användes på 16 platser användes fyra enbart under vändningen. I huvudprovet blir de två inre grenarna långa och sedan de yttre korta. Formen 2222 passeras alltid.

Vi gjorde därför ett nytt sökprov på 24 platser efter huvudtestet. Vi behöll rörelsens nåbara beslut och prövade de 24 ordningarna för vändningens fyra bitbyten. Vi krävde nu att varje beslut som används under en vändning också ska kunna utlösas av en ensam puls på tom bakgrund. En mask anger vilka av det lokala ordets 18 bitar som måste stämma. Båda läsriktningarna prövas.

Två spegelvända ordningar fungerade med den använda sökmetoden. Den ena är **2112 → 2212 → 1212 → 1222 → 1221**. Den andra vänder på läsriktningen. [Varianten](../experiments/unified/shared.json) använder 28 exakta ord under rörelse och tre delade villkor som inverterar ytterbiten. Inget av de 28 exakta orden används under själva vändningen. Alla tre villkor aktiveras även under fri rörelse. Två av dem kan ge samma beslut på en ensam puls. De räknas då som en enda tillåten bitändring.

Denna variant klarade samtliga valföljder på samma sex storlekar samt 11 och 24 platser. På 16 platser blev det 4 831 838 208 valföljder med samma intervall på 52 bitbyten. Resultatet är ett efterprov på redan kända teststorlekar. Det allmänna beviset ovan gäller huvudtabellen. [Data från efterprovet](../experiments/unified/proof.json).

## Vad betyder rytmen?

En färdig vändning lämnar $n-4$ platser framför pulserna tillsammans. Varje förflyttning förbrukar en plats och kostar fyra bitbyten. Vändningen kostar fyra till. Alltså blir intervallet $4(n-4)+4$. Exakt antal lokala händelser är ett enklare påstående än en fysisk tidsperiod. Vi antar dessutom att tillåtna händelser fortsätter att utföras, en i taget.

Ringen växer inte. Vi har inte undersökt spontant bildade pulspar, tre samtidiga pulser eller om identiska pulser fysiskt ska tolkas som reflekterade eller passerande. Nästa skarpa test är att ta bort alla krav på möten under sökningen och sedan mäta vilka växelverkningar en enkel regel för fri rörelse faktiskt ger.

## Reproduktion

Kör från projektroten med Python 3.11 eller senare. Beräkningarna använder standardbiblioteket och 25S:s sparade sökresultat. Sista kommandot testar simulatorn med Node.js, Playwright och Chromium. CHROME_BIN kan ange en lokal webbläsare. Testat utan nät vid 360 och 1 080 pixlars bredd.

```sh
python experiments/unified/synthesize.py
python experiments/unified/verify.py
python experiments/unified/shared.py
python experiments/unified/proof.py
python experiments/unified/build.py
node experiments/unified/ui.cjs
```
