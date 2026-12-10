# First bounded representation study

Generated 2026-12-10T10:00:28.745Z. Backend: v24.22.3, CPU Float64, linux/x64.

The run uses 32³ voxels, 150 steps, and the same Strang sequence for the full and packed solvers. It compares representations of the chosen lattice model, not convergence to a real electron experiment. No CPU timing comparison or GPU speedup is claimed.

## Main observations

- Two real fields are a lossless change of coordinates for arbitrary complex states. They use the same number of amplitude scalars as the full complex reference.
- One real field with mirror decoding is exact for the tested even-grid, mirror-even states and compatible symmetric geometry. It also handles a mirror-symmetric scalar potential by coupling mirror cells.
- A strict single invariant sector and mirror symmetry are different restrictions. A lossy sector projection of a generic packet is not the original state.
- Matching a normalized y profile is weaker than matching the complete two-dimensional detector, volume density, probability budget or complex state.
- The deliberately hidden-sector state is mapped to zero by sector-a projection. This is a concrete information-loss counterexample for that projection, not a universal minimality theorem.

## Final errors

State L2 is relative to the surviving reference amplitude and permits one common phase alignment. TVs condition each distribution on its own mass. Missing mass is therefore reported separately through the budget. A dash means the conditional metric is undefined or the representation was correctly rejected.

| Case | Representation | State L2 | Density TV | Full screen TV | y-profile TV | Total budget |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Mirror-even double slit | Two fields | 0.0000 | 0.0000 | 7.01e-17 | 5.64e-17 | 1.0000 |
| Mirror-even double slit | Strict mirror | 0.0000 | 0.0000 | 7.01e-17 | 5.64e-17 | 1.0000 |
| Mirror-even double slit | Lossy sector | 0.7071 | 0.3749 | 0.0003 | 2.35e-16 | 0.5000 |
| Mirror-even double slit | Forced mirror audit | 0.0000 | 0.0000 | 1.05e-16 | 1.07e-16 | 1.0000 |
| Source shifted +8 in z | Two fields | 0.0000 | 0.0000 | 1.20e-16 | 8.89e-17 | 1.0000 |
| Source shifted +8 in z | Lossy sector | 0.7071 | 0.3667 | 0.0003 | 1.04e-6 | 0.5000 |
| Source shifted +8 in z | Forced mirror audit | 0.4444 | 0.1969 | 0.0162 | 1.04e-6 | 1.0000 |
| Phase gradient +0.14 in z | Two fields | 0.0000 | 0.0000 | 5.37e-17 | 6.51e-17 | 1.0000 |
| Phase gradient +0.14 in z | Lossy sector | 0.7071 | 0.3235 | 0.0003 | 1.13e-6 | 0.5000 |
| Phase gradient +0.14 in z | Forced mirror audit | 0.9688 | 0.4174 | 0.3696 | 1.13e-6 | 1.0000 |
| Seeded asymmetric complex packet | Two fields | 0.0000 | 0.0000 | 6.52e-17 | 5.92e-17 | 1.0000 |
| Seeded asymmetric complex packet | Lossy sector | 0.7027 | 0.3048 | 0.1202 | 0.0269 | 0.5028 |
| Seeded asymmetric complex packet | Forced mirror audit | 0.9470 | 0.3120 | 0.1248 | 0.0269 | 1.0056 |
| State entirely in omitted sector b | Two fields | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 |
| State entirely in omitted sector b | Lossy sector | 1.0000 | — | — | — | 0.0000 |
| State entirely in omitted sector b | Forced mirror audit | 1.0000 | — | — | — | 0.0000 |
| Mirror-even finite scalar barrier | Two fields | 0.0000 | 0.0000 | 6.76e-17 | 4.38e-17 | 1.0000 |
| Mirror-even finite scalar barrier | Strict mirror | 0.0000 | 0.0000 | 6.76e-17 | 4.38e-17 | 1.0000 |
| z-asymmetric scalar barrier | Two fields | 0.0000 | 0.0000 | 7.10e-17 | 1.12e-16 | 1.0000 |

The forced mirror rows deliberately apply an invalid symmetry assumption when the source is asymmetric. The production encoder rejects those sources; these rows audit the resulting information loss and are not an available valid simulation mode.

## Probability present when the comparison is recorded

All rows use the same physical time. The screen TVs above are conditional on the detected mass in this table. A small detected fraction is not a completed transmission experiment, and the zero-mass projected hidden-sector state has no normalized detector distribution.

| Case | Final time | Remaining | Detected | Escaped | Interpretation |
| --- | ---: | ---: | ---: | ---: | --- |
| Mirror-even double slit | 72.0000 | 12.370% | 15.185% | 72.446% | Finite-time detector result |
| Source shifted +8 in z | 72.0000 | 11.414% | 12.004% | 76.582% | Finite-time detector result |
| Phase gradient +0.14 in z | 72.0000 | 10.378% | 14.116% | 75.507% | Finite-time detector result |
| Seeded asymmetric complex packet | 72.0000 | 3.135% | 1.639% | 95.226% | Finite-time detector result |
| State entirely in omitted sector b | 72.0000 | 2.641% | 5.607% | 91.752% | Finite-time detector result |
| Mirror-even finite scalar barrier | 72.0000 | 9.269% | 0.394% | 90.338% | Small detected mass; screen shape is conditional |
| z-asymmetric scalar barrier | 72.0000 | 9.274% | 0.529% | 90.197% | Small detected mass; screen shape is conditional |

## Capability checks

| Case | Strict sector encoding | Strict mirror encoding | Mirror evolution |
| --- | --- | --- | --- |
| Mirror-even double slit | Rejected | Accepted | Accepted |
| Source shifted +8 in z | Rejected | Rejected | Rejected |
| Phase gradient +0.14 in z | Rejected | Rejected | Rejected |
| Seeded asymmetric complex packet | Rejected | Rejected | Rejected |
| State entirely in omitted sector b | Rejected | Rejected | Rejected |
| Mirror-even finite scalar barrier | Rejected | Accepted | Accepted |
| z-asymmetric scalar barrier | Rejected | Accepted | Rejected |

The asymmetric potential is accepted as an initial mirror-even state but rejected before evolution because the Hamiltonian breaks the required reflection symmetry. Any nonzero potential is rejected by the plain sector-a evolution.

## Actual array memory

| Representation | Amplitude bytes | Detector + escape bytes | Total owned array bytes |
| --- | ---: | ---: | ---: |
| Full complex interleaved reference | 524288 | 524288 | 1048576 |
| Two real fields | 524288 | 524288 | 1048576 |
| One field (sector or mirror) | 262144 | 524288 | 786432 |

One-field amplitude storage is 50% of the complex amplitude storage. With the two full loss-history arrays retained, the total owned state-array saving is 25%. A decoded full output temporarily needs another 1048576 bytes. Shared geometry occupies 819200 bytes and is excluded from all representation totals. JavaScript object overhead and GPU textures are not included.

## Reproduce

```sh
node tests/quantum3d-representation.mjs
node experiments/quantum3d-representation.mjs --n=32 --steps=150
```

The adjacent JSON records parameters, seeds, initial and final metrics, capability rejection reasons, budgets, backend metadata and reference y profiles. No renormalization is applied to a projected or reconstructed state.

## Limits of this first study

- This is a bounded set of states and a fixed finite grid. It does not establish a universally minimal representation.
- The exact reduced mirror representation follows from an explicit symmetry; it contains the same amplitude degrees of freedom as a complex wave on half the domain.
- The seeded cases stress information loss rather than approximate a narrow-band physical beam.
- Detector percentages depend on observation time and absorbers. Normalized profile agreement can hide a wrong total probability.
- The new packed solvers run on the CPU. The existing GPU renderer/evolution still stores full textures; this study does not demonstrate a GPU memory or speed improvement.
- For performance work, compare identical physics, tolerances, backend, data layout and diagnostic work, and measure rather than infer runtime from scalar counts.

