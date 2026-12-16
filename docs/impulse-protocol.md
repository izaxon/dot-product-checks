# 24B · Sitter en knuff kvar utan kantminne?

**Protokoll v1, 16 december 2026.** Beslut före mätning. Bygger på [14](inertia.md) och [24A](reduction.md). Försöket gäller kvarvarande riktad transport på dubbelringen. Det mäter ingen universell trög massa.

## Beredning

Använd 64 nya frön 240200–240263, i övrigt samma motfasstart och minnesfria regel R som i 24A. Full graf, N = 32 tvärpar, g = 12. För varje frö till t = 400, prov varje 0,5. Välj första prov när M₇ har varit minst 0,50 i minst 161 prov i följd och cirkelmomentets belopp r är minst 0,35 vid det sista provet. Behåll högst en våg per frö. Normalisera vågen till norm ett precis före knuffen. Använd aldrig senare data för urval. Rapportera också hur många starter som inte kvalificerar sig.

## Ingrepp

Samma våg ges till fyra modeller. För Dₑ sätts kantdeformationen till vågens statiska jämvikt med noll hastighet **före** knuffen. F använder fasta vikter från samma ögonblick. P spelar upp de vikter den ostörda R-vågen ger vid varje RK4-delsteg. R följer varje ändring direkt. F och P är kontroller. Endast Dₑ har fritt utvecklade kantoscillatorer.

Med a = 2π/32, C = Σ Pⱼ exp(i a j) = r exp(i φ) och Pⱼ intensiteten i ett tvärpar används fⱼ = sin(a j − φ)/(a r). Multiplicera båda noderna i paret med exp(i h fⱼ) en gång vid t = 0. Kör h = 0, ±0,01 och ±0,005. Ingen fortsatt drivning av R eller Dₑ. Följ till t = 20 med prov varje 0,25. J är summan över båda ringarnas medurs kantströmmar 2w Im(zᵢ* zⱼ). Integrera J som en del av RK4.

## Primärt test

Låt A(t) = (J₊(t) − J₋(t))/(2h) för h = 0,01. Beräkna B som medelvärdet av A från t = 8 till 10 via den integrerade strömmen. Jämför B med A(0) för samma modell. Därmed skiljer vi kvarvarande transport från ett försprång som redan byggts upp. Testet avser den del av svaret som byter tecken med knuffen.

En våg räknas som godkänd när alla dessa krav är uppfyllda.

1. A(0) > 0 och B ≥ 0,25 A(0).
2. Den integrerade skillnaden i ström från 0 till 10 är positiv.
3. I alla tre kopiorna (+, −, ostörd) är M₇ ≥ 0,50 vid varje prov till och med 10.

**Beslut för R.** Minst 16 kvalificerade frön krävs. Minst hälften av dessa ska vara godkända i R. Annars saknas stöd enligt detta kriterium, eller är testet oavgjort vid för litet urval. Gränserna är valda för försöket. De är inga fysikaliska konstanter. Ge ett 95-procentigt Wilsonintervall för andelen. Som separat test av återkoppling, jämför B i R och P med ett ensidigt exakt parat teckentest, p ≤ 0,01. Uteslut exakta likheter endast ur det testet. Redovisa också B i Dₑ och F. Skillnader i omedelbar respons kan finnas eftersom vikterna i R ändras redan vid knuffen.

## Kontroller och sekundära mått

- RK4 med 0,005 och 0,0025. Gör om även beredningen. Det finare steget är huvudkörning. Vid olika urval anges skillnaderna och båda besluten. Kräv samma huvudbeslut, samma status för minst 95 % av alla 64 frön i R (ej valt, valt men ej godkänt, godkänt) och maximal normdrift under 10⁻⁶. Detsamma gäller energidrift dividerad med max(1, |H vid start|) för R, Dₑ och F. P har pålagda vikter och inget sådant energikrav. Vid brott är huvudresultatet numeriskt oavgjort.
- Visa separat vad som händer vid halverad knuff, vid t = 20 och med eller utan kravet på fortsatt koncentration. Summera även den totala strömmen hos de ostörda kopiorna. Redovisa formöverlapp mot ostörd kopia med bästa heltalsförskjutning och centrumskillnad från cirkelmomentet. Flagga osäkra centrum om r understiger 0,20 i någon kopia under mätningen. Inga bortval ur huvudtestet efter knuffen.
- Kontrollera den omedelbara responsen för centrumhastighet mot derivatan av kantströmmen med avseende på fas. I R måste även derivatan av vikten tas med. Kontrollera mot fri numerisk utveckling där det är möjligt. Spara per frö vad som faktiskt prövades.

Även ett positivt utfall visar endast att en förberedd våg på detta nät kan behålla ett mätbart rörelsesvar under en bestämd tid. Delar av strömmen kan löpa utanför koncentrationen. Nästa fråga blir om vi kan skilja den följda kärnan från omgivande våg.
