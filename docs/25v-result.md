# 25V–X · En bit i taget med exakt energi

[Slutrapport](25z-result.md) · [Interaktiv jämförelse](energi-och-rum.html) · [25U](25u-result.md) · [Protokoll V](25v-protocol.md) · [Protokoll X–Y](25xy-protocol.md)

**En vändning går att bygga.** Först prövade vi regler valda enbart för att flytta en ensam puls. Ingen garanterade nya möten. När vi uttryckligen krävde en vändning och lämnade en tom plats mellan pulserna gick det att bevisa både energibevarande och återkomst. På förgrenade nät finns en lokal spärr för samma energi.

## 25V · Urval före mötesprovet

På en ring har varje plats en inre och en yttre bit. Vi skriver `0 = 00`, `1 = 10`, `X = 01` och `2 = 11`. En ren puls `21` rör sig åt höger och `12` åt vänster. En händelse väljs bland alla tillåtna. Inget separat minne anger fas eller turordning.

- D summerar Hammingavståndet mellan grannar. Samma bitmönster överallt kostar noll.
- P adderar ett för varje par av identiska, icke-tomma grannar. På ett sammanhängande nät med minst två noder är bara tomt tillstånd kostnadsfritt. För D och P tillåts ändringen av en bit bara om summan över berörda länkar är oförändrad. Båda ger fyra för en isolerad puls på ringen.
- B räknar tända bitar. En puls kostar tre. Flytta en tänd bit till en ledig grannplats på samma spår. Det ändrar två bitar. Minst tre sådana steg behövs för `210 → 021` eftersom de sammanlagda förskjutningarna på spåren är två och ett. Av tre kortaste ordningar kunde bara `210 → 201 → X11 → 021` genomföras entydigt med våra spegelsymmetriska villkor. Vi sökte kortaste villkor per steg på utbytesparet med noll, en eller två extra platser på varje sida.

Tom bakgrund och en ensam puls i vardera riktningen kontrollerades på 12, 16, 19 och 31 platser. [Kandidaterna](../experiments/conserve/frozen.json) låstes i [d57349f](https://github.com/izaxon/dot-product-checks/commit/d57349fc3a4cac7598fecfbfd94f684b6a7179b3) före de nya mötesproven. Vi kände redan till 25U:s resultat utan filter. Tabellen räknar olika funktioner **inom** varje energimodell.

| Modell | Klarar ensam puls | Olika funktioner | Nåbart stopp | Utan stopp men med fälla | Säker återkomst |
|---|---:|---:|---:|---:|---:|
| D | 124 av 124 | 109 | 100 | 9 | 0 |
| P | 12 av 124 | 6 | 0 | 6 | 0 |
| B | 18 av 18 | 10 | 10 | 0 | 0 |

Starten var `2100000012000000`. För ett rent par är g antalet tomma platser framför pulserna. Vi krävde upprepade besök både vid g ≤ 2 och vid g ≥ 8. Ett nåbart stopp räcker för underkännande även vid likformigt slumpval eftersom vägen dit har positiv sannolikhet. Tre D-grafer (69, 70, 72) nådde taket 100 000 rotationsklasser efter att stopp redan hittats. Deras övriga möjligheter är ofullständigt kartlagda.

I vart och ett av de 15 återstående fallen har grafen 88 tillstånd upp till rotation och 176 övergångar. Från varje tillstånd kan man nå fyra slutna varianter av `Xa0bX` med a och b i {1, 2} och tomt i övrigt. Inuti gruppen växlar bara a eller b. Vid likformiga val når man därför gruppen med sannolikhet ett. En särskild valföljd kan undvika den. Ingen av de 125 kombinationerna klarar ens det svagare sannolikhetskravet, och därmed heller inte kravet för varje valföljd eller det strängare testet från 25T.

[Alla möten och stoppvittnen](../experiments/conserve/meet.csv) · [Oberoende kontroll](../experiments/conserve/audit.py) · [Sammanställning](../experiments/conserve/summary.json)

## 25W · Varför en tom plats ändrar svaret

P ger åtta för startparet. På tom bakgrund kostar `2112` sju och `1221` fem. Den exakta kontakten från 25T är därmed förbjuden. Däremot har både `21012` och `12021` energi åtta. Vi **valde** dessa former efter 25V och konstruerade följande krav.

| Situation | Tillåtna delsteg på vänstra sidan |
|---|---|
| Fri rörelse | `210 → X10 → X20 → X21 → 021` |
| Vändning | `21 → X1 → X2 → 02 → 12` |

Högra sidan speglas. [Konstruktionen](../experiments/reflection/design.py) använder 24 platser och sammanställer kraven till [58 aktiva ord](../experiments/reflection/rule.json) upp till spegling, med radie fem. Övriga ord ger ingen ändring. Ett ord får bara ange en bit som är tillåten i samtliga förekomster. Minst ett steg måste finnas när rörelse krävs. Vi behöver inte erbjuda alla teoretiskt tillåtna steg. [Kontrollen](../experiments/reflection/verify.py) jämför de två berörda länkarna vid varje aktivt ord. Därför bevaras P även utanför de studerade förloppen.

### Sats om återkomst

För n ≥ 13 och två rena motriktade pulser med minst en tom plats i båda mellanrummen fullbordas första vändningen efter $4(g-1)+8$ händelser. Därefter är intervallet mellan fullbordade vändningar alltid $4(n-4)$ händelser, oberoende av valordning. Inget krav på rättvis schemaläggning behövs.

**Bevis.** Under färd räknas g från de senaste hela pulspositionerna. Låt p och q vara antalet avklarade delsteg på vardera sidan, mellan noll och tre. Varje påbörjad rörelse reserverar en plats. Kravet är $g\ge 1+[p>0]+[q>0]$. En påbörjad rörelse får fortsätta. En ny får starta om det finns en ledig plats utöver de reserverade och den sista tomma platsen. När en rörelse slutförs minskar g med ett och dess fas nollställs. Då minskar $4(g-1)-p-q$ med ett, precis som vid varje annat färdsteg. Värdet når noll exakt vid `21012`. Vändningen kräver fyra steg per sida i valfri tillåten sammanflätning. Sedan är g lika med n − 5 i den nya färdriktningen. Formeln följer.

Det återstår att visa att ordtabellen alltid ger minst ett sådant steg och aldrig något annat. [Fullständig kontroll av fasfallen](../experiments/reflection/test.json) ger detta för n = 13–28, inklusive de 24 ofullbordade vändningsfallen. På n ≥ 29 ryms de två blocken i högst sex platser. Minst en tom lucka har då längd minst tolv. En nolla där kan tas bort utan att ändra något fönster med elva platser som innehåller en aktiv bit, bortsett från förskjutning. Inget sådant fönster når över luckan. Helt tomma fönster är inaktiva. För en lång främre lucka är startvillkoret fortfarande uppfyllt. Därmed reduceras kontrollen stegvis till n = 28. För n = 9–12 finns motexempel mot våra konstruktionskrav.

Som separat kontroll byggdes [hela nåbarhetsgrafen](../experiments/reflection/all.json) direkt från bitarna för åtta storlekar upp till 127. Vid n = 16 finns 15 630 336 valföljder mellan två färdiga vändningar. Alla tar 48 steg. Från starten i 25V sker första kontakten efter 20 steg och vändningarna efter 28, 76 och 124. Garantin gäller händelser, inte fysisk tid eller bevarad individuell identitet.

## 25X · En gräns som gäller alla regler med P och en bit per steg

Anta en enkel triangelfri graf med lägsta grad tre. Bara ändpunkterna på en länk är tända från början. Vid första tändning utanför dessa två platser kan den nya noden ha högst en tänd granne, annars skulle den ingå i en triangel. Minst två tomma grannar kostar en enhet till vardera. Den eventuella tända grannen kan sänka kostnaden med högst ett. Alltså är ändringen i P minst ett. **Ingen ordning och inget val av större läsradie kan öppna en tredje plats.**

[Kontroll på 16 nät](../experiments/bridgefield/graphs.json) gav samma svar för alla 3 200 riktade startlänkar. Vi tillät dessutom alla 16 värdepar på ändpunkterna före första spridningen, även onåbara. Slutsatsen gäller denna energi, denna starttyp och en bit per händelse. Fler samtidiga ändringar, andra energier eller mer utbredda starter är öppna fall.
