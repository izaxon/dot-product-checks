#!/usr/bin/env node
/** Independent checks of supported representations and rejected assumptions.
 * Run: node tests/quantum3d-representation.mjs
 */
import assert from 'node:assert/strict';
import { buildGeometry, createInitialState, stepReference, voxelIndex } from '../docs/quantum3d-model.js';
import {
  encodeTwoField, encodeSector, projectSector, encodeMirrorEven, decodePacked,
  stepPacked, representationStorage, diagnosePacked, mirrorEvenError,
  bondProbabilityCurrent,
} from '../docs/quantum3d-representation.js';
import {
  compareStates, summarizeFull, distributionDifference, seededInitial,
  forcedMirrorAuditFromSector,
} from '../experiments/quantum3d-representation.mjs';

let passed = 0;
function test(name, fn) {
  const details = fn(); passed++;
  console.log(`PASS ${name}${details ? ' ' + JSON.stringify(details) : ''}`);
}
function close(actual, expected, tolerance = 1e-12) {
  assert.ok(Number.isFinite(actual), `Nonfinite value: ${actual}`);
  assert.ok(Math.abs(actual - expected) <= tolerance, `${actual} != ${expected} (tolerance ${tolerance})`);
}
function maxDifference(a, b) {
  assert.equal(a.length, b.length);
  let worst = 0;
  for (let i = 0; i < a.length; i++) worst = Math.max(worst, Math.abs(a[i] - b[i]));
  return worst;
}
function randomState(n, seed = 0x1234) {
  let s = seed >>> 0;
  const state = new Float64Array(4 * n ** 3);
  const next = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
  for (let i = 0; i < state.length; i += 4) {
    state[i] = next() - 0.5; state[i + 1] = next() - 0.5;
  }
  return normalize(state);
}
function normalize(state, mass = 1) {
  let norm = 0;
  for (let i = 0; i < state.length; i += 4) norm += state[i] ** 2 + state[i + 1] ** 2;
  const scale = Math.sqrt(mass / norm);
  for (let i = 0; i < state.length; i += 4) { state[i] *= scale; state[i + 1] *= scale; }
  return state;
}
function geometry(n, { potential = false, symmetric = false } = {}) {
  const g = {
    n, h: 1.3, config: { n, mode: 'complex' },
    mask: new Uint8Array(n ** 3).fill(1), potential: new Float64Array(n ** 3),
    detectorRate: new Float64Array(n ** 3), edgeRate: new Float64Array(n ** 3),
  };
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = voxelIndex(x, y, z, n);
    if (x === Math.floor(n / 2) && y !== 2 && y !== n - 3 && (symmetric || z < n - 1)) g.mask[i] = 0;
    if (potential) g.potential[i] = 0.12 * x - 0.08 * y + (symmetric ? 0.035 * (z - (n - 1) / 2) ** 2 : 0.07 * z);
    g.detectorRate[i] = x >= n - 2 ? 0.15 + (symmetric ? 0 : 0.005 * z) : 0;
    g.edgeRate[i] = x === 0 || y === 0 ? 0.13 : 0;
    if (z === 0 || (symmetric && z === n - 1)) g.edgeRate[i] += 0.11;
  }
  return g;
}
function clearWalls(state, g) {
  for (let i = 0; i < g.mask.length; i++) if (!g.mask[i]) { state[4 * i] = 0; state[4 * i + 1] = 0; }
  return normalize(state);
}
function evenState(n) {
  const state = randomState(n);
  for (let z = 0; z < n / 2; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = 4 * voxelIndex(x, y, z, n), r = 4 * voxelIndex(x, y, n - 1 - z, n);
    state[r] = state[i]; state[r + 1] = state[i + 1];
  }
  return normalize(state);
}

test('arbitrary complex values and loss histories round-trip exactly', () => {
  const n = 7, full = randomState(n);
  for (let i = 0; i < n ** 3; i++) {
    full[4 * i + 2] = (i % 5) * 1e-5; full[4 * i + 3] = (i % 7) * 1e-6;
  }
  const packed = encodeTwoField(full, n), decoded = decodePacked(packed);
  close(maxDifference(full, decoded), 0, 0);
  assert.notEqual(packed.a.buffer, full.buffer);
  assert.equal(packed.a.length + packed.b.length, 2 * n ** 3);
});

test('two real fields match full dynamics with asymmetric walls, V and absorbers', () => {
  const n = 7, g = geometry(n, { potential: true });
  const full = clearWalls(randomState(n), g), packed = encodeTwoField(full, n);
  stepReference(full, g, 0.09, 'complex', 60);
  stepPacked(packed, g, 0.09, 60);
  const decoded = decodePacked(packed), error = maxDifference(full, decoded);
  assert.ok(error < 3e-13);
  close(summarizeFull(decoded, n).total, 1, 3e-12);
  return { maxComponentOrLossError: error };
});

test('one invariant sector is exact when its omitted field is zero', () => {
  const n = 7, g = geometry(n), full = clearWalls(randomState(n), g);
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = 4 * voxelIndex(x, y, z, n);
    full[i + (((x + y + z) & 1) === 0 ? 1 : 0)] = 0;
  }
  normalize(full);
  const packed = encodeSector(full, n);
  stepReference(full, g, 0.11, 'complex', 45);
  stepPacked(packed, g, 0.11, 45);
  const error = maxDifference(full, decodePacked(packed));
  assert.ok(error < 3e-13);
  return { maxComponentOrLossError: error };
});

test('mirror decoding exactly handles a symmetric scalar potential and losses', () => {
  const n = 8, g = geometry(n, { potential: true, symmetric: true });
  const full = clearWalls(evenState(n), g), packed = encodeMirrorEven(full, n);
  close(maxDifference(full, decodePacked(packed)), 0, 0);
  stepReference(full, g, 0.1, 'complex', 60);
  stepPacked(packed, g, 0.1, 60);
  const decoded = decodePacked(packed), error = maxDifference(full, decoded);
  assert.ok(error < 3e-13);
  const summary = summarizeFull(decoded, n), diagnostics = diagnosePacked(packed);
  close(summary.total, 1, 3e-12);
  close(diagnostics.norm, summary.norm, 3e-13);
  close(diagnostics.detected, summary.detected, 3e-13);
  close(maxDifference(diagnostics.screen, summary.screen), 0, 2e-15);
  close(maxDifference(diagnostics.profile, summary.profile), 0, 2e-15);
  return { maxComponentOrLossError: error, totalProbability: summary.total };
});

test('source shift and phase tilt are controlled symmetry violations', () => {
  const n = 16;
  const baseline = createInitialState({ n, wavelength: 12, mode: 'complex', experiment: 'double' });
  const shifted = createInitialState({ n, wavelength: 12, mode: 'complex', experiment: 'double', sourceOffsetZ: 8 });
  const tilted = createInitialState({ n, wavelength: 12, mode: 'complex', experiment: 'double', phaseTiltZ: 0.14 });
  close(mirrorEvenError(baseline, n), 0, 2e-15);
  assert.ok(mirrorEvenError(shifted, n) > 0.1);
  assert.ok(mirrorEvenError(tilted, n) > 0.1);
  assert.throws(() => encodeMirrorEven(shifted, n), /not Rz-even/);
  assert.throws(() => encodeMirrorEven(tilted, n), /not Rz-even/);
  const densities = distributionDifference(summarizeFull(baseline, n).density, summarizeFull(tilted, n).density);
  assert.ok(densities.absoluteL1 < 3e-14, 'phase tilt alone must preserve initial density');
  assert.ok(compareStates(baseline, tilted, n).stateRelativeL2PhaseAligned > 0.1);
  return { shiftedMirrorError: mirrorEvenError(shifted, n), tiltedMirrorError: mirrorEvenError(tilted, n), initialDensityL1AfterPhaseTilt: densities.absoluteL1 };
});

test('strict mirror encoding rejects odd grids', () => {
  assert.throws(() => encodeMirrorEven(randomState(7), 7), /even n/);
});

test('incompatible geometry is rejected before any state or loss mutation', () => {
  const n = 6, initial = evenState(n);
  for (const key of ['mask', 'potential', 'detectorRate', 'edgeRate']) {
    const g = geometry(n, { symmetric: true }), packed = encodeMirrorEven(initial, n);
    const before = decodePacked(packed), i = voxelIndex(1, 2, 0, n);
    if (key === 'mask') g[key][i] = 0;
    else g[key][i] += 0.2;
    assert.throws(() => stepPacked(packed, g, 0.1, 2), /Rz-symmetric geometry/);
    close(maxDifference(before, decodePacked(packed)), 0, 0);
    close(packed.t, 0, 0);
  }
});

test('a scalar potential cannot be silently applied to the plain one-sector solver', () => {
  const n = 6, full = randomState(n), sector = projectSector(full, n);
  const g = geometry(n); g.potential.fill(0.25);
  const before = decodePacked(sector);
  assert.throws(() => stepPacked(sector, g, 0.1, 1), /V mixes a and b/);
  close(maxDifference(before, decodePacked(sector)), 0, 0);
  close(sector.t, 0, 0);
});

test('the omitted sector supplies an explicit information-loss counterexample', () => {
  const n = 8, base = createInitialState({ n, experiment: 'free', wavelength: 12 });
  const hidden = seededInitial(base, n, 0xbad5eed, true), projection = projectSector(hidden, n);
  assert.throws(() => encodeSector(hidden, n), /omitted real sector/);
  close(projection.projection.retainedNorm, 0, 0);
  close(projection.projection.discardedNorm, 1, 2e-14);
  const comparison = compareStates(hidden, decodePacked(projection), n);
  close(comparison.stateRelativeL2PhaseAligned, 1, 2e-14);
  assert.equal(comparison.density.conditionalTV, null);
  close(comparison.candidateBudget.total, 0, 0);
  close(summarizeFull(forcedMirrorAuditFromSector(projection), n).norm, 0, 0);
});

test('lossy projection never invents normalization or assigns old full losses', () => {
  const n = 8, full = randomState(n), projection = projectSector(full, n);
  const retained = summarizeFull(decodePacked(projection), n).norm;
  close(retained, projection.projection.retainedNorm, 2e-14);
  assert.ok(retained > 0.2 && retained < 0.8);
  close(projection.projection.inputNorm, 1, 2e-14);
  full[2] = 0.01;
  assert.throws(() => projectSector(full, n), /zero accumulated/);
});

test('equal densities can carry opposite probability currents', () => {
  const n = 6, forward = new Float64Array(4 * n ** 3), backward = new Float64Array(forward.length), k = 0.3;
  const scale = 1 / Math.sqrt(n ** 3);
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const p = 4 * voxelIndex(x, y, z, n);
    forward[p] = backward[p] = scale * Math.cos(k * x);
    forward[p + 1] = scale * Math.sin(k * x); backward[p + 1] = -forward[p + 1];
  }
  close(distributionDifference(summarizeFull(forward, n).density, summarizeFull(backward, n).density).absoluteL1, 0, 0);
  const i = voxelIndex(2, 2, 2, n), j = i + 1, current = 2 * Math.sin(k) / n ** 3;
  close(bondProbabilityCurrent(forward, i, j, 1), current, 2e-17);
  close(bondProbabilityCurrent(backward, i, j, 1), -current, 2e-17);
  close(bondProbabilityCurrent(encodeTwoField(forward, n), i, j, 1), current, 2e-17);
  assert.ok(compareStates(forward, backward, n).stateRelativeL2PhaseAligned > 0.1);
});

test('a y projection can hide completely different two-dimensional screens', () => {
  const n = 6, left = new Float64Array(4 * n ** 3), right = new Float64Array(left.length);
  left[4 * voxelIndex(4, 2, 1, n) + 2] = 1;
  right[4 * voxelIndex(4, 2, 4, n) + 2] = 1;
  const comparison = compareStates(left, right, n);
  close(comparison.screen.conditionalTV, 1, 0);
  close(comparison.profileY.conditionalTV, 0, 0);
  close(comparison.referenceBudget.total, 1, 0);
  close(comparison.candidateBudget.total, 1, 0);
});

test('forced mirror audit is exact only when the required source symmetry holds', () => {
  const n = 16, g = buildGeometry({ n, wavelength: 12, experiment: 'double' });
  const initial = createInitialState(g.config, g), full = initial.slice();
  const sector = projectSector(initial, n);
  stepReference(full, g, 0.12 * g.h ** 2, 'complex', 30);
  stepPacked(sector, g, 0.12 * g.h ** 2, 30);
  const exactAudit = compareStates(full, forcedMirrorAuditFromSector(sector), n);
  assert.ok(exactAudit.stateRelativeL2 < 2e-13);
  assert.ok(exactAudit.screen.absoluteL1 < 2e-13);
  const asymmetric = createInitialState({ ...g.config, sourceOffsetZ: 8 });
  const projected = projectSector(asymmetric, n);
  const wrongAudit = compareStates(asymmetric, forcedMirrorAuditFromSector(projected), n);
  assert.ok(wrongAudit.stateRelativeL2PhaseAligned > 0.1);
  assert.ok(wrongAudit.density.conditionalTV > 0.1);
  return { symmetricStateError: exactAudit.stateRelativeL2, asymmetricStateError: wrongAudit.stateRelativeL2PhaseAligned, asymmetricDensityTV: wrongAudit.density.conditionalTV };
});

test('memory reporting counts actual arrays and includes full loss histories', () => {
  const n = 8, full = evenState(n), two = encodeTwoField(full, n), mirror = encodeMirrorEven(full, n), one = projectSector(full, n);
  const count = n ** 3;
  for (const packed of [two, mirror, one]) {
    const s = representationStorage(packed);
    close(s.totalArrayBytes, packed.a.byteLength + (packed.b?.byteLength || 0) + packed.detected.byteLength + packed.escaped.byteLength, 0);
    close(s.lossBytes, 2 * 8 * count, 0);
  }
  close(representationStorage(two).totalArrayBytes, full.byteLength, 0);
  close(representationStorage(mirror).amplitudeBytes / representationStorage(two).amplitudeBytes, 0.5, 0);
  close(representationStorage(mirror).totalArrayBytes / full.byteLength, 0.75, 0);
});

console.log(`\n${passed} representation checks passed.`);
