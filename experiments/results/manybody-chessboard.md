# Does the chessboard form save walkers?

Produced by `python experiments/manybody-chessboard.py`. Seeded; a re-run reproduces this file.

## Answer

No. For a given state and a given rule, one signed count per cell and two signed counts per cell are
the same walker algorithm: the second count stays exactly zero. The README's "roughly ten times fewer
walkers" compared rules that differ in two other ways. Measured by screen error the gap is about five:
up to two because the chessboard run starts from half of the packet's components, and the rest because
the four-plane rule breeds the degree term as walkers.

## Part 1. The double slit, one change at a time

Grid, wall, packet and absorber as in `video/double_slit`. 2 seeds per entry. The screen is the
time-integrated intensity on the two columns the chessboard uses. Screen TV is half the summed
absolute difference between the normalised screen and the same rule's many-walker limit.

| Rule | N = 3e+06 | N = 1e+07 | N = 3e+07 | N = 1e+08 |
|---|---:|---:|---:|---:|
| Chessboard: one signed count per cell: contrast | 0.495 | 0.777 | 0.861 | 0.895 |
| … screen TV | 0.1477 | 0.0573 | 0.0228 | 0.0108 |
| Two counts per cell, same initial state as the chessboard, no degree term: contrast | 0.487 | 0.778 | 0.855 | 0.894 |
| … screen TV | 0.1507 | 0.0567 | 0.0250 | 0.0114 |
| Two counts per cell, full complex packet, no degree term: contrast | 0.296 | 0.626 | 0.803 | 0.880 |
| … screen TV | 0.2082 | 0.0965 | 0.0403 | 0.0131 |
| Four-plane rule as in signed.py: full packet, degree term bred as walkers: contrast | 0.058 | 0.357 | 0.633 | 0.825 |
| … screen TV | 0.2599 | 0.1732 | 0.0901 | 0.0326 |

Walkers needed per chessboard walker for the same screen TV (log-log interpolation on the chessboard row;
a dash means outside the chessboard's measured range):

| Rule | N = 3e+06 | N = 1e+07 | N = 3e+07 | N = 1e+08 |
|---|---:|---:|---:|---:|
| Two counts per cell, same initial state as the chessboard, no degree term | – | 1.0 | 1.1 | 1.1 |
| Two counts per cell, full complex packet, no degree term | – | 1.9 | 2.0 | 1.4 |
| Four-plane rule as in signed.py: full packet, degree term bred as walkers | – | – | 5.3 | 5.1 |

Reading:

- Same state, no degree term: two counts per cell need as many walkers as the chessboard. The counts for
  the real part on black cells and the imaginary part on white cells stay at zero throughout.
- The full complex packet is two independent chessboards, each holding about half the walkers.
  The chessboard run simulates one of them, a different state with half the components.
- The remaining factor is the degree term. `signed.py` breeds `-i deg psi` as walkers, although away from
  the wall it only turns the phase of every cell at the same rate. The chessboard rule leaves that term out.
- The ratios are noisy where the contrast is close to its limit; each entry is a mean over few seeds.

## Part 2. Hard-core bosons on a 4 x 4 torus

Configurations of n particles are the cells; one nearest-neighbour hop is an edge. Colour a configuration
by the parity of the number of particles on white sites. Every hop changes that parity, so the
configuration graph is two-colourable and the chessboard rule applies unchanged. The start is one
configuration with all particles on white sites. Evolution to t = 2.0 with dt = 0.005.
Fidelity is the squared overlap with the many-walker limit of the same rule.

| Particles | Configurations | Peak walkers for fidelity 0.9 | Per configuration | Two counts bit-identical |
|---:|---:|---:|---:|---|
| 2 | 120 | 10,940 | 91 | yes |
| 3 | 560 | 57,287 | 102 | yes |
| 4 | 1,820 | 238,085 | 131 | yes |
| 5 | 4,368 | 659,656 | 151 | yes |
| 6 | 8,008 | 1,403,101 | 175 | yes |
| 7 | 11,440 | 1,979,533 | 173 | yes |
| 8 | 12,870 | 2,225,794 | 173 | yes |

Fidelity over time for 8 particles (12,870 configurations):

| Walkers at the start | Peak walkers | t = 0.5 | t = 1.0 | t = 1.5 | t = 2.0 |
|---:|---:|---:|---:|---:|---:|
| 100 | 133,692 | 0.090 | 0.023 | 0.008 | 0.004 |
| 300 | 151,993 | 0.320 | 0.102 | 0.048 | 0.028 |
| 1,000 | 208,834 | 0.651 | 0.386 | 0.248 | 0.174 |
| 3,000 | 370,554 | 0.858 | 0.706 | 0.581 | 0.483 |
| 10,000 | 910,091 | 0.954 | 0.897 | 0.840 | 0.786 |
| 30,000 | 2,664,002 | 0.984 | 0.965 | 0.944 | 0.923 |
| 100,000 | 8,848,076 | 0.995 | 0.989 | 0.983 | 0.976 |
| 300,000 | 26,557,548 | 0.998 | 0.996 | 0.994 | 0.992 |
| 1,000,000 | 88,482,725 | 1.000 | 0.999 | 0.998 | 0.998 |

Probability outside the chessboard half at the end time when a nearest-neighbour interaction V is added
(exact matrix exponential, no walkers):

| Particles | V = 0.0 | V = 0.5 | V = 1.0 | V = 2.0 |
|---:|---:|---:|---:|---:|
| 2 | 0.000 | 0.076 | 0.238 | 0.344 |
| 3 | 0.000 | 0.371 | 0.589 | 0.525 |
| 4 | 0.000 | 0.665 | 0.596 | 0.475 |
| 5 | 0.000 | 0.608 | 0.541 | 0.476 |
| 6 | 0.000 | 0.389 | 0.514 | 0.469 |
| 7 | 0.000 | 0.508 | 0.483 | 0.471 |
| 8 | 0.000 | 0.465 | 0.496 | 0.588 |

Reading:

- With the same seed the two-count run equals the chessboard run bit for bit. A walker rule that follows
  the graph already stays on the chessboard half; there is nothing left to save except empty array slots.
- In every tested size the walkers needed for fidelity 0.9 exceed the number of configurations many times
  over. Storing one number per configuration is cheaper than the walkers. This is the sign problem in small.
- An interaction between particles is diagonal, as the potential is in the 3-D lab, and moves the state
  off the chessboard half. The interacting case is the one where walker methods are needed.

## Checks

- PASS: double slit: two counts per cell on the chessboard's state never fill the other half. largest walker count on real-black or imaginary-white cells: 0
- PASS: double slit: same state and same walkers give the same screen with one or two counts per cell. 8 seeds at N = 1e+07: contrast 0.764 vs 0.769 (Welch t = -0.64), screen TV 0.0608 vs 0.0589 (t = +0.68); pass if |t| < 3
- PASS: many particles: every hop joins an even and an odd configuration. parity of the number of particles on white sites, n = 2, 3, 4, 5, 6, 7, 8
- PASS: many particles: the chessboard rule converges to exp(iAt) at first order in dt. L2 error at dt, dt/2: n=2: 0.0058, 0.0029; n=3: 0.0066, 0.0034; n=4: 0.0075, 0.0038; n=5: 0.0073, 0.0037; n=6: 0.0081, 0.0042; n=7: 0.0084, 0.0043; n=8: 0.0080, 0.0041
- PASS: many particles: two counts per configuration give the bit-identical run. same seed; the second count stays exactly zero on every configuration, so no random number is ever drawn for it
- PASS: many particles: with no interaction the exact state stays on the chessboard; with interaction it leaves. probability outside at V = 1: n=2: 0.238, n=3: 0.589, n=4: 0.596, n=5: 0.541, n=6: 0.514, n=7: 0.483, n=8: 0.496

## Scope

- One lattice, one start configuration, one end time, hopping only. No ground states, no initiator or
  importance-sampling techniques, no fermions. The walker counts are not a statement about tuned
  quantum Monte Carlo codes.
- Fidelity is measured against the same rule's deterministic limit, so it isolates walker noise from the
  time-step error, which is checked separately against the matrix exponential.
- The equivalence of one and two counts per cell is exact by construction; the experiments confirm the
  implementation, they are not needed for the argument.
