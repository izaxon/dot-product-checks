# 25J · En lag för vändningar på två kedjor

[Resultat](phase.md) · [Regeln i 25I](25i-math.md) · [Kontroll av kedjor](../experiments/phase/witness.cjs)

Det här är en härledning efter mätningen. Den ger ett tillräckligt villkor för fortsatt gemensam rytm när pulserna redan har byggt en viss struktur. Den förutsäger inte vilka initialtillstånd som kommer att bygga den.

## Villkor som kan läsas av grafen

En T-nod är en nod i minst en triangel. En **kedja** består av $m\ge2$ separata triangelblock. Mellan varje par av på varandra följande block finns en länk. I ett genomgående block ansluter kedjan vid två olika hörn. Det tredje hörnet har en granne utanför alla trianglar. Sådana grannar kallas här stöd. Flera hörn får ha samma stöd.

Vi har två åtskilda kedjor med samma $m$. I var och en av de två ändarna gäller ett av två villkor för båda kedjorna.

- **Förbindelse** ($e=0$). Ändblocken sitter ihop med en länk mellan kedjorna. Vardera ändblocket har ett hörn mot kedjans insida, ett mot motsatta kedjan och ett mot ett stöd.
- **Stopp** ($e=1$). I varje ändblock har båda hörnen utanför vägen in mot kedjan var sitt stöd. Här betyder ett stopp en lokal vändning. Alla noder i grafen har fortfarande tre grannar.

Omedelbart efter en gemensam vändning går båda pulserna från det nyss lämnade ändblocket till nästa block i respektive kedja. Beteckna änden bakom dem med $a$ och änden framför dem med $b$, där $a,b$ är respektive värde på $e$. En fullständig spegling av resten av grafen krävs inte.

## Sats

Antalet steg $g$ till nästa gemensamma vändning, kedjelängden $m'$ direkt därefter och följande mellanrum $g'$ ges av

$$g=2(m-1)-b,\qquad m'=1+g,\qquad g'=2g-a.$$

Ändarna byter roller efter varje vändning. Inga andra vändningar sker under passagen. Pulserna förblir på separata kedjor.

### Bevis

En delning kan aldrig ge en tidigare orörd nod utanför trianglarna en triangel. Varje nytt hörn har precis en yttre granne, och två hörn i samma nya triangel har olika yttre grannar. Därmed förblir orörda stöd utanför trianglarna.

Vid ankomst till första hörnet i ett genomgående block är en av de andra två portarna på väg mot ett hörn med T-granne i nästa block, den andra mot ett hörn med stöd. [Portregeln](25i-math.md) skickar pulsen till det första av dessa. Efter delningen har mottagaren en T-granne bakom sig och en framför. Det gamla tredje hörnet har förlorat sin triangel. Pulsen går därför vidare. De två besökta hörnen blir två nya block. Det gamla tredje hörnet blir ett stöd för de nya blocken. Detta följer eftersom dess båda nya grannar varken är förbundna med varandra eller med det gamla stödet.

Vid en **förbindelse** är motsatta ändblocket intakt när valet vid första hörnet görs. Båda pulserna fortsätter till sitt andra hörn och delar sina första hörn samtidigt. Nu har grannen över länken förlorat sin triangel. Endast ingången kommer från en T-nod, så båda vänder på andra steget. Två nya block bildas per sida och förbindelsen ärvs. Utan den andra pulsens senaste delning skulle grannen över länken fortfarande vara T och den kvarvarande pulsen skulle ha fortsatt över.

Vid ett **stopp** har båda återstående hörnen stöd. Inget av dem markeras av portregeln. Pulsen vänder därför redan vid första hörnet. Detta hörn blir ett nytt ändblock. De båda andra gamla hörnen förlorar sin triangel och blir stöd till det nya blocket. Om stoppet nås efter minst två steg i passagen påverkas det inte av att den andra pulsen utelämnas i föregående steg.

Startblocket lämnas orört. Varje genomgående block tar två steg. Slutblocket tar två steg vid förbindelse och ett vid stopp. Därav $g=2(m-1)-b$. Varje steg bidrar med ett nytt block utöver det orörda startblocket. Därav $m'=1+g$. Nu är $a$ den bortre änden, så $g'=2(m'-1)-a=2g-a$. Samma villkor gäller för nästa passage. Detta sluter induktionen.

## Två konkreta basfall

Nodnamnen nedan följer [körningen](../experiments/phase/run.cjs). De har ingen roll i vägvalet. Kedjorna listas från det nyss lämnade blocket till den bortre änden.

### En extra delning av 3 före första steget

Ersätt 3 med triangeln (7,8,9) mot 0,1,6 i den ordningen. Starta på 0→1 och 4→5. Tabellen visar ingång, mottagare och vald granne på grafen **före** respektive delning.

| Steg | A | B |
|---:|---|---|
| 1 | 0→1→0 | 4→5→4 |
| 2 | 10→0→7 | 14→4→14 |
| 3 | 17→7→8 | 21→14→13 |
| 4 | 22→8→12 | 25→13→11 |
| 5 | 29→12→29 | 32→11→32 |

I steg 2 ser 0 två T-grannar, 7 och 10. När B delade 5 förlorade 4 sin triangel. Utan den delningen skulle 0 se tre T-grannar och ha skickat A tillbaka. Vid 4 finns bara en T-granne, 14, så B vänder. I steg 5 ligger 12 och 11 i samma triangel med 10. De två övriga hörnens yttre grannar är T för vardera mottagaren. Därför byts två inre portar, och båda pulserna som kommer utifrån vänder. Om B utelämnas från steg 4 har 11 fortfarande yttergrannen 13, som förlorade sin triangel vid delningen av 14. A skulle då välja en inre port. Motsvarande gäller när A utelämnas.

Efter steg 5 är riktningarna 36→29 och 39→32. Kedjorna är

- A med (34,35,36), (28,29,30), (22,23,24), (16,17,18).
- B med (37,38,39), (31,32,33), (25,26,27), (19,20,21).

Förbindelserna är 34–38 och 16–19. Stöden är 6, 9, 10 och 15. Här är $m=4$, $a=b=0$ och första mellanrummet sex. Därför är de gemensamma vändtiderna från steg 5 exakt

$$t_j=5+6(2^j-1)=6\cdot2^j-1,\qquad j=0,1,2,\ldots$$

Båda vänder också i steg 1, men bara B i steg 2. Delning av 6 i stället är spegelbilden.

### Fyra stegs försprång från start

Efter fyra egna steg för A är riktningarna 17→9 och 4→16. B vänder vid första gemensamma steget. A fortsätter. Efter gemensamt steg 4 har båda vänt och ligger på 39→32 och 42→35.

- A med (37,38,39), (31,32,33), (25,26,27), (19,20,21).
- B med (40,41,42), (34,35,36), (28,29,30), (22,23,24).

Förbindelsen bakom dem är 38–41. I andra änden har 19 och 21 stöden 7 och 17, medan 22 och 23 har stöden 17 och 18. Här är $m=4$, $a=0$, $b=1$. Därmed följer mellanrummen 5, 10, 19, 38, 75, 150, 299, 598, … exakt. Vändningar vid stoppen kvarstår om den andra pulsens senaste bidrag utelämnas. Vid förbindelsen försvinner vändningen i den kontrollen.

## Gräns för slutsatsen

[Kontrollen av kedjorna](../experiments/phase/audit.cjs) använder de observerade mellanrummen för att föreslå kedjelängd och ändtyper. Sedan kontrolleras samtliga nödvändiga länkar, trianglar och stöd i själva grafen. Det är en efterhandsverifiering av satsens villkor, inte ett blindtest av träffsäkerhet. Gemensamma framtida vändtider gör inte de fullständiga tillstånden identiska. Utrymmet utanför kedjorna kan bära olika historia.
