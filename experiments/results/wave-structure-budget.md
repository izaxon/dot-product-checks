# Hur många vågstrukturer behövs?

Reproducerbart, avgränsat försök. Resultaten gäller en bestämd sinusbaskodning av
ögonblicksbilder från den befintliga 3D-modellen. Ingen snabbare reducerad
dubbelspaltssimulator byggs av denna kod.

## Kvalitetskrav

En budget godkänns bara om alla fem kodningsfel mot den angivna numeriska referensen är högst den valda gränsen: komplex
våg (relativ L2 utan omnormalisering), massa, täthet (relativ L1), sannolikhetsström
på gitterkanter (relativ L2) och positiv kinetisk energi (relativt fel).
Globalfasjusterat vågfel och villkorad TV redovisas också, men kan inte dölja
massförlust i godkännandekravet. Här är gränsen 1 procent.

## Minsta provade budget vid 1 procent

| Källa | Tid | Urval | Komplexa moder | Byte inkl. index | Andel av fulla amplituder |
|---|---:|---|---:|---:|---:|
| Symmetrisk dubbelspalt | 0 | Störst amplitud först | 512 | 10240 | 1.95% |
| Symmetrisk dubbelspalt | 0 | Störst sinusbasisenergi först | 512 | 10240 | 1.95% |
| Symmetrisk dubbelspalt | 24 | Störst amplitud först | 2048 | 40960 | 7.81% |
| Symmetrisk dubbelspalt | 24 | Störst sinusbasisenergi först | 3072 | 61440 | 11.72% |
| Symmetrisk dubbelspalt | 48 | Störst amplitud först | 2048 | 40960 | 7.81% |
| Symmetrisk dubbelspalt | 48 | Störst sinusbasisenergi först | 2048 | 40960 | 7.81% |
| Symmetrisk dubbelspalt | 72 | Störst amplitud först | 2048 | 40960 | 7.81% |
| Symmetrisk dubbelspalt | 72 | Störst sinusbasisenergi först | 2048 | 40960 | 7.81% |
| Flyttad och faslutad källa | 0 | Störst amplitud först | 1536 | 30720 | 5.86% |
| Flyttad och faslutad källa | 0 | Störst sinusbasisenergi först | 1536 | 30720 | 5.86% |
| Flyttad och faslutad källa | 24 | Störst amplitud först | 6144 | 122880 | 23.44% |
| Flyttad och faslutad källa | 24 | Störst sinusbasisenergi först | 6144 | 122880 | 23.44% |
| Flyttad och faslutad källa | 48 | Störst amplitud först | 4096 | 81920 | 15.62% |
| Flyttad och faslutad källa | 48 | Störst sinusbasisenergi först | 4096 | 81920 | 15.62% |
| Flyttad och faslutad källa | 72 | Störst amplitud först | 3072 | 61440 | 11.72% |
| Flyttad och faslutad källa | 72 | Störst sinusbasisenergi först | 3072 | 61440 | 11.72% |

## Ett litet mönster kan bära mycket energi

En separat fri periodisk våg har två kända moder, k=1 och k=64. Den svaga modens amplitud är 0.009. Dess sannolikhetsandel är bara 0.0081 procent, men den bär 24.91 procent av den kinetiska energin.

Två komplexa koefficienter och två UInt32-index är 40 byte, jämfört med 8192 byte för 512 komplexa sampel. Den kända fria evolutionslagen håller dessa två moder slutna; största komponentfelet mot full FFT-utveckling är 4.62e-15.

Detta använder kontinuumets dispersion E=k², inte labbets gitterdispersion. Den kända basen, ekvationen och tiden räknas som gemensam modellinformation.

En ytterligare kontroll konjugerar labbets hela våg: täthet och energi blir exakt samma, men strömmen får motsatt riktning. Strömmens relativa fel blir 200 procent.

## Kodning och rättvis lagringsredovisning

- Ortonormal tredimensionell DST-I. På den fulla kuben diagonaliserar den Hkin = 6J I − J A, J=1/h².
- Den interna hårdväggen återställs efter avkodning. Alla fel mäts därefter. Energisorteringen är därför en heuristik, ingen optimalitetssats.
- Varje sparad mod har en complex128-koefficient (16 byte) och ett UInt32-index (4 byte). Faktiska NumPy-payloadarrayer mäts.
- Fulla komplexa amplituder vid 32³ kräver 524288 byte. En gles kodning med alla moder kräver fler byte på grund av indexkostnaden.
- Mask, ekvation, storlek och basformel är gemensam metadata. Detektorhistorik, escapehistorik och norm som separat register kodas inte. Rapportens massvärden beräknas vid mätning.
- Avkodning och felmätning använder fortfarande fulla täta arbetsarrayer. Payloadbesparing är inte uppmätt processminne, GPU-minne eller prestandavinst.
- Urvalet känner varje full ögonblicksbild. Detta är en oracle-komprimering; den förutsäger inte vilka moder som behövs senare.
- Minsta provade budget är inte minsta möjliga representation. Andra baser, symmetrier, kvantisering och algoritmer kan ge andra resultat.

## Referens och kontroll

Labbreferens: n=32, dt=0.06, våglängd 12 och tiderna 0, 24, 48, 72. Två källor: symmetrisk respektive z-förskjutning 8 och faslutning 0,14.

Referensens tidssteg halveras separat. Största avvikelsen över de fem storheterna och alla provtider är 0.0332462 procent. Representationens fel mäts alltid mot sin angivna referens. Gränserna gäller kodningsfel, inte totalfel mot kontinuumfysik. Inget rumsligt konvergensbevis görs.

Energin räknas både direkt med 6J I − J A och som en summa över öppna kanter plus saknade grannar. Positivitetsgränsen 0 ≤ E ≤ 12J‖ψ‖² kontrolleras för alla kandidater. Absorberad sannolikhet behandlas inte som värme.

```sh
python experiments/wave-structure-budget.py
python tests/wave-structure-budget.py
```

Maskinläsbara fullständiga kurvor: [wave-structure-budget.json](wave-structure-budget.json).
