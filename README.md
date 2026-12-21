# dot-product-checks

Independent numerical checks of Section 2 of
["A Dot Product Is All You Need"](https://github.com/emad-ii/dot-product) (E. Mostaque, 26 Nov 2026),
plus three one-minute videos: the paper's core matrix as the visit count of a dying random walker, the
double slit simulated with walkers and with a complex wave, and the same double slit with one signed
number per cell.

Written by Claude (Anthropic) at the request of Johan Isaksson, who asked the questions and ran the code.
Neither of us is a physicist. Treat this as a reader's reproducibility check, not a review.

## Try it in a browser

- [The 3D quantum lab](https://izaxon.github.io/dot-product-checks/quantum3d.html): a rotating volume,
  movable slices and an absorbing detector. Compare the compact checkerboard with a complex
  wavefunction on the same cubic grid; try one slit, two slits, free propagation or a finite potential barrier.
  The interface is in Swedish. WebGL 2 with floating-point render targets is required.
- [The chessboard double slit](https://izaxon.github.io/dot-product-checks/): the compact rule running live,
  with slits to toggle and walls to draw. Plain JavaScript, 240 × 160 cells.
- [The same on the graphics card](https://izaxon.github.io/dot-product-checks/gpu.html): WebGL 2, up to
  1920 × 1280 cells. A phone measured about 3.4 billion cell updates per second on it, against about
  130 million for the JavaScript version on the same phone.

Sources are in `docs/`.

- [How much information is enough?](https://izaxon.github.io/dot-product-checks/structure-budget.html):
  an interactive Swedish report with measured error versus stored state. Explore the 3D wave,
  its probability current and energy, and separate periodic 2D viscous-flow experiments.
  This report works without WebGL.

### The 3D model

The new lab uses a cubic lattice with six nearest neighbours. Its Hamiltonian is
`H = -J A + V`, with `J = 1/h²`; the constant `6J` energy shift is omitted.
Both models use exact two-site rotations in a symmetric splitting, so the closed updates preserve
the norm apart from floating-point roundoff. Absorbing layers separately account for detector and
other boundary losses. The screen accumulates absorption probability, not an arbitrary time integral
of intensity.

The compact model is an invariant real subspace, with the real part on white sites and the imaginary
part on black sites. Its initial packet is a projection of the complex packet, not a lossless encoding
of an arbitrary complex wavefunction. A spatially varying potential uses the full complex model.

See [the equations, limitations and validation results](docs/quantum3d-notes.md).
The dependency-free numerical checks run with:

```sh
node tests/quantum3d-physics.mjs
```

The [browser GPU check](https://izaxon.github.io/dot-product-checks/quantum3d-check.html)
compares the actual shaders against the CPU reference on small grids.

### How much state is actually needed?

The [first bounded representation study](docs/representation-study.md) now compares a full complex
wave with two packed real fields, one invariant real sector, and an exact one-field mirror-symmetry
encoding. The general two-field change of coordinates preserves all information. The mirror encoding
uses half the amplitude scalars only when its explicit symmetry checks pass; with both full detector
and escape histories retained, its owned CPU state arrays are 25% smaller. The browser's GPU textures
have not yet been repacked and no runtime improvement is claimed.

The [live symmetry probes](https://izaxon.github.io/dot-product-checks/quantum3d.html?compare&probe=symmetric)
can shift the source or tilt its phase. They compare the full detector surface, the height-integrated
curve, total detection and, on request, all 3D density cells. A matching curve can hide large differences
in the state. [Reproducible results](experiments/results/quantum3d-representation.md) include invalid
symmetry assumptions as explicitly labelled audits; the strict encoders reject those cases.

A separate [periodic viscous-shear experiment](experiments/viscous-shear.mjs) compares a known
Navier–Stokes special solution with a conservative grid calculation. It preserves mean momentum
while velocity variations decay, and distinguishes conversion of kinetic energy into heat from
the quantum model's probability absorption. It is not a general fluid solver.

```sh
node tests/quantum3d-representation.mjs
node tests/quantum3d-density.mjs
node experiments/quantum3d-representation.mjs --n=32 --steps=150
node experiments/viscous-shear.mjs
```

### Wave, flow and energy versus information budget

The [next bounded study](docs/structure-budget-study.md) measures actual sparse coefficient and
index payloads against explicit accuracy requirements. At 1% encoding error in all five wave
metrics, a common capacity of 2,048 sine modes passes the symmetric 32³ snapshots and 6,144 passes
the shifted/tilted source snapshots. This is snapshot encoding with fresh mode selection, not
a reduced double-slit time integrator. Both phase and probability-current errors are measured.

A separate dealiased 2D Navier–Stokes solver evolves reduced Fourier models independently.
An invariant shear needs one mode pair; two interacting initial pairs create further modes and
cannot remain restricted to their starting support. A tested K=7 square basis passes the 1%
velocity/energy/dissipation/heat requirements with 224 real vorticity coefficients and 1,820 bytes
including mean velocity, heat and basis metadata. Tiny high-frequency modes provide concrete
counterexamples to selecting state only by probability mass or kinetic energy.

All sizes describe encoded state, while the reference calculations still use dense arrays.
No GPU-memory, runtime or universal-minimum claim is made. Full results:
[wave](experiments/results/wave-structure-budget.md),
[flow](experiments/results/flow-structure-budget.md),
[interactive report](https://izaxon.github.io/dot-product-checks/structure-budget.html).

```sh
python tests/wave-structure-budget.py
python experiments/wave-structure-budget.py
python experiments/flow-structure-budget.py
python scripts/build-structure-report.py
```

The quantum lab embeds its CSS to avoid depending on a separate stylesheet request.
After editing `docs/quantum3d.css`, run `node scripts/inline-quantum-styles.mjs`;
`node scripts/inline-quantum-styles.mjs --check` verifies that the copies agree.

## Run it

```
pip install numpy scipy
python3 verify_dot_product.py
```

Takes about two seconds and prints 19 PASS/FAIL lines. All 19 pass against the paper at commit `71f9bdd`.
A pass means no error was found at these sizes. It is not a proof; the Lean file in the paper's repo is
the proof.

## What is checked

| Section | Check |
| --- | --- |
| 2.2 | The copy-rotation test holds for the Gaussian only (fair sign, uniform and Laplace fail). |
| 2.2 | The two-fair-signs example: rotated by 45 degrees, the first coordinate vanishes half the time. |
| 2.3 | MaxEnt at fixed `tr C` and `tr(LC)` on a random graph: a generic optimiser over all positive-definite matrices lands on `(αI + βL)⁻¹`; random feasible rivals have lower entropy; the stiffness identity holds; `β > 0` exactly when `r < tr(L)/N`. |
| 2.3 | Reflection positivity on a free lattice box, and eq. (4) as a factorisation through the plane. |
| 2.3 | Continuum limit in D = 2: the error against `(−Δ + m²)⁻¹` falls about 4× per mesh halving. |
| 2.4 | Lattice precisions `(L+m²)²`, `(L+a)(L+b)`, `L²+m²`, `L³+m²` all fail the reflected test. A sum of two free resolvents still passes. |
| 2.4 | Eq. (5), the trigonometric identity, and the eq. (6) limit for four polynomials. |
| 3.1 | The reflected matrix has rank equal to the number of plane sites. |
| extra | `(αI + βL)⁻¹` equals the expected visit count of a killed random walk, exactly and by simulation. |

Section 3 proper (Fock space, evolution, relativity, Born rule, update) is not tested.

## The random-walk observation

`αI + βL = M(I − P)`, where `M = α + β·deg` and `P` hops to each neighbour with probability `β/M` and
dies with probability `α/M`. So `C = Σₙ Pⁿ M⁻¹`: the covariance is the expected number of visits before
death. In this reading `m² = α/β` is the death rate, and the factorisation through the plane says a walker
going from one half to the other must cross it.

This is standard: Symanzik (late 1960s); Brydges, Fröhlich and Spencer, Comm. Math. Phys. 83 (1982); Dynkin,
J. Funct. Anal. 55 (1984). It is not mentioned in the paper, the Lean file or the docs at the commit above.

What the walker does not give: that the field is Gaussian, the Born rule, or real time.

## Videos

All are silent, about a minute long, and every animation in them is a seeded simulation.

- [`video/random_walker.mp4`](video/random_walker.mp4): the matrix `(αI + βL)⁻¹` as a walker's visit count.
  Rendered by `video/make_video.py`.
- [`video/double_slit.mp4`](video/double_slit.mp4): the double slit run twice on one grid, with walkers and
  with a complex wave. Rendered by `video/double_slit/make_video.py`.
- [`video/chessboard.mp4`](video/chessboard.mp4): the double slit with one signed number per cell and a
  chessboard rule, next to the complex wave. Rendered by `video/double_slit/make_chessboard_video.py`.

## Double slit: walkers vs. wave

A follow-up question: can the same walker produce interference fringes? It cannot, and the video shows
what has to change. Both halves use the same grid, wall and neighbour matrix `L`.

| | Walkers | Wave |
| --- | --- | --- |
| Rule | hop to a random open neighbour (`du/dt = −L u` in continuous time) | `dψ/dt = −i L ψ` |
| Values | probabilities, never negative | complex numbers, which can cancel |
| Method | 60,000 simulated walkers | RK4 on the whole grid, absorbing layers at the edges |
| Screen | 4,257 hits, one broad lump | 4,257 hits, fringes |

Checks behind the pictures (`video/double_slit/exact.py` for the walker ones):

- 7.16% of the simulated walkers reach the screen; the exact absorbing-chain solution gives 7.12%, and the
  hit histogram matches the exact distribution (χ²/dof = 0.81).
- With both slits open the walkers' hit distribution has the same shape as the sum of one slit at a time
  (ratio constant to within 0.3% across the screen). Probabilities only add.
- The wave's fringe spacing is 29.5 cells against 27.9 from `L·tan(asin(λ/d))`. The grid is coarse (8 cells
  per wavelength), which is the likely reason for the difference.

What is not simulated: the hits on the wave side are random draws from the simulated intensity, using the
Born rule. That rule is put in by hand. The wave is evolved as a whole; there are no individual "wave
walkers". Colour scaling, the speed-up of the walk and the turning arrow in the third scene are
presentation. This is a lattice toy model, not a model of a real electron experiment, and the two sources
differ: the walkers start in one cell, the wave starts as a broad packet.

## Walkers and anti-walkers

A second follow-up: can counting alone, with no complex numbers in the code, produce the fringes?
Code in `video/double_slit/`: `signed.py`, `three.py`, `fig_antiwalkers.py`.

![Walkers and anti-walkers on the double slit](video/double_slit/antiwalkers.png)

**One plus plane and one minus plane is not enough if the walkers hop.** Hopping never changes a
walker's sign, so no negative walkers ever appear and the pattern is the same lump. (With a different
rule the same two planes do suffice; see the chessboard version below.) Starting plus walkers in one place and
minus walkers in another gives exactly one dark line on the screen, not fringes.

**Two such pairs in a cycle of four works.** Planes A and B, each with plus and minus. Walkers do not
hop; they breed children in the next plane of the cycle `+A → −B → −A → +B → +A`, children on a
neighbouring cell get the opposite sign, and plus and minus on the same cell cancel. With real numbers
in place of counts this reproduces the complex wave (screen profile within 0.3%).

| Walkers at the start | Fringe contrast |
| --- | --- |
| 1 million | none (noise) |
| 10 million | 0.35 |
| 100 million | 0.83 |
| 10 billion | 0.91 |
| complex wave | 0.91 |

The plain walkers needed 60,000 for a clean lump. Without the cancellation step the walker count
doubles every 0.087 time units.

**Three kinds with no minus sign also works.** Three kinds of walker stand for three directions 120°
apart, `1`, `ω`, `ω²` with `ω = e^(2πi/3)`. Since `1 + ω + ω² = 0`, one walker of each kind on the same
cell cancels. Every count stays non-negative throughout. It is noisier than four planes: contrast 0.58
at 100 million walkers, 0.88 at one billion, 0.91 at ten billion.

What this is and is not:

- It is bookkeeping. Four planes are a complex number written as two signed integers (a Gaussian
  integer); three kinds are the same number in three-phase coordinates (an Eisenstein integer). Nothing
  deeper than the complex wave has been found.
- The screen pattern is still the squared net count, i.e. the Born rule put in by hand.
- The four-plane version is standard: quantum Monte Carlo methods use walkers with signs
  `{1, −1, i, −i}` and annihilation ([arXiv:2502.18929](https://arxiv.org/abs/2502.18929),
  [arXiv:1703.05558](https://arxiv.org/abs/1703.05558)). Writing a complex number as three components
  120° apart is the space vector of three-phase power engineering (Clarke, 1937–38), and the reaction
  `A + B + C → 0` is a known reaction-diffusion model.
- A short web search (six queries) found those ingredients separately but not three kinds of walker
  with three-way cancellation used to simulate the Schrödinger equation. That is not evidence that it
  is new; it is a re-encoding anyone familiar with both parts would see, and it is worse in practice
  than the four-plane version.


## The compact form: one number per cell and a chessboard

`video/double_slit/chessboard.py`. Colour the grid like a chessboard and keep one signed number per cell:

```
white -= dt * (sum of the black neighbours)
black += dt * (sum of the white neighbours)
```

As walkers: every walker breeds one child on each neighbouring cell; a child born on a white cell gets
the opposite sign of its parent, a child born on a black cell the same sign; plus and minus on the same
cell cancel.

This is `dψ/dt = i A ψ`, with `A` the grid's neighbour matrix, where the white cells carry the real part
of `ψ` and the black cells the imaginary part. Neighbours always have opposite colours, so that half of
`ψ` never needs the other half. The chessboard does the job of `i`, and the sign of the number is the
plus plane and the minus plane.

| | Fringe contrast |
| --- | --- |
| real numbers | 0.91 (complex wave: 0.91, same peak rows, profile within 1.3%) |
| 1 million walkers | 0.11 |
| 10 million | 0.77 |
| 100 million | 0.89 |
| 1 billion | 0.91 |

That is roughly ten times fewer walkers than the four-plane version for the same contrast.

Conditions and caveats:

- The grid must be two-colourable (a square grid is, a triangular one is not).
- The "number of neighbours" term of `L` is dropped. In the open grid that only removes an overall
  rotation; at the wall it gives a hard wall instead of the earlier boundary. The fringes land on the
  same rows.
- The Born rule is unchanged: the screen value is a white cell squared plus a neighbouring black cell
  squared.
- The real-on-one-colour, imaginary-on-the-other structure is established, not a new physics claim.
  A more complete literature check found an explicit formulation in
  [Pemberton-Ross, Kay and Schirmer (2010), Lemma 2](https://arxiv.org/pdf/1003.4290), and a special
  case on even cycles in [Adamczak et al. (2007), Corollary 5](https://arxiv.org/pdf/0708.2096).
  See the [representation study](docs/representation-study.md) for the exact symmetry conditions,
  earlier work and the difference between changing coordinates and discarding information.

## Research programme and review

Start with the Swedish research notes. They separate model assumptions, numerical evidence and mathematical claims.

**Back to the double slit, 21 December 2026** · [Svenskt beslut](docs/sector-result.md) · [Review draft (PDF)](docs/sector-paper.pdf) · [Proofs](docs/sector-paper.md) · [Prior work and limits](docs/sector-audit.md).
A switching network needs a common two-colouring for exact continuous signed responses to all real two-site inputs under the stated assumptions. In a separate adaptive test, one perfectly bipartite graph still loses 46.02% of its field's squared norm under the original one-real-amplitude projection. Run `python experiments/elastic/witness.py` to verify the example with Python alone.

- [Grundhypotesen och vad som skulle tala emot den](docs/foundation.md)
- [Granskning av förstudierna och försök 04–23](docs/evidence-audit.md)
- [Litteraturgenomgång med 48 arbeten](docs/related-work.md)
- [Försök 24A – härledning och protokoll före körning](docs/reduction-protocol.md)
- [Resultat 24A – vågen kan samlas utan kantminne](docs/reduction.md)
- [Resultat 24B – sitter en knuff kvar utan kantminne?](docs/impulse.md)
- [Resultat 24C – två paket i ett enda vågfält](docs/coupling.md)
- [Resultat 24D – spontana par och ömsesidig påverkan](docs/spontaneous.md)
- [Resultat 25A – hur lite information krävs för att en rörelse ska hålla sig kvar?](docs/bits.md)
- [Resultat 25B – kan rörelse bära ett läsbart minne?](docs/moving-memory.md)
- [Resultat 25C – måste en puls veta vad vänster och höger är?](docs/branches.md)
- [Resultat 25D – kan pulser ändra sitt eget rum?](docs/rewire.md)
- [Resultat 25E – kan ordning i pulserna bli ordning i rummet?](docs/order.md)
- [Resultat 25F – kan ett rum växa från fyra noder?](docs/growth.md)
- [Resultat 25G – en puls, två rum](docs/single.md)
- [Resultat 25H – kan en andra puls läsa den förstas spår?](docs/reader.md)
- [Resultat 25I – två pulser i samma växande nät](docs/twin.md)
- [Resultat 25J – kan två pulser hitta takten igen?](docs/phase.md)
- [Resultat 25K – en rytm utan gemensam klocka](docs/clock.md)
- [Resultat 25L – en länk i taget](docs/mail.md)
- [Resultat 25M – från slumpmässiga länkar till gemensam rytm](docs/self.md)
- [Resultat 25N – en bit per länk](docs/edge.md)
- [Resultat 25O – när pulser föds](docs/sprout.md)
- [Resultat 25P – från en länk till en ring](docs/loop.md)
- [Resultat 25Q – lokala ändringar vid möten](docs/gradient.md)
- [Resultat 25R – lokal ordning](docs/priority.md)
- [Resultat 25S – rörelse en bit i taget](docs/relay.md)
- [Resultat 25T – samma rytm, olika mötesplatser](docs/25t-result.md)
- [Resultat 25U – möten utan träning på par](docs/25u-result.md) · [Lägesbild mot grundhypotesen](docs/25u-status.md)
- [Slutrapport 25V–Z – energi, möten och rum](docs/25z-result.md) · [Interaktiv jämförelse](docs/energi-och-rum.html)
- [26A–G – Kan vågen själv skapa sina förutsättningar?](docs/26-result.md) · [Interaktiv jämförelse](docs/utan-motfas.html) · [Bevis](docs/26-math.md)
- [27A–P och 28A – Vågen väljer grannar](docs/27-result.md) · [Interaktiv avläsning](docs/vagen-valjer-grannar.html) · [Härledning](docs/27-math.md)

Run `node experiments/audit/check.cjs` to cross-check the cubic-moment witness, the hub counterexample, the seven-query decision bound and the linear prediction for 24A without the simulation data.

## Wave and flow experiments

Each study includes its commands and measurements. Open the interactive HTML files locally.

- **04** [Generate local interactions](docs/local.md) · [Interactive report](docs/lokala-regler.html).
  Tests geometry, memory and runtime tradeoffs and a calibrated triad rotation.
- **05** [Phase and adaptive support](docs/birth.md) · [Interactive report](docs/fas-och-flode.html).
  Checks when symmetry suppresses a signal and when a sparse approximation misses it.
  Original NumPy version in [requirements.txt](experiments/birth/requirements.txt).
- **06** [Can a flow generate the wave couplings?](docs/unified.md)
  Tests free lattice waves against 2D Euler sidebands and a passive tracer.
  Includes a phase test, a longer run and resolution controls.
- **06b** [Where the phase rule breaks down](docs/depth.md) · [Interactive report](docs/fasens-ordning.html).
- **07** [Reconstruct a geometry from triples](docs/recover.md) · [Interactive report](docs/atta-komponenter.html).
- **08** [Identify a flow law](docs/law.md) · [Interactive report](docs/flodets-lag.html).
- **09** [Recover scale weights](docs/scale.md) · [Interactive report](docs/vag-och-virvel.html).
- **10** [Three dynamics on one network](docs/network.md) · [Interactive report](docs/tre-dynamiker.html).
- **11** [Infer a surface from wave propagation](docs/inverse.md) · [Interactive report](docs/vag-till-yta.html).
- **12** [Let the wave change the network](docs/feedback.md) · [Interactive report](docs/vag-och-geometri.html).
- **13** [Can a wave form a particle-like packet?](docs/particles.md) · [Interactive report](docs/vagpaket.html).
  Equal initial intensities, paired controls, linear instability and an exploratory two-packet encounter.
  Rebuild with `python build_particles.py` and check playback with `node work/test13.cjs`.
- **14** [How much of a phase impulse persists?](docs/inertia.md) · [Interactive report](docs/troghet.html).
  Compares feedback, replayed and frozen geometry on 29 packets from 64 new starts.
  Run `python experiments/inertia/check.py` and `node experiments/inertia/check-report.cjs` to check the stored data and chart.
- **15** [Can wave packets interact through the network?](docs/interaction.md) · [Interactive report](docs/vaxelverkan.html) · [Measured profiles](docs/vaxelverkan.png).
  Two labelled fields share edge dynamics. A separate replay test isolates feedback in the original single field.
  Check the data with `python experiments/interaction/check.py` and the playback with `node experiments/interaction/check-report.cjs`.
- **16** [Can geometry carry a signal?](docs/geometry-waves.md) · [Interactive report](docs/geometrivagor.html) · [Figure](docs/geometrivagor.png).
  A geometry pulse crosses a barrier closed to the wave. Static screening and packet acceleration are separate tests.
  Run `python experiments/geometry_waves/check.py` and `node experiments/geometry_waves/check-report.cjs` to verify the results.
- **17** [Do all packets fall alike?](docs/free-fall.md) · [Interactive report](docs/fritt-fall.html) · [Orientation comparison](docs/fritt-fall.png).
  Phase patterns with identical intensity, energy and initial velocity can accelerate differently in the same field.
  Run `python experiments/free_fall/check.py` and `node experiments/free_fall/check-report.cjs` to verify the results.
- **18** [Where does the energy go?](docs/energy-center.md) · [Interactive report](docs/energicentrum.html) · [Reversal thresholds](docs/energicentrum.png).
  Two phase patterns can send the energy center in opposite directions while both intensity centers move the same way. Includes seven intact packets on a ring.
  Run `python experiments/energy_center/check.py` and `node experiments/energy_center/check-report.cjs` to verify the results.
- **19** [Uniform driving on a ring](docs/uniform-field.md) · [Interactive report](docs/likformigt-falt.html) · [Response comparison](docs/likformigt-falt.png).
  A weighted neighbor overlap gives both the current and its initial response. Tests on seven earlier and 23 new packets include a zero-current control.
  Run `python experiments/uniform_field/check.py` and `node experiments/uniform_field/check-report.cjs` to verify the results.
- **20** [Do two numbers predict transport?](docs/matched-pairs.md) · [Interactive report](docs/tva-tal.html) · [Transport comparison](docs/tva-tal.png).
  Matched packets separate at fifth order on an initially flat, responsive ring. Includes an exact series, a frozen control and two velocity reversals per self-formed packet.
  Run `python experiments/matched_pairs/check.py` and `node experiments/matched_pairs/check-report.cjs` to verify the results.
- **21** [Two numbers with memory](docs/memory.md) · [Interactive report](docs/tva-tal-med-minne.html) · [Prediction and counterexample](docs/tva-tal-med-minne.png).
  Test forecasts on 10 held-out packets and 31 new ones. Two standing waves with identical passive histories respond differently when the field is switched on.
  Run `python experiments/memory/check.py` and `node experiments/memory/check-report.cjs` to verify the results.
- **22** [How weak can a probe be?](docs/weak-probe.md) · [Interactive report](docs/svag-puls.html) · [Information and disturbance](docs/svag-puls.png).
  A current sample distinguishes two hidden deformations. Compare noise, local excitation, compensation schedules and forecasts for unseen deformation values.
  Run `python experiments/weak_probe/check.py` and `node experiments/weak_probe/check-report.cjs` to verify the results.
- **23** [Mapping hidden geometry](docs/tomography.md) · [Interactive report](docs/dold-geometri.html) · [Reconstruction errors](docs/dold-geometri.png).
  Recover 32 initial deformations from two readings per launch. An adaptive decision tree attains the seven-round worst-case limit for a restricted two-site problem.
  Run `python experiments/tomography/check.py` and `node experiments/tomography/check-report.cjs` to verify the results.
- **24A** [Localization without edge memory](docs/reduction.md) · [Interactive report](docs/utan-kantminne.html) · [Overview](docs/utan-kantminne.png).
  The instantaneous model passed in 36 of 64 starts. Compare the same seeds across four arms and two phase preparations.
  Run `python experiments/reduction/verify.py` to check the archived results and `node experiments/reduction/check-report.cjs` to test the HTML.
- **24B** [Impulse response without edge memory](docs/impulse.md) · [Interactive report](docs/knuff-utan-minne.html) · [Overview](docs/knuff-utan-minne.png).
  A paired test on 31 packets from 64 fresh starts compares instantaneous feedback, dynamic edges, frozen edges and replay.
  Run `python experiments/impulse/verify.py` for the archived measurements and `node experiments/impulse/check-report.cjs` for the HTML.
- **24C** [Two packets in a single field](docs/coupling.md) · [Interactive report](docs/tva-paket.html) · [Overview](docs/tva-paket.png).
  A phase sweep tests for a second harmonic forbidden by linear propagation with phase-independent weights.
  Run `python experiments/coupling/verify.py` and `python experiments/coupling/crosscheck.py` to verify the archived measurements and a separate NumPy calculation.
- **24D** [Spontaneous pairs and reciprocal response](docs/spontaneous.md) · [Interactive report](docs/spontana-par.html) · [Overview](docs/spontana-par.png).
  Two concentrations formed in 48 of 128 trials. In 31 pairs, perturbing either one changed transport at the other beyond the replay control.
  Run `python experiments/spontaneous/verify.py` and `node experiments/spontaneous/check-report.cjs` to check the archived responses and the HTML.
- **25A** [Minimal local information under specified constraints](docs/bits.md) · [Space-time diagram](docs/tre-pulser.svg) · [Interactive experiment](docs/tre-pulser.html).
  Three pulses can create two persistent reflectors on a blank chain. A separate four-pulse enumeration tests the role of reading and writing memory.
  Run the [reproduction steps](docs/bits.md#reproduktion) to verify the rule counts, period proofs and interactive cases.
- **25B** [Memory carried by motion](docs/moving-memory.md) · [Space-time diagram](docs/rorligt-minne.svg) · [Interactive experiment](docs/rorligt-minne.html).
  Two moving bits per site support a localized memory. A timed probe can preserve or erase it. Read the [protocol](docs/25b-protocol.md) and [reproduction steps](docs/moving-memory.md#granskning-och-reproduktion).
- **25C** [Routing without compass directions](docs/branches.md) · [Three snapshots](docs/vagval.svg) · [Interactive experiment](docs/vagval.html).
  A symmetric junction reflects isolated pulses. Other arrivals or local four-cycles can select a route. Timed signals exchange a moving memory with a query at a Y junction.
  See the [protocol](docs/25c-protocol.md) and [reproduction steps](docs/branches.md#reproduktion).
- **25D** [Pulses that change their own network](docs/rewire.md) · [Snapshot](docs/vagen-som-skrivs.png) · [Interactive experiment](docs/vagen-som-skrivs.html).
  A trailing pulse can use a path created by two earlier pulses and retain a trace after the graph returns. Three initial graph families remain separated in the scale test.
  See the [protocol](docs/25d-protocol.md) and [reproduction steps](docs/rewire.md#granskning-och-reproduktion).
- **25E** [Signal correlations and graph memory](docs/order.md) · [Snapshot](docs/natets-minne.png) · [Interactive results](docs/natets-minne.html).
  Port choices leave a small readable trace on fresh networks. The large-scale geometry test failed. A [counting argument](docs/25e-bound.md) bounds the formation of short cycles from uniform cubic graphs.
  See the [main protocol](docs/25e-protocol.md), [separate memory test](docs/25e-memory-protocol.md) and [reproduction steps](docs/order.md#reproduktion).
- **25F** [A growing network from four vertices](docs/growth.md) · [Snapshot](docs/vaxande-rum.png) · [Interactive experiment](docs/vaxande-rum.html).
  Signal locations affect which vertices split, but random locations give similar distance scaling. A local inverse recovers the seed. An exact criterion predicts which vertices never split.
  See the [protocol](docs/25f-protocol.md), [proofs](docs/25f-math.md) and [reproduction steps](docs/growth.md#reproduktion).
- **25G** [One pulse, two geometries](docs/single.md) · [Snapshot](docs/en-puls.png) · [Interactive experiment](docs/en-puls.html).
  One active direction suffices for unbounded transport. Two placements on the same six-vertex seed produce logarithmic and linear distance growth. Triangle counts distinguish the two classes after two steps.
  See the [protocol](docs/25g-protocol.md), [proofs](docs/25g-math.md) and [reproduction steps](docs/single.md#reproduktion).
- **25H** [Reading graph memory with a second pulse](docs/reader.md) · [Snapshot](docs/lasa-rummet.png) · [Interactive experiment](docs/lasa-rummet.html).
  Remembering the first turn improves local readout. A radius-three observation distinguishes the two frozen growth classes from every starting point after at least two writing steps.
  See the [protocol](docs/25h-protocol.md), [proofs](docs/25h-math.md) and [reproduction steps](docs/reader.md#reproduktion).
- **25I** [Two pulses on a growing graph](docs/twin.md) · [Snapshot](docs/tva-pulser.png) · [Interactive experiment](docs/tva-pulser.html).
  Pulses can change each other's routing while visiting disjoint regions. A mirrored pair reverses exactly at steps 2, 4, 8, 16, … . The update is injective for any number of pulses.
  See the [protocol](docs/25i-protocol.md), [proofs](docs/25i-math.md) and [reproduction steps](docs/twin.md#reproduktion).
- **25J** [Shared reversal times after perturbations](docs/phase.md) · [Snapshot](docs/rytm.png) · [Interactive experiment](docs/rytm.html).
  Two mirror-related starts recover exact doubling after unequal turns. Chain endpoints explain both exact doubling and an alternating one-step correction.
  See the [protocol](docs/25j-protocol.md), [proofs](docs/25j-math.md) and [reproduction steps](docs/phase.md#reproduktion).
- **25K** [A rhythm without global ticks](docs/clock.md) · [Interactive experiment](docs/utan-klocka.html).
  Local coordination preserves shared reversal marks in total graph growth for arbitrary initiative orders on one prism start. The pulses can accumulate very different visit counts.
  See the [protocol](docs/25k-protocol.md), [proof](docs/25k-math.md) and [reproduction steps](docs/clock.md#reproduktion).
- **25L** [One link at a time](docs/mail.md) · [Interactive experiment](docs/grannpost.html).
  Separate single-node decisions preserve paired reversal marks on the prism ring with local acknowledgements. A finite-state variant uses one payload bit per message.
  See the [protocol](docs/25l-protocol.md), [argument](docs/25l-math.md) and [reproduction steps](docs/mail.md#reproduktion).
- **25M** [From random links to shared reversal times](docs/self.md) · [Interactive experiment](docs/sjalvorganisation.html).
  Local parity produces transport loops even on the triangle-free starts. With triangle retention and independent pulse starts, 24 of 192 graphs support at least one tested pair.
  See the [protocol](docs/25m-protocol.md), [derivations](docs/25m-math.md) and [reproduction steps](docs/self.md#reproduktion).
- **25N** [One bit per edge on a growing graph](docs/edge.md) · [Interactive experiment](docs/en-bit.html).
  A local rewrite moves asymmetric branches and doubles the number of advances between encounters. Branch counts are invariant, limiting spontaneous formation.
  See the [protocol](docs/25n-protocol.md), [follow-up](docs/25n-followup.md), [proofs](docs/25n-math.md) and [reproduction steps](docs/edge.md#reproduktion).
- **25O** [Pulse formation on a bare cycle](docs/sprout.md) · [Interactive comparison](docs/pulsstart.html).
  Single-edge changes can grow a moving pair from a cycle without branches. A sufficient condition guarantees continued encounters. The cycle rank is invariant.
  See the [protocol](docs/25o-protocol.md), [follow-up](docs/25o-followup.md), [proofs](docs/25o-math.md) and [reproduction steps](docs/sprout.md#reproduktion).
- **25P** [From one lit edge to a growing cycle](docs/loop.md) · [Interactive replay](docs/sluten-vag.html).
  Local closure enables a moving pair on a newly formed cycle. One trace builds a branch-free cycle before either pulse appears.
  See the [protocol](docs/25p-protocol.md), [proofs](docs/25p-math.md) and [reproduction steps](docs/loop.md#reproduktion).
- **25Q** [Local redistribution at encounters](docs/gradient.md) · [Interactive experiment](docs/grenbyte.html).
  Mutual identification lets two independent branch exchanges reproduce a joint reversal. Single-bit paths exist but depend on event order.
  See the [protocol](docs/25q-protocol.md), [follow-up](docs/25q-followup.md), [proofs](docs/25q-math.md) and [reproduction steps](docs/gradient.md#reproduktion).
- **25R** [Local ordering of single-bit edits](docs/priority.md) · [Interactive experiment](docs/lokal-ordning.html).
  Local constraints preserve the pulse rhythm while allowing different edit orders and different microscopic outcomes.
  See the [protocol](docs/25r-protocol.md), [proof](docs/25r-math.md) and [reproduction steps](docs/priority.md#reproduktion).
- **25S** [Motion one bit at a time](docs/relay.md) · [Interactive experiment](docs/en-bit-i-taget.html).
  A temporary branch preserves direction through a symmetric intermediate shape. The single-pulse rules stall in the two-pulse test.
  See the [protocol](docs/25s-protocol.md), [proof](docs/25s-math.md) and [reproduction steps](docs/relay.md#reproduktion).
- **25T** [One local rule for motion and repeated encounters](docs/25t-result.md) · [Interactive experiment](docs/samma-rytm.html).
  Different schedules change where two pulses meet while preserving the number of bit flips between encounters on a fixed ring.
  See the [protocol](docs/25t-protocol.md), [proof](docs/25t-math.md) and [reproduction steps](docs/25t-result.md#reproduktion).
- **25U** [Interaction after learning only free motion](docs/25u-result.md) · [Interactive experiment](docs/fyra-utfall.html).
  Of 124 frozen rules, 27 admit a four-flip reversal and none guarantees it. A conservation test rules out nonconstant additive energies on three consecutive sites.
  See the [protocol](docs/25u-protocol.md), [proofs](docs/25u-math.md), [project status](docs/25u-status.md) and [reproduction steps](docs/25u-result.md#reproduktion).
- **25V–X** [Energy-conserving bit dynamics](docs/25v-result.md) · [Interactive experiment](docs/energi-och-rum.html).
  A designed one-bit rule guarantees repeated turns on rings from 13 sites. On triangle-free graphs of minimum degree three, this energy prevents a single occupied edge from spreading to a third site.
- **25Y–Z** [Wave response and limits on concentration](docs/25z-result.md) · [Proofs](docs/25z-math.md) · [Reproduction steps](docs/25z-result.md#reproduktion).
  A probe recovers adjacency on 16 irregular graphs. On 16 prepared doubled graphs an energy barrier bounds the intensity on any seven node pairs below 31% for all time.
- **26A–G** [Removing the prepared graph and phase pattern](docs/26-result.md) · [Interactive comparison](docs/utan-motfas.html) · [Bounds](docs/26-math.md).
  The previous three positive controls recur. Independent phases give transient peaks and two-way responses, with no persistent packets in these runs. Matching initial energy and field sum alone does not recover the three cases.
  See [protocols](docs/26-protocol.md), [data](experiments/unpaired/) and [reproduction steps](docs/26-result.md#reproduktion-och-felkontroller).

- **27A–P and 28A** [Energy-preserving local rewiring](docs/27-result.md) · [Single-exchange control](docs/28-result.md) · [Reproduction](docs/27-reproduce.md).
