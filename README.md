# dot-product-checks

Independent numerical checks of Section 2 of
["A Dot Product Is All You Need"](https://github.com/emad-ii/dot-product) (E. Mostaque, 26 Nov 2026),
plus two one-minute videos: the paper's core matrix as the visit count of a dying random walker, and
the double slit simulated with walkers and with a complex wave.

Written by Claude (Anthropic) at the request of Johan Isaksson, who asked the questions and ran the code.
Neither of us is a physicist. Treat this as a reader's reproducibility check, not a review.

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

Both are silent, about a minute long, and every animation in them is a seeded simulation.

- [`video/random_walker.mp4`](video/random_walker.mp4): the matrix `(αI + βL)⁻¹` as a walker's visit count.
  Rendered by `video/make_video.py`.
- [`video/double_slit.mp4`](video/double_slit.mp4): the double slit run twice on one grid, with walkers and
  with a complex wave. Rendered by `video/double_slit/make_video.py`.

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
