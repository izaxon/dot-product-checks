# 25I · Förhandsprotokoll för två pulser i samma växande nät

18 december 2026 · [H1](foundation.md) · [25G](single.md) · [25H](reader.md)

Kan två samtidiga pulser ändra varandras vägval genom att förändra nätet, även när de aldrig behöver använda samma nod under mätningen? Vi skiljer ett ändrat beslut från att det bara råkar finnas nya noder längs vägen.

## Gemensam regel

Tillståndet är en enkel sammanhängande trevalent graf och en mängd tända riktade kanter. Ingen dubbel beläggning i samma riktning. Läs alla ankomster på den gamla grafen. Beräkna för var och en samma lokala portpermutation P som i 25G. Dela varje träffad nod exakt en gång till tre sammanbundna hörn, ett för varje gammal granne. En gammal kant ärvs i båda ändar även när båda delas. Sänd varje puls i sin valda riktning längs den nya versionen av den gamla kanten. Inga inre kanter tänds i detta steg.

Vi prövar bevarat antal, invers på bildmängden, omnumrering och oberoende av ordningen på pulserna. Pröva även samtidiga ankomster till samma nod och möten i motsatta riktningar. Etiketterna A och B är endast mätprotokoll. De påverkar inga beslut.

## Huvudserie

Utgå från prismat i 25G, numrerat som i koden där A→B är 0→1 och B′→B är 5→1. Använd följande starter.

- Vid tid noll prövas alla 18 val för den första pulsen och alla 17 andra riktningar för den andra.
- Ge även den första pulsen 1, 4, 12, 28 eller 60 stegs försprång från vardera 0→1 och 5→1. Placera därefter en andra puls på varje ledig riktad kant i den aktuella grafen, en körning per placering.
- Följ båda i 128 gemensamma steg. Från exakt samma graf vid insättningen körs två ensamma kontroller, en för varje puls. Kontrollen med bara den nya pulsen behåller den gamlas historiska spår och tar bort alla nya ingrepp från den. För att jämföra även utan tidigare spår, följ samtliga ursprungliga riktade prismakanter genom försprånget. När den nya pulsen startar på en av dem, kör den dessutom ensam på motsvarande riktning i det ursprungliga prismat. Övriga nya kanter saknar sådan exakt motsvarighet och redovisas separat.

## Mått och krav

- Registrera vid varje vägval om pulsen vänder tillbaka via ingången eller fortsätter via en annan port. För varje puls är en **effekt** minst ett avvikande sådant beslut i jämförelse med dess ensamkontroll från insättningsgrafen. Spara första avvikelsesteg (1–128) samt antal avvikelser. Vi räknar inte enbart ett byte mellan två framåtvägar. Det första beslutet måste alltid stämma med kontrollen.
- Registrera första gemensamma mottagare, första motsatta färd på samma kant samt första delade ändnod oavsett riktning. Kontrollera alla tillstånd från insättningen till och med efter steg 128. Ett kontaktfritt fall kräver fyra olika ändnoder vid varje tidpunkt.
- Strängare prövning. Varje nod vid insättningen inleder ett eget område. Vid en delning tillhör alla barn förälderns område. För varje puls samla alla områden för båda ändarna av dess riktade kant vid samtliga 129 tidpunkter. Kräv att de båda mängderna är disjunkta även över olika tider. Detta hindrar inte att en puls kan se förändringar i sitt lokala grannskap.
- Rapportera antal försök, kontaktfria, områdesseparerade, ensidiga respektive ömsesidiga effekter inom dessa grupper. Ange både antal med och utan försprång. En existensdemonstration av ensidig eller ömsesidig påverkan kräver minst ett områdesseparerat fall av respektive slag med visat lokalt orsakssamband. Granska den första skillnaden manuellt på grafnivå och kontrollera att den kommer av nya delningar efter insättningen. En ensam skillnad vid ett direkt möte räcker inte. Ingen slutsats om oändlig tid enbart från 128 steg.
- Kör alla huvudfall baklänges efter omnumrering och byte av ordning på pulserna. Kontrollera att insättningsgraf och riktade bitar kommer tillbaka. Kontrollera en separat implementation på små fall, alla 4 096 beläggningar av K₄ i ett steg samt alla oordnade par av olika riktade kanter på de åtta små graferna i 25G:s katalog under 128 steg. På katalogen följs samma kontakt- och effektmått mot ensamma kontroller. Undersök analytiskt om inversen fungerar även för fler än två pulser.

Redovisa eventuella extra sökningar eller längre körningar som efterprov. Detta är exakta antal på valda grafer. Symmetrirelaterade starter är inte oberoende observationer. Ingen fysisk kraft, energi eller räckvidd utanför den lokala regeln förutsätts.
