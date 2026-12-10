#!/usr/bin/env node
/** Bounded representation study. CPU Float64 only; no speedup claims.
 * Run: node experiments/quantum3d-representation.mjs
 * Optional: --n=32 --steps=150 --out=experiments/results/quantum3d-representation
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';
import { buildGeometry, createInitialState, stepReference, voxelIndex } from '../docs/quantum3d-model.js';
import {
  encodeTwoField, encodeSector, projectSector, encodeMirrorEven, decodePacked,
  stepPacked, representationStorage, mirrorEvenError,
} from '../docs/quantum3d-representation.js';

export function summarizeFull(state, n) {
  const density = new Float64Array(n ** 3);
  const screen = new Float64Array(n * n);
  const profile = new Float64Array(n);
  let norm = 0, detected = 0, escaped = 0;
  for (let i = 0; i < density.length; i++) {
    const p = 4 * i, yz = Math.floor(i / n), y = yz % n;
    density[i] = state[p] ** 2 + state[p + 1] ** 2;
    norm += density[i]; detected += state[p + 2]; escaped += state[p + 3];
    screen[yz] += state[p + 2]; profile[y] += state[p + 2];
  }
  return { density, screen, profile, norm, detected, escaped, total: norm + detected + escaped };
}

export function distributionDifference(reference, candidate) {
  let referenceMass = 0, candidateMass = 0, absoluteL1 = 0;
  for (let i = 0; i < reference.length; i++) {
    referenceMass += reference[i]; candidateMass += candidate[i];
    absoluteL1 += Math.abs(reference[i] - candidate[i]);
  }
  let conditionalTV = null;
  if (referenceMass > 1e-14 && candidateMass > 1e-14) {
    conditionalTV = 0;
    for (let i = 0; i < reference.length; i++)
      conditionalTV += Math.abs(reference[i] / referenceMass - candidate[i] / candidateMass) / 2;
  }
  return { referenceMass, candidateMass, absoluteL1, conditionalTV };
}

/** Complex state error includes missing mass. One common phase may be aligned. */
export function compareStates(reference, candidate, n) {
  const ref = summarizeFull(reference, n), got = summarizeFull(candidate, n);
  let raw = 0, innerRe = 0, innerIm = 0;
  for (let p = 0; p < reference.length; p += 4) {
    raw += (reference[p] - candidate[p]) ** 2 + (reference[p + 1] - candidate[p + 1]) ** 2;
    innerRe += reference[p] * candidate[p] + reference[p + 1] * candidate[p + 1];
    innerIm += reference[p] * candidate[p + 1] - reference[p + 1] * candidate[p];
  }
  const innerAbs = Math.hypot(innerRe, innerIm);
  const co = innerAbs ? innerRe / innerAbs : 1, si = innerAbs ? -innerIm / innerAbs : 0;
  let aligned = 0;
  for (let p = 0; p < reference.length; p += 4) {
    const re = co * candidate[p] - si * candidate[p + 1];
    const im = si * candidate[p] + co * candidate[p + 1];
    aligned += (reference[p] - re) ** 2 + (reference[p + 1] - im) ** 2;
  }
  return {
    stateRelativeL2: ref.norm > 1e-14 ? Math.sqrt(raw / ref.norm) : null,
    stateRelativeL2PhaseAligned: ref.norm > 1e-14 ? Math.sqrt(aligned / ref.norm) : null,
    density: distributionDifference(ref.density, got.density),
    screen: distributionDifference(ref.screen, got.screen),
    profileY: distributionDifference(ref.profile, got.profile),
    referenceBudget: { norm: ref.norm, detected: ref.detected, escaped: ref.escaped, total: ref.total },
    candidateBudget: { norm: got.norm, detected: got.detected, escaped: got.escaped, total: got.total },
    budgetDifference: got.total - ref.total,
  };
}

/**
 * An explicitly counterfactual audit: interpret a lossy sector projection as
 * though the source were mirror-even. This is NOT a supported encoder and is
 * never passed to stepPacked as mirror-even. It quantifies a violated assumption.
 * It is only valid as an exact reconstruction if geometry and source obey Rz.
 */
export function forcedMirrorAuditFromSector(packed) {
  if (packed.kind !== 'sector-a') throw new TypeError('The audit starts from a sector-a projection.');
  const { n, a, detected, escaped } = packed;
  if (n & 1) throw new RangeError('The mirror audit needs even n.');
  const state = new Float64Array(4 * a.length);
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = voxelIndex(x, y, z, n), r = voxelIndex(x, y, n - 1 - z, n);
    const white = ((x + y + z) & 1) === 0;
    state[4 * i] = white ? a[i] : a[r];
    state[4 * i + 1] = white ? a[r] : a[i];
    state[4 * i + 2] = detected[i] + detected[r];
    state[4 * i + 3] = escaped[i] + escaped[r];
  }
  return state;
}

export function seededInitial(base, n, seed, hiddenSector = false) {
  const state = new Float64Array(base.length);
  let s = seed >>> 0, norm = 0;
  const random = () => {
    s = (Math.imul(s, 1664525) + 1013904223) >>> 0;
    return s / 4294967296 - 0.5;
  };
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = voxelIndex(x, y, z, n), p = 4 * i;
    const envelope = Math.hypot(base[p], base[p + 1]);
    if (hiddenSector) {
      const b = envelope * random();
      if (((x + y + z) & 1) === 0) state[p + 1] = b;
      else state[p] = -b;
    } else {
      state[p] = envelope * random(); state[p + 1] = envelope * random();
    }
    norm += state[p] ** 2 + state[p + 1] ** 2;
  }
  const scale = 1 / Math.sqrt(norm);
  for (let p = 0; p < state.length; p += 4) { state[p] *= scale; state[p + 1] *= scale; }
  return state;
}

function attempt(fn) {
  try { return { accepted: true, value: fn() }; }
  catch (error) { return { accepted: false, reason: error.message }; }
}

const CASES = [
  { id: 'symmetric_double_slit', label: 'Mirror-even double slit', config: {} },
  { id: 'source_shift_z', label: 'Source shifted +8 in z', config: { sourceOffsetZ: 8 } },
  { id: 'phase_tilt_z', label: 'Phase gradient +0.14 in z', config: { phaseTiltZ: 0.14 } },
  { id: 'seeded_asymmetric', label: 'Seeded asymmetric complex packet', config: { sourceOffsetZ: 5 }, seed: 0x5eed1234 },
  { id: 'hidden_sector_b', label: 'State entirely in omitted sector b', config: { experiment: 'free' }, seed: 0xbad5eed, hiddenSector: true },
  { id: 'symmetric_potential', label: 'Mirror-even finite scalar barrier', config: { experiment: 'tunnel', barrierWidth: 4, potentialHeight: 1.2 } },
  { id: 'asymmetric_potential', label: 'z-asymmetric scalar barrier', config: { experiment: 'tunnel', barrierWidth: 4, potentialHeight: 1.2 }, asymmetricPotential: true },
];

function caseGeometry(item, n) {
  const geometry = buildGeometry({ n, mode: 'complex', experiment: 'double', wavelength: 12, ...item.config });
  if (item.asymmetricPotential) {
    for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++)
      geometry.potential[voxelIndex(x, y, z, n)] *= 1 + 0.6 * ((z + 0.5) * geometry.h - 32) / 32;
  }
  return geometry;
}

export function runStudy({ n = 32, steps = 150 } = {}) {
  if (n & 1 || n < 8 || n > 64) throw new RangeError('Study n must be even, between 8 and 64.');
  if (!Number.isInteger(steps) || steps < 1) throw new RangeError('steps must be positive.');
  const outcomes = [];
  for (const item of CASES) {
    const geometry = caseGeometry(item, n), dt = 0.12 * geometry.h ** 2;
    let initial = createInitialState(geometry.config, geometry);
    if (item.seed !== undefined) initial = seededInitial(initial, n, item.seed, item.hiddenSector);
    const reference = initial.slice();
    const two = encodeTwoField(initial, n);
    const strictSector = attempt(() => encodeSector(initial, n));
    const strictMirror = attempt(() => encodeMirrorEven(initial, n));
    const projection = projectSector(initial, n);
    const initialComparisons = {
      twoField: compareStates(initial, decodePacked(two), n),
      sectorProjection: compareStates(initial, decodePacked(projection), n),
      forcedMirrorAudit: compareStates(initial, forcedMirrorAuditFromSector(projection), n),
    };
    stepReference(reference, geometry, dt, 'complex', steps);
    stepPacked(two, geometry, dt, steps);
    const sectorEvolution = attempt(() => stepPacked(projection, geometry, dt, steps));
    const mirrorEvolution = strictMirror.accepted
      ? attempt(() => stepPacked(strictMirror.value, geometry, dt, steps)) : strictMirror;
    const final = { twoField: compareStates(reference, decodePacked(two), n) };
    if (sectorEvolution.accepted) {
      final.sectorProjection = compareStates(reference, decodePacked(projection), n);
      final.forcedMirrorAudit = compareStates(reference, forcedMirrorAuditFromSector(projection), n);
    }
    if (mirrorEvolution.accepted) final.mirrorEven = compareStates(reference, decodePacked(strictMirror.value), n);
    const refSummary = summarizeFull(reference, n);
    const outcome = {
      id: item.id, label: item.label, config: geometry.config, seed: item.seed ?? null,
      customPotential: item.asymmetricPotential ? 'V(x,z)=slab(x)*[1+0.6*(z-32)/32]' : null,
      steps, dt, finalTime: steps * dt,
      initialMirrorError: mirrorEvenError(initial, n),
      capability: {
        strictSector: strictSector.accepted ? { accepted: true } : strictSector,
        strictMirrorEncoding: strictMirror.accepted ? { accepted: true } : strictMirror,
        sectorEvolution: sectorEvolution.accepted ? { accepted: true } : sectorEvolution,
        mirrorEvolution: mirrorEvolution.accepted ? { accepted: true } : mirrorEvolution,
      },
      projection: projection.projection,
      storage: { twoField: representationStorage(two), sectorProjection: representationStorage(projection),
        mirrorEven: strictMirror.accepted ? representationStorage(strictMirror.value) : null,
        referenceStateBytes: reference.byteLength,
        decodedScratchBytes: reference.byteLength,
        commonGeometryBytes: ['mask', 'potential', 'detectorRate', 'edgeRate'].reduce((sum, key) => sum + geometry[key].byteLength, 0),
      },
      initial: initialComparisons, final,
      referenceFinal: { norm: refSummary.norm, detected: refSummary.detected, escaped: refSummary.escaped, total: refSummary.total,
        profileY: Array.from(refSummary.profile) },
    };
    outcomes.push(outcome);
    console.log(`Completed ${item.id}: detected=${refSummary.detected.toFixed(5)}, two-field L2=${final.twoField.stateRelativeL2?.toExponential(3)}, mirror=${mirrorEvolution.accepted ? 'accepted' : 'rejected'}`);
  }
  return {
    study: 'Controlled representation study, first bounded run',
    generatedAt: new Date().toISOString(),
    backend: { implementation: 'Node.js CPU reference and packed real-coordinate solver', precision: 'Float64',
      nodeVersion: process.version, platform: process.platform, architecture: process.arch,
      cpuModel: os.cpus()[0]?.model ?? 'unknown', timingCompared: false, gpuSpeedupClaimed: false },
    parameters: { n, steps, dtRule: '0.12*(64/n)^2', waveLength: 12, solver: 'same symmetric 11-bond Strang sequence',
      source: 'normalized finite Gaussian; seeds recorded for stress cases',
      potentialCaseNote: 'localized pulse contains an energy spread; this is a representation comparison, not a pure monoenergetic tunneling coefficient' },
    metricDefinitions: {
      stateRelativeL2: '||candidate-reference||2 / ||reference||2 on surviving complex amplitudes',
      stateRelativeL2PhaseAligned: 'same after optimizing one global phase; missing probability is not renormalized',
      conditionalTV: '0.5*sum|reference/referenceMass-candidate/candidateMass|, only when both masses exceed 1e-14',
      absoluteL1: 'sum|reference-candidate| without normalization',
      null: 'conditional metric undefined because a mass is zero; it is not zero error',
      forcedMirrorAudit: 'counterfactual decode of a lossy sector-a run; not an accepted mirror-even representation when source symmetry is broken',
      memory: 'actual owned Float64 typed arrays; amplitudes and loss counters separated; common geometry, JS overhead and temporary decoded output excluded from representation totals but reported where applicable' },
    cases: outcomes,
  };
}

const fmt = value => value === null || value === undefined ? '—' : Math.abs(value) < 1e-4 && value !== 0 ? value.toExponential(2) : value.toFixed(4);
export function renderReport(result) {
  const lines = [
    '# First bounded representation study', '',
    `Generated ${result.generatedAt}. Backend: ${result.backend.nodeVersion}, CPU Float64, ${result.backend.platform}/${result.backend.architecture}.`, '',
    `The run uses ${result.parameters.n}³ voxels, ${result.parameters.steps} steps, and the same Strang sequence for the full and packed solvers. It compares representations of the chosen lattice model, not convergence to a real electron experiment. No CPU timing comparison or GPU speedup is claimed.`, '',
    '## Main observations', '',
    '- Two real fields are a lossless change of coordinates for arbitrary complex states. They use the same number of amplitude scalars as the full complex reference.',
    '- One real field with mirror decoding is exact for the tested even-grid, mirror-even states and compatible symmetric geometry. It also handles a mirror-symmetric scalar potential by coupling mirror cells.',
    '- A strict single invariant sector and mirror symmetry are different restrictions. A lossy sector projection of a generic packet is not the original state.',
    '- Matching a normalized y profile is weaker than matching the complete two-dimensional detector, volume density, probability budget or complex state.',
    '- The deliberately hidden-sector state is mapped to zero by sector-a projection. This is a concrete information-loss counterexample for that projection, not a universal minimality theorem.', '',
    '## Final errors', '',
    'State L2 is relative to the surviving reference amplitude and permits one common phase alignment. TVs condition each distribution on its own mass. Missing mass is therefore reported separately through the budget. A dash means the conditional metric is undefined or the representation was correctly rejected.', '',
    '| Case | Representation | State L2 | Density TV | Full screen TV | y-profile TV | Total budget |',
    '| --- | --- | ---: | ---: | ---: | ---: | ---: |',
  ];
  for (const item of result.cases) {
    for (const [key, name] of [['twoField', 'Two fields'], ['mirrorEven', 'Strict mirror'], ['sectorProjection', 'Lossy sector'], ['forcedMirrorAudit', 'Forced mirror audit']]) {
      const m = item.final[key];
      if (!m) continue;
      lines.push(`| ${item.label} | ${name} | ${fmt(m.stateRelativeL2PhaseAligned)} | ${fmt(m.density.conditionalTV)} | ${fmt(m.screen.conditionalTV)} | ${fmt(m.profileY.conditionalTV)} | ${fmt(m.candidateBudget.total)} |`);
    }
  }
  lines.push('', 'The forced mirror rows deliberately apply an invalid symmetry assumption when the source is asymmetric. The production encoder rejects those sources; these rows audit the resulting information loss and are not an available valid simulation mode.', '',
    '## Probability present when the comparison is recorded', '',
    'All rows use the same physical time. The screen TVs above are conditional on the detected mass in this table. A small detected fraction is not a completed transmission experiment, and the zero-mass projected hidden-sector state has no normalized detector distribution.', '',
    '| Case | Final time | Remaining | Detected | Escaped | Interpretation |',
    '| --- | ---: | ---: | ---: | ---: | --- |');
  for (const item of result.cases) {
    const b = item.referenceFinal;
    lines.push(`| ${item.label} | ${fmt(item.finalTime)} | ${(100 * b.norm).toFixed(3)}% | ${(100 * b.detected).toFixed(3)}% | ${(100 * b.escaped).toFixed(3)}% | ${b.detected < 0.01 ? 'Small detected mass; screen shape is conditional' : 'Finite-time detector result'} |`);
  }
  lines.push('',
    '## Capability checks', '', '| Case | Strict sector encoding | Strict mirror encoding | Mirror evolution |', '| --- | --- | --- | --- |');
  for (const item of result.cases) lines.push(`| ${item.label} | ${item.capability.strictSector.accepted ? 'Accepted' : 'Rejected'} | ${item.capability.strictMirrorEncoding.accepted ? 'Accepted' : 'Rejected'} | ${item.capability.mirrorEvolution.accepted ? 'Accepted' : 'Rejected'} |`);
  const storage = result.cases[0].storage;
  lines.push('', 'The asymmetric potential is accepted as an initial mirror-even state but rejected before evolution because the Hamiltonian breaks the required reflection symmetry. Any nonzero potential is rejected by the plain sector-a evolution.', '',
    '## Actual array memory', '',
    '| Representation | Amplitude bytes | Detector + escape bytes | Total owned array bytes |',
    '| --- | ---: | ---: | ---: |',
    `| Full complex interleaved reference | ${storage.twoField.complexAmplitudeBytes} | ${storage.twoField.lossBytes} | ${storage.referenceStateBytes} |`,
    `| Two real fields | ${storage.twoField.amplitudeBytes} | ${storage.twoField.lossBytes} | ${storage.twoField.totalArrayBytes} |`,
    `| One field (sector or mirror) | ${storage.sectorProjection.amplitudeBytes} | ${storage.sectorProjection.lossBytes} | ${storage.sectorProjection.totalArrayBytes} |`, '',
    `One-field amplitude storage is 50% of the complex amplitude storage. With the two full loss-history arrays retained, the total owned state-array saving is 25%. A decoded full output temporarily needs another ${storage.decodedScratchBytes} bytes. Shared geometry occupies ${storage.commonGeometryBytes} bytes and is excluded from all representation totals. JavaScript object overhead and GPU textures are not included.`, '',
    '## Reproduce', '', '```sh', 'node tests/quantum3d-representation.mjs',
    `node experiments/quantum3d-representation.mjs --n=${result.parameters.n} --steps=${result.parameters.steps}`, '```', '',
    'The adjacent JSON records parameters, seeds, initial and final metrics, capability rejection reasons, budgets, backend metadata and reference y profiles. No renormalization is applied to a projected or reconstructed state.', '',
    '## Limits of this first study', '',
    '- This is a bounded set of states and a fixed finite grid. It does not establish a universally minimal representation.',
    '- The exact reduced mirror representation follows from an explicit symmetry; it contains the same amplitude degrees of freedom as a complex wave on half the domain.',
    '- The seeded cases stress information loss rather than approximate a narrow-band physical beam.',
    '- Detector percentages depend on observation time and absorbers. Normalized profile agreement can hide a wrong total probability.',
    '- The new packed solvers run on the CPU. The existing GPU renderer/evolution still stores full textures; this study does not demonstrate a GPU memory or speed improvement.',
    '- For performance work, compare identical physics, tolerances, backend, data layout and diagnostic work, and measure rather than infer runtime from scalar counts.', '',
  );
  return lines.join('\n');
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const options = Object.fromEntries(process.argv.slice(2).filter(s => s.startsWith('--')).map(s => {
    const at = s.indexOf('='); return [s.slice(2, at < 0 ? undefined : at), at < 0 ? true : s.slice(at + 1)];
  }));
  const result = runStudy({ n: Number(options.n || 32), steps: Number(options.steps || 150) });
  const destination = path.resolve(String(options.out || 'experiments/results/quantum3d-representation'));
  fs.mkdirSync(path.dirname(destination), { recursive: true });
  fs.writeFileSync(destination + '.json', JSON.stringify(result, null, 2) + '\n');
  fs.writeFileSync(destination + '.md', renderReport(result) + '\n');
  console.log(`Saved ${destination}.json and .md`);
}
