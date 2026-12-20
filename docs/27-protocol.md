# 27A–C · Kan vågen själv byta grannar?

[H1](foundation.md) · [Gränsen för R](26-math.md) · [Våglagen](25z-math.md)

Vi ändrar en enda sak i R. Två länkar får byta plats när energin är exakt densamma före och efter. Inga koordinater, kopior eller särskilda startfaser. Vi ger fortfarande en startgraf, en tidsparameter och ett komplext värde per nod. Grafen är en del av tillståndet. Den lagrar vilka länkar som finns.

## 27A · En lokal händelse

På en enkel väg a–b–c–d genom fyra olika noder kan ab och cd ersättas med ac och bd om de senare saknas. Låt Δ vara de två nya länkenergierna minus de två gamla enligt R. När Δ passerar noll under utvecklingen, med skild från noll tidsderivata, sker bytet i modellen U. Låt z vara exakt oförändrat vid händelsen. Båda riktningarna genom noll räknas. I modellen S sker bytet endast när Δ går från positivt till negativt. R med oförändrad graf är kontroll. Inga ändringar vid konstant noll eller vid startögonblicket. Identiska grafbyten via olika vägar räknas bara en gång. Redovisa problem vid samtidiga eller ackumulerade händelser.

Härled lokalitet, bevarande av energi, norm och komplex fältsumma samt vad som kan sägas om reversibiliteten. Kontrollera direkt före och efter varje byte. Pröva U med komplexkonjugering och bakåtläsning av händelser. Pröva både U och S med omnumrering. Kontrollerna ska också omfatta gemensam fasrotation och en konstant start. Kräv maximalt hopp i energi under 10⁻⁹ och drift i invarianta storheter under 10⁻⁵ i resultatkörningarna. Jämför minst två stegstorlekar samt en oberoende kort integration. Långtidsbanor får skilja sig. Rapportera skillnaden mellan noggrannhet i en bana och i utfall över starter. En finit sökning av nollställen kan missa två täta passager.

## 27B · Form eller bara byte av grannar?

Testa sammanhängande enkla slumpgrafer med grad tre. Storlekar 32, 64, 128 och 256 med 16 frön 270001–270016 per storlek och separata slumpströmmar. Slumpa genom parning av halvkanter med avvisning av ogiltiga förslag. Alla får intensitet 1/N och oberoende faser över hela cirkeln. Jämför U, S och R från samma tillstånd. Dessutom prövas U från ett rotationssymmetriskt slumpfält på den komplexa enhetssfären, oberoende av grafen. Ingen signal matas in under utvecklingen.

Följ till tid 24, mät varannan tidsenhet från 0. Jämför medelvärdet över tiderna 18, 20, 22 och 24 mot startgrafen. Mät medelavstånd över alla olika nodpar, medelstorlek av hoppbollar med radie 3 inklusive centrum, trianglar, andel ursprungslänkar kvar och antal byten. Ett tecken på förlängning kräver på samma graf minst 10 procent längre medelavstånd och minst 10 procent mindre bollar. För godkänt krävs detta i minst 13 av 16 fall vid både 128 och 256 noder. Som separat skalkrav ska lutningen log₂ av kvoten mellan medianavstånden vid 256 och 128 öka med minst 0,10 mot starten. Inget av dessa ändliga mått räcker för en asymptotisk dimension. Om det finns anledning utökar vi storlekarna senare.

## 27C · Vad märker vågen?

För varje slutgraf, mät hur mycket det momentana vågsvaret på ett nytt litet fält förändrats. Pröva genom att låsa grafen som ett analysinstrument och jämför mot samma sond på startgrafen. Kontrollera även att byte av startfaser verkligen ändrar vilka länkar som bildas i en levande körning. Bestäm separata svarsmått före dessa prov. En ändrad respons kan bero på att nodernas roller bytts även om nätets globala form är oförändrad.

Om byten ensamma visar sig otillräckliga ska en avsiktligt riktad regel särredovisas mot en kontroll där grafens ombyggnadsregel verkar utan vågen. Ett nästa delmål är att undersöka möjligheten till koncentration med rörliga grannskap. Redovisa vilka resultat som är konsekvenser av valda regler och vilka som framträder utan uttryckligt geometrimål.
