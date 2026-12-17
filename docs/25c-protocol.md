# 25C · Förhandsprotokoll för vägval utan vänster och höger

17 december 2026 · [H1](foundation.md) · [25B](moving-memory.md)

## Fast regel före körning

På en enkel oriktad graf finns en bit för varje ordnat grannpar. Ett tänt par (u,v) betyder en puls från u mot v. Efter samtidig ankomst betecknar n(v) antalet ankomster. För varje granne u till v bildas två uppgifter.

1. Antalet enkla fyrkanter genom kanten vu. Räkna varje slinga en gång från v via u. Även fyrkanter med diagonaler räknas.
2. En flagga som är ett om n(u) är positivt och ingen nod på exakt grafavstånd två från v har positivt n. Annars noll.

Gruppera vid v grannarna som har samma båda uppgifter. Byt plats på de två inkommande bitarna i varje grupp med precis två grannar. Övriga behåller sin plats. En bit som hamnar vid granne w går nu från v till w. Ingen numrering, ordning i grannlistan, ritning eller tidigare historik får påverka utfallet. Grafen och ett gemensamt tidssteg är givna. Beräkningen av fyrkanter och flaggor räknas som del av regeln.

## Frågor och kontroller

- Härled vad determinism, omnumreringssymmetri och lokalt bevarat pulsantal tillåter vid en symmetrisk trevägskorsning. Klassificera alla permutationer av de åtta lokala tillstånden som bevarar antalet och respekterar samtliga byten av de tre grenarna.
- Testa ett Y med 96 kanter per arm. Skicka en puls inåt från avstånd 12 och eventuellt en från en annan arm på avstånd 12 + δ för heltal δ från −6 till 6. Pröva alla sex ordnade val. Avläs vilka armar som har utgående pulser vid steg 36. Kan den ursprungligen tomma armen få en puls? Jämför med avstängda flaggor. Särskilj en förutsedd träff vid δ = 1 från övriga utfall.
- Skriv med tre samtidiga inåtpulser från olika platser på avstånd 3–10 på Y. Räkna varje oordnad trippel en gång. Kräv minst tre kanters avstånd mellan varje par vid start. Vid steg 40, 41 och 42 krävs en utgående puls bortom avstånd 24 och två kvar inom avstånd 8. Det inre tillståndet inklusive färdriktning ska ha exakt period två. Räkna separat om en av de två pulserna besöker mittnoden i någon fas.
- Vid varje godkänd skrivning tillförs i olika kopior en ensam sond inåt från avstånd 18 vid steg 40 eller 41, från vardera armen. Avläs efter 40 nya steg. Mät utgående bitar på avstånd minst 12 och dra bort en ostörd kopia. Jämför med samma sond på tomt Y. Särredovisa avvikande svar, extra signal på någon annan arm, samt avvikande svar där hela fältet på avstånd mindre än 12 är identiskt med den ostörda kopian. Redovisa också när läsningen ändrar minnet. Inga ytterändar kan nås inom provet.
- Jämför ensamma pulser på trevalenta nät med olika slingor. Använd en periodisk stege med 320 platser på vardera sidan, kubgrafen, K₃,₃ och Petersengrafen. Testa alla riktade kanter som start under 32 steg. Räkna pulsbanor som aldrig direkt går tillbaka. Ta också bort uppgiften om fyrkanter. Förväntan är att den långa stegens sidokanter blir en möjlig transportväg genom nätets struktur.
- Kör B2-exemplet från 25B på ena sidan av den stora stegen och på en ring med 320 platser. Jämför hela tillståndet vid varje steg, inklusive alla fyra läsningar och kontrollen med tomt minne, mot en separat implementation av 25B. Redovisa återgång och pulsantal för alla tillstånd på små grafer. Kontrollera omnumreringar samt omvänd ordning på grannlistor.
- Håll isär åtminstone tre saker. Riktning kan finnas i den ankommande relationen, i andra pulser eller i nätets förberedda struktur. Detta försök ändrar inga kanter och påstår inte att rummet eller dess dimension uppstår.
