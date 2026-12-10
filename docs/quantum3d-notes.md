# The 3-D quantum lab: model and validation

This experiment extends the repository's two-dimensional double slit into a
three-dimensional cubic lattice. It evolves one wavefunction and shows its
density and the probability absorbed by a detector layer. It is a numerical
single-particle model, with dimensionless units; it is not calibrated to a
particular electron experiment.

The implementation has no third-party runtime dependencies. The pure model is
in [`quantum3d-model.js`](quantum3d-model.js), the WebGL 2 evolution is in
[`quantum3d-engine.js`](quantum3d-engine.js), and the visualization is separate
from both. The numerical tests are in
[`../tests/quantum3d-physics.mjs`](../tests/quantum3d-physics.mjs).

## The equation being evolved

For each valid voxel, the full model stores two real numbers, the real and
imaginary parts of a complex amplitude. In the absence of absorption it obeys

\[
i\frac{d\psi}{dt}=(-J A+V)\psi,\qquad J=\frac{1}{h^2}.
\]

Here `A` sums the six nearest neighbors, `h = 64 / n` is the voxel spacing,
and `V` is a real scalar potential. The physical box has side length 64 in
arbitrary length units. The conventions are \(\hbar=1\) and
\(\hbar^2/(2m)=1\).

The standard finite-difference kinetic operator is \(J(6I-A)\). Omitting
\(6JI\) changes only the common time-dependent phase of the wavefunction.
It does not change density, detector probabilities, reflection, or transmission.
For energies compared with a potential barrier, restore that constant: a free
plane wave has

\[
E_h(\mathbf k)=\frac{2}{h^2}
\left[3-\cos(k_xh)-\cos(k_yh)-\cos(k_zh)\right].
\]

This approaches \(k_x^2+k_y^2+k_z^2\) when the wavelength is long compared
with the cell spacing. The cubic grid has a different dispersion relation at
short wavelengths. A visually smooth animation does not remove that error.

Hard walls remove voxels and their incident bonds. Exterior neighbors also
do not exist. Equivalently, missing amplitudes are zero with the constant
diagonal `6J` retained before the harmless global phase is removed. This is
different from using a graph Laplacian `D - A` whose diagonal counts only the
neighbors still present at a wall.

## What the compact mode represents

The cubic grid is bipartite: a voxel is white if `x + y + z` is even and black
otherwise. Compact mode stores one signed real number \(\phi\) per voxel,
with the interpretation

\[
\psi_j=\begin{cases}\phi_j,&j\text{ white},\\
i\phi_j,&j\text{ black}.\end{cases}
\]

For \(V=0\), the evolution remains inside this invariant **real** subspace.
Its differential rule is the three-dimensional version of the original rule:
white subtracts the sum of black neighbors; black adds the sum of white
neighbors. It exactly represents these restricted initial states under the
chosen lattice Hamiltonian.

It does not encode every complex wavefunction using half the storage. The
default compact packet is a parity projection of the default complex packet,
then independently normalized. Therefore their exact pointwise initial
densities and two-dimensional detector distributions need not be identical. Nearby cell
averaging can make the smooth envelopes comparable; it is a display or
coarse-graining operation, not an identity between the original states.

The height-integrated y profile has a stronger, exact special-case identity:
on the offered even grids, a z-mirror-even initial packet and symmetric geometry
make the projection's extra density term odd under z reflection. It cancels in
the z sum, including symmetrically absorbed detector probability. Thus the
default y profiles must agree up to roundoff, even before normalization.
The new source offset and z-phase-tilt controls break this guarantee. Small
detector differences can still persist for smooth packets; the interface can
also measure the full volume's density difference on demand.

See [the representation study](representation-study.md) for a distinct, exact
mirror decoder that reconstructs the full symmetric wave from one real field,
including compatible mirror-symmetric potentials. This new CPU representation
is not the same as the browser's original pointwise compact projection. Its
strict encoder rejects asymmetric states rather than silently dropping data.

A position-dependent real potential generally creates the missing component
at each voxel. The finite-barrier preset therefore uses the full complex
model. Changing the mode or experiment starts a fresh packet; it does not
apply a physical measurement to an existing state.

## The time integrator

The six groups of disjoint bonds are `x-even`, `x-odd`, `y-even`, `y-odd`,
`z-even`, and `z-odd`. For one bond, the exact evolution over angle
\(\theta=J\Delta t\) is

\[
\begin{aligned}
\psi_a'&=\cos\theta\,\psi_a+i\sin\theta\,\psi_b,\\
\psi_b'&=\cos\theta\,\psi_b+i\sin\theta\,\psi_a.
\end{aligned}
\]

Every such rotation preserves \(|\psi_a|^2+|\psi_b|^2\). The program applies
the groups in a symmetric Strang sequence: five half steps, one full step,
then the first five in reverse order. A half local potential/absorption step
is applied before and after the bond sequence. There are eleven bond passes
and two local passes per timestep.

This replaces the original demo's sequential white/black Euler-like updates.
For the closed system the new steps are unitary in exact arithmetic and have
second-order time accuracy. Float32 GPU roundoff still accumulates, and
unitarity alone does not guarantee phase accuracy. The default timestep is
\(0.12h^2\); the pure model and engine accept a smaller `dt` for convergence
checks. The code does not renormalize every frame to hide numerical errors.

## The source, potential and detector

The source is one normalized Gaussian packet, with a plane-wave carrier along
positive `x`. Its center is at `x = 12`, and its probability widths are
approximately 3, 12 and 10 in `x`, `y` and `z`. In barrier experiments the
small initial tail at and beyond the front of the barrier is removed. Thus a
detected transmitted wave does not originate from probability initialized on
the far side.

Single and double slits are finite-height openings in a hard wall centered
at `x = 25.6`. The finite-potential preset uses a slab at the same location.
The selected barrier width is represented by occupied voxel centers and is
at least one voxel thick. Refining a hard-edged geometry can change which
voxels belong to it; this geometric error must be distinguished from the
time-integrator error.

The detector begins at `x = 51.2` and is a smoothly increasing imaginary
absorbing potential. The left, top, bottom, front and back boundaries have
separate escape absorbers. If their non-negative rates are
\(\gamma_d\) and \(\gamma_e\), a local step of duration \(\tau\) applies

\[
\psi' = e^{-iV\tau}e^{-(\gamma_d+\gamma_e)\tau}\psi.
\]

The removed cell probability is
\(\Delta p=|\psi|^2-|\psi'|^2\). It is accumulated in the detector and
escape channels in proportion to their local rates. The detector image sums
detector loss along `x` for every `(y,z)` pixel. It measures absorption by
this chosen layer, not merely the time integral of density at a plane.

All amplitudes are cell amplitudes, normalized by \(\sum_j|\psi_j|^2=1\).
Dividing by \(h^3\) gives a density per unit volume. This convention avoids
missing voxel-volume factors in the probability budget. At all times the
following should remain close to one:

\[
P_{\rm remaining}+P_{\rm detected}+P_{\rm escaped}.
\]

The probability interpretation is Born's rule. It is part of the model, not
derived from the checkerboard. A finite absorber can reflect some amplitude;
its width and strength are modeling choices. This detector is not claimed to
be a unique quantum first-arrival measurement or a calibrated real detector.

### Reading the finite-barrier experiment

A localized Gaussian packet contains a range of momenta and energies. Even
if its central energy is below the barrier, its high-energy tail can lie
above it. Therefore the displayed detected fraction is the transmitted and
subsequently absorbed probability of that whole packet, not a pure
monoenergetic tunneling coefficient. It also excludes probability that has
not arrived yet or has escaped through another boundary.

To independently check actual below-barrier tunneling, the test suite uses
a stationary wave with **fixed** energy `E = 0.4` below `V = 1.2`, through a
barrier of width 2. A tridiagonal scattering calculation with exact
semi-infinite lattice leads is compared with the analytic continuum result.
This test is separate from the animated finite pulse.

## Reproducible checks

With a recent Node.js version (tested with Node 24), run from the repository
root:

```sh
node tests/quantum3d-physics.mjs
```

No package installation is required. Add `--json` to print the numeric
results as JSON after the test log. The 12 checks passed on 9 December 2026:

| Check | Observed result |
| --- | --- |
| Initial normalization, valid support, no initial transmitted packet | Largest norm error `1.50e-14` |
| Absorbers disabled | Both rate arrays exactly zero |
| Atlas mapping, including 48, 64, 96 and 128 cells per axis | No overlapping or out-of-range voxel mappings |
| Exact isolated two-site evolution | Maximum component error `0` in the tested cases |
| Isolated scalar potential | Matches `exp(-i V t)` |
| Compact/full evolution of the same restricted state | Component difference `0` after 100 steps |
| Closed evolution with a nonuniform potential | Norm error `8.46e-14` after 200 steps |
| Analytic three-dimensional box eigenmode | Second-order time convergence, detailed below |
| Lattice spectrum versus continuum spectrum | Second-order cell-spacing convergence |
| Isolated absorber with overlapping loss channels | Exact analytic loss partition, budget `1` |
| Absorbing three-dimensional evolution | Largest budget error `1.60e-14`; losses monotone |
| Fixed-energy below-barrier transmission | Nonzero and converges to the continuum value |

The analytic sine-mode comparison uses a `7 × 7 × 7` open lattice, modes
`(1,2,1)`, and total time 1.6. It compares with the exact lattice eigenmode,
including its complex phase:

| Timestep | Wavefunction L2 error | Improvement on halving timestep |
| --- | ---: | ---: |
| 0.2 | 0.0114028461 | — |
| 0.1 | 0.0028371679 | 4.019 |
| 0.05 | 0.0007084483 | 4.005 |

The stationary tunneling reference has continuum transmission
`0.0951320857`:

| Cell spacing | Lattice transmission | Absolute error |
| --- | ---: | ---: |
| 0.25 | 0.0963434353 | 0.0012113496 |
| 0.125 | 0.0954358932 | 0.0003038075 |
| 0.0625 | 0.0952080977 | 0.0000760121 |

These are Float64 CPU/reference results. They establish the operators,
representations, integrator order and accounting; they are not Float32 GPU
error bounds, browser speed measurements, or a full resolution study of
every double-slit configuration. The [browser validation page](quantum3d-check.html)
can additionally compare the actual WebGL state with this CPU implementation.

### Actual shader execution with native OpenGL ES

The shader strings used by the app were also extracted directly from its JavaScript
files and executed in a headless OpenGL ES 3 context on 9 December 2026:

```sh
python tests/quantum3d-gles.py
```

This optional check requires Python, NumPy, Node.js, and system EGL/GLES libraries.
It uses Python ctypes, without PyOpenGL. The tested backend was **Mesa llvmpipe
(LLVM 19.1.7), OpenGL ES 3.2 Mesa 25.0.7**, a software renderer. This is actual
shader execution, not a physical GPU performance measurement.

All three evolution/reduction shaders and the volume renderer compiled. All seven
Float32 shader-versus-Float64 reference checks passed, including odd/even grids,
the compact encoding, hard walls, potential phases, absorber accounting, unused
atlas cells, source-height/phase asymmetry, and renderer calls interleaved with evolution. The largest relative
state error was about `6.82e-7`; the largest component error was about `1.93e-7`.
The largest probability-budget error in those twelve-step cases was about `9.01e-7`.

A separate actual-shader double-slit run at `48³`, `t = 40.1067` (188 steps) gave:

| Probability channel | Result |
| --- | ---: |
| Remaining in the box | 0.1395612 |
| Absorbed by detector | 0.09686168 |
| Absorbed at other edges | 0.76356598 |
| Total | 0.99998888 |

Its detector profile had a central peak and two side peaks; the side peaks were
about 0.51 times the central peak. Both the actual volume shader and detector
heatmap were rendered and visually inspected. This checks a working 3D example;
it is not a full convergence study of that detector pattern.

The available remote browser loaded the published HTML/CSS successfully but did
not expose WebGL2. Consequently the browser-specific GPU check reported
**unavailable**, not a pass. Browser integration, mobile frame rate and device
driver behavior remain distinct from the native GLES checks above.

The follow-up representation tests add 14 CPU checks for encoding, symmetry
guards, current direction and arbitrary complex-state recovery. Six streamed
density-readback checks exercise the actual JavaScript method with a minimal
readPixels stub populated from real Float32 atlases; they are not browser tests.
The [saved 32³ study](../experiments/results/quantum3d-representation.md),
[actual-shader 48³ probes](../experiments/results/quantum3d-native-probes.json)
and [viscous-shear check](../experiments/results/viscous-shear.json) document
parameters, error measures, memory accounting and their separate scopes.

## Scope

- This is a one-particle scalar model. Spin and relativistic effects are
  excluded. The massive-particle equation is not a photon propagation model.
- Adding a third coordinate does not itself establish quantum mechanics.
  The selected evolution law and probability interpretation define the model.
- A general pair of entangled particles needs a wavefunction of both
  positions, not two independent three-dimensional density clouds.
- Brightness, transparency and any local density smoothing affect the view.
  They do not alter the evolving amplitudes or the detector probability budget.
- A convincing fringe image is useful, but quantitative conclusions require
  time, cell-spacing, geometry and absorber-convergence checks for that setup.

## Background

- [Feynman Lectures III.16: The Dependence of Amplitudes on Position](https://www.feynmanlectures.caltech.edu/III_16.html):
  lattice amplitudes, the continuum Schrödinger equation, and many-particle
  configuration space.
- [Feynman Lectures III.1: Quantum Behavior](https://www.feynmanlectures.caltech.edu/III_01.html):
  classical interference and quantum detection probabilities.
- [MIT 8.05, B. Zwiebach: Wave Mechanics](https://live.ocw.mit.edu/courses/8-05-quantum-physics-ii-fall-2013/61bc31b8d8bf0680c322733910a71aa0_MIT8_05F13_Chap_01.pdf):
  complex wavefunctions, normalization, Born's rule and probability current.
