# 28A · Vad gör ett enda byte med vågen?

I efteranalysen av [27P](27-transfer.md) gick 75,25 procent av nytillkomna par mellan vågens avlästa grupper ett halvt tidssteg efter första observationen. En kontroll där alla byten stoppades från mätningen före gav 52,07 procent på samma par. Detta jämför hela förlopp. Här isolerar vi ett byte på nya starter.

## Prov

Använd den gradnormaliserade varianten i P med oberoende slumpamplituder och faser, lika många noder av grad två och fyra, tolv frön 281001–281012 vid vardera 256, 512 och 1024 noder. Kör till tid 160 med maxsteg 0,0025. Halvera steget på de första tre fröna vid varje storlek. Spara tidsstämplade byten och hela tillståndet var 0,5. Ingen annan ändring av utvecklingsregeln.

Från tid 96,5 till 160, välj **första bytet per icke-tomt halvintervall**. På så sätt går det att återskapa fältet vid bytet med exponentiering på den senast observerade grafen. Redovisa antalet observationer per körning. Det är ett villkorat urval som kan överrepresentera isolerade byten. Kontrollera energilikheten, de faktiska länkarna och tecknet på ändringen i kvadrerad fart.

## Två alternativa fortsättningar

Kopiera exakt samma fält vid händelsen. I ena kopian utförs endast detta byte, i den andra behålls gamla grafen. Frys båda graferna från denna tidpunkt och låt vågen gå 0,5. I vardera kopian läs av indelningen enligt 27K med bilden vid bytet och den följande bilden. Jämför samma två tillkommande länkar i båda fallen. Gör motsvarande mätning på de borttagna länkarna. Det här är ett aktivt prov av orsak i modellen. Varken spåren eller det hypotetiska utfallet är en fri prognos.

Primärt mått är skillnaden i andel tillkommande länkar mellan grupperna, med bytet minus utan bytet, per körning. Kräv minst tio procentenheters förbättring i minst tio av tolv körningar vid varje storlek. En körning utan observerade byten saknar mätvärde och kan inte ge stöd. Kontrollera även vändningen på borttagna länkar, ett tecken på om skillnaden är specifik för vilka grannar som bytts. Redovisa halverat steg separat. Inga enskilda länkar behandlas som statistiskt oberoende försök.