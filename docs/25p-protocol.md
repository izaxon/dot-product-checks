# 25P · Förhandsprotokoll för att skapa en sluten väg

[25O](sprout.md) · [Grundhypotes](foundation.md)

Kan en enda tänd länk bli en sluten väg som bär två pulser, växer och får en gemensam rytm? Starta i ett enkelt sammanhängande trevalent nät utan trianglar. Slumpa alla fysiska kopplingar först. Tänd en enda av länkarna likformigt. Inga övriga bitar är tända. Det fysiska nätet innehåller cykler, men det finns varken en utpekad bana, en tänd cykel, en förgrening eller ett pulsmönster. Vi tillåter en initial informationsbit i tillstånd ett och prövar inte start ur ett tomt nät.

## Tre parallella regler

Behåll samtliga val i 25O under hela körningen. Välj likformigt bland lagliga händelser. Grad räknar bara tända länkar. Ändarna nedan är noder av grad ett och mörka noder har grad noll. Ingen regel frågar om det redan finns en tänd väg mellan ändarna.

- **Kontroll, old.** Enbart 25O.
- **Tändning, link.** Lägg till valet att tända en befintlig släckt länk mellan två ändar.
- **Ny bro, bridge.** Lägg i stället till ett val per mörk nod w och oordnat par av dess grannar u, v som är ändar och saknar direkt fysisk länk till varandra. Behåll kontakterna med w släckta. Dela den andra släckta länken vid u med en ny nod a och motsvarande länk vid v med en ny nod b. Tänd u–a, a–b och b–v. Låt de båda yttre länkarna från a och b till de gamla grannarna förbli släckta. Därmed får alla noder tre grannar. Detta är ett lokalt byte av flera länkar. Den nya vägen fanns inte som fysisk länk vid starten.

## Mätning

Använd 4 096 nya graffrön per storlek 18, 20, 22, 24, 26 och 28 noder med generatorn från 25M. Graffrö g = 50 000 000 + 100 000 gånger antalet noder + löpnummer 1–4 096. Välj startlänken med första slumptalet från g + 10 000 000. Använd fyra händelsefrön per start, g + 20 000 000 + j gånger 1 000 000 för j = 0, 1, 2, 3. Samma start och frö i varje jämförelse. Redovisa både körningar och skilda graffrön.

- Registrera om första slutningen sker inom 64 regelsteg, även om den föregås av rörelse. Registrera dessutom om slutningen kommer före alla framsteg och vändningar.
- Huvudträff kräver slutning före första framsteg och vändning. Följ den skapade ringen från slutningen. Kräv minst sex ringnoder vid slutningen och att alla framsteg förlänger just denna ring. Ingen andra cykel får uppstå. Före första vändningen och inom 64 steg ska nätet uppfylla 25O:s tillräckliga villkor för fortsatt rörelse, med tillägget att inget nytt slutningsval är möjligt. Det är tillåtet att uppfylla villkoret direkt vid slutningen.
- Simulera därefter till sju vändningar med högst 2 048 regelsteg totalt. Kräv att samma par följs, att båda går framåt mellan första och sjunde vändningen och att de sex positiva intervallen i antalet framsteg fördubblas exakt. Kontrollera även intervallen i samtliga regelsteg. Avsluta när huvudträff blivit omöjlig efter första slutningen, vid stillastående eller vid gränsen. Detta är ett konservativt test av en bestämd mekanism.
- Särredovisa hur ofta ingen läsbar puls funnits före slutningen, och hur ofta första läsbara pulsen kommer strikt efter den. Kontrollera omnumrering, trevalens, sammanhang, aktiv cykelrang och hela följden på träffarna. Pröva om det utökade villkoret verkligen räcker matematiskt. Undersök vilka antaganden som återstår även vid positivt utfall.
