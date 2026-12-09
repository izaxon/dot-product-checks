#!/usr/bin/env node
/** Independent analytic and conservation checks for the 3-D lattice model.
 * Run from the repository root: node tests/quantum3d-physics.mjs
 * No npm packages are required. The browser/GPU implementation is additionally
 * checked against this CPU implementation in a real WebGL 2 context.
 */
import assert from 'node:assert/strict';
import {
  normalizeConfig, atlasLayout, atlasOffset, voxelIndex, buildGeometry,
  createInitialState, makeInitialData, rotateBond, stepReference,
} from '../docs/quantum3d-model.js';

let passed = 0;
const results = [];
function check(name, run) {
  const details = run();
  passed++;
  results.push({ name, ...(details || {}) });
  console.log(`PASS ${name}${details ? ' ' + JSON.stringify(details) : ''}`);
}
function close(actual, expected, tolerance, message = '') {
  assert.ok(Number.isFinite(actual), `${message}: non-finite value ${actual}`);
  assert.ok(Math.abs(actual - expected) <= tolerance,
    `${message}: ${actual} != ${expected} (tolerance ${tolerance})`);
}
function budget(state) {
  let norm = 0, detected = 0, escaped = 0;
  for (let i = 0; i < state.length; i += 4) {
    norm += state[i] ** 2 + state[i + 1] ** 2;
    detected += state[i + 2]; escaped += state[i + 3];
  }
  return { norm, detected, escaped, total: norm + detected + escaped };
}
function normalize(state) {
  const scale = 1 / Math.sqrt(budget(state).norm);
  for (let i = 0; i < state.length; i += 4) {
    state[i] *= scale; state[i + 1] *= scale;
  }
  return state;
}
function lattice(n, h = 1) {
  return {
    n, h, config: { n, mode: 'complex' },
    mask: new Uint8Array(n ** 3).fill(1),
    potential: new Float64Array(n ** 3),
    detectorRate: new Float64Array(n ** 3),
    edgeRate: new Float64Array(n ** 3),
  };
}
function seededState(n, mode = 'complex') {
  const state = new Float64Array(4 * n ** 3);
  let seed = 0x24b7;
  const next = () => {
    seed = (Math.imul(seed, 1664525) + 1013904223) | 0;
    return (seed >>> 0) / 4294967296 - 0.5;
  };
  for (let i = 0; i < state.length; i += 4) {
    state[i] = next(); state[i + 1] = mode === 'complex' ? next() : 0;
  }
  return normalize(state);
}
function errorL2(a, b) {
  let result = 0;
  for (let i = 0; i < a.length; i += 4)
    result += (a[i] - b[i]) ** 2 + (a[i + 1] - b[i + 1]) ** 2;
  return Math.sqrt(result);
}

check('initial packet normalization and hard-wall support', () => {
  let worst = 0;
  for (const experiment of ['free', 'single', 'double', 'tunnel']) {
    for (const mode of ['complex', 'compact']) {
      const geometry = buildGeometry({ n: 32, experiment, mode });
      const state = createInitialState(geometry.config, geometry);
      worst = Math.max(worst, Math.abs(budget(state).norm - 1));
      for (let i = 0; i < geometry.mask.length; i++) {
        assert.ok(Number.isFinite(state[4 * i]) && Number.isFinite(state[4 * i + 1]));
        if (!geometry.mask[i]) close(state[4 * i] ** 2 + state[4 * i + 1] ** 2, 0, 0);
        if (experiment !== 'free') {
          const x = i % geometry.n;
          if ((x + 0.5) * geometry.h > 25.6)
            close(state[4 * i] ** 2 + state[4 * i + 1] ** 2, 0, 0, 'no pre-existing transmitted packet');
        }
      }
      if (experiment === 'tunnel') assert.equal(geometry.config.mode, 'complex');
    }
  }
  assert.ok(worst < 2e-13);
  return { maxNormError: worst };
});

check('absorbers can be disabled completely', () => {
  const g = buildGeometry({ n: 16, experiment: 'double', absorbers: false });
  assert.ok(g.detectorRate.every(v => v === 0));
  assert.ok(g.edgeRate.every(v => v === 0));
});

check('3-D atlas maps each voxel once and preserves uploaded fields', () => {
  for (const n of [4, 7, 16, 48, 64, 96, 128]) {
    const layout = atlasLayout(n);
    const seen = new Uint8Array(layout.width * layout.height);
    let count = 0;
    for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const pixel = atlasOffset(x, y, z, n, layout.tiles) / 4;
      assert.ok(pixel >= 0 && pixel < seen.length);
      assert.equal(seen[pixel], 0);
      seen[pixel] = 1; count++;
    }
    assert.equal(count, n ** 3);
  }
  const data = makeInitialData({ n: 7, experiment: 'tunnel' });
  for (let z = 0; z < 7; z++) for (let y = 0; y < 7; y++) for (let x = 0; x < 7; x++) {
    const v = voxelIndex(x, y, z, 7), p = atlasOffset(x, y, z, 7, data.tiles);
    close(data.stateAtlas[p], data.state[4 * v], 2e-8);
    close(data.stateAtlas[p + 1], data.state[4 * v + 1], 2e-8);
    close(data.geometryAtlas[p + 1], data.geometry.potential[v], 1e-7);
  }
});

check('two-site evolution matches the analytic matrix exponential', () => {
  let worst = 0;
  for (const theta of [-2, -0.3, 0, 0.12, 0.8, 2.4]) {
    const c = Math.cos(theta), s = Math.sin(theta);
    const complex = rotateBond(1, 0, 0, 0, theta, 'complex');
    [c, 0, 0, s].forEach((value, i) => { worst = Math.max(worst, Math.abs(complex[i] - value)); });
    const compact = rotateBond(1, 0, 0, 0, theta, 'compact', true);
    [c, 0, s, 0].forEach((value, i) => close(compact[i], value, 2e-15));
    const reverse = rotateBond(1, 0, 0, 0, theta, 'compact', false);
    [c, 0, -s, 0].forEach((value, i) => close(reverse[i], value, 2e-15));
    const initial = [0.2, -0.3, 0.7, 0.4];
    const out = rotateBond(...initial, theta);
    close(out.reduce((a, v) => a + v * v, 0), initial.reduce((a, v) => a + v * v, 0), 5e-16);
  }
  assert.ok(worst < 2e-15);
  return { maxAbsoluteError: worst };
});

check('isolated scalar potential gives exp(-i V t)', () => {
  const g = lattice(4), state = new Float64Array(4 * 4 ** 3);
  const i = voxelIndex(1, 2, 1, 4), t = 1.2;
  g.mask.fill(0); g.mask[i] = 1; g.potential[i] = 0.75;
  state[4 * i] = 1;
  stepReference(state, g, 0.1, 'complex', 12);
  close(state[4 * i], Math.cos(0.75 * t), 2e-14);
  close(state[4 * i + 1], -Math.sin(0.75 * t), 2e-14);
  close(budget(state).norm, 1, 2e-14);
});

check('compact and complex dynamics agree for the identical invariant state', () => {
  const n = 7, g = lattice(n), compact = seededState(n, 'compact');
  // Remove several sites: an irregular hard wall still preserves bipartiteness.
  for (let z = 1; z < n - 1; z++) for (let y = 0; y < n; y++) {
    if (y === 2 || y === 4) continue;
    const i = voxelIndex(3, y, z, n);
    g.mask[i] = 0; compact[4 * i] = 0;
  }
  normalize(compact);
  const complex = new Float64Array(compact.length);
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = voxelIndex(x, y, z, n);
    complex[4 * i + ((x + y + z) & 1)] = compact[4 * i];
  }
  stepReference(compact, g, 0.15, 'compact', 100);
  stepReference(complex, g, 0.15, 'complex', 100);
  let worst = 0;
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = voxelIndex(x, y, z, n), parity = (x + y + z) & 1;
    worst = Math.max(worst, Math.abs(compact[4 * i] - complex[4 * i + parity]));
    close(complex[4 * i + 1 - parity], 0, 0, 'omitted component stays zero');
  }
  assert.ok(worst < 2e-13);
  close(budget(compact).norm, 1, 3e-13);
  close(budget(complex).norm, 1, 3e-13);
  return { maxComponentError: worst, normError: Math.abs(budget(complex).norm - 1) };
});

check('closed evolution preserves probability with a nonuniform potential', () => {
  const n = 8, g = lattice(n), state = seededState(n);
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++)
    g.potential[voxelIndex(x, y, z, n)] = 0.2 * x + 0.07 * y ** 2 - 0.15 * z;
  stepReference(state, g, 0.12, 'complex', 200);
  const error = Math.abs(budget(state).norm - 1);
  assert.ok(error < 2e-12);
  return { normErrorAfter200Steps: error };
});

function sineMode(n, modes = [1, 2, 1]) {
  const state = new Float64Array(4 * n ** 3);
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    state[4 * voxelIndex(x, y, z, n)] =
      Math.sin(modes[0] * Math.PI * (x + 1) / (n + 1)) *
      Math.sin(modes[1] * Math.PI * (y + 1) / (n + 1)) *
      Math.sin(modes[2] * Math.PI * (z + 1) / (n + 1));
  }
  return normalize(state);
}

check('time refinement converges to an analytic 3-D eigenmode at second order', () => {
  const n = 7, g = lattice(n), initial = sineMode(n), t = 1.6;
  const frequency = 2 * [1, 2, 1].reduce((sum, m) => sum + Math.cos(m * Math.PI / (n + 1)), 0);
  const exact = new Float64Array(initial.length);
  for (let i = 0; i < initial.length; i += 4) {
    exact[i] = initial[i] * Math.cos(frequency * t);
    exact[i + 1] = initial[i] * Math.sin(frequency * t);
  }
  const errors = [0.2, 0.1, 0.05].map(dt => {
    const state = initial.slice();
    stepReference(state, g, dt, 'complex', Math.round(t / dt));
    return errorL2(state, exact);
  });
  const ratios = [errors[0] / errors[1], errors[1] / errors[2]];
  ratios.forEach(r => assert.ok(r > 3.8 && r < 4.2, `unexpected order ratio ${r}`));
  assert.ok(errors[2] < 0.005);
  return { dt: [0.2, 0.1, 0.05], l2Errors: errors, refinementRatios: ratios };
});

check('lattice dispersion approaches the continuum with second-order spacing error', () => {
  // An independent exact spectrum: Dirichlet box of length one, modes (1,2,1).
  // The omitted constant 6J is restored only for energy comparison.
  const continuumEnergy = 6 * Math.PI ** 2;
  const errors = [7, 15, 31].map(n => {
    const h = 1 / (n + 1);
    const energy = [1, 2, 1].reduce((sum, m) => sum + 2 * (1 - Math.cos(m * Math.PI * h)) / h ** 2, 0);
    return Math.abs(energy - continuumEnergy);
  });
  const ratios = [errors[0] / errors[1], errors[1] / errors[2]];
  ratios.forEach(r => assert.ok(r > 3.9 && r < 4.01));
  return { pointCountsPerAxis: [7, 15, 31], energyErrors: errors, refinementRatios: ratios };
});

check('absorber loss is exactly partitioned into detector and escape channels', () => {
  const g = lattice(4), state = new Float64Array(4 * 4 ** 3), i = voxelIndex(2, 1, 1, 4);
  g.mask.fill(0); g.mask[i] = 1;
  g.detectorRate[i] = 0.4; g.edgeRate[i] = 0.2;
  state[4 * i] = 1;
  stepReference(state, g, 0.1, 'complex', 10);
  const b = budget(state), remaining = Math.exp(-1.2), loss = 1 - remaining;
  close(b.norm, remaining, 3e-15);
  close(b.detected, loss * 2 / 3, 3e-15);
  close(b.escaped, loss / 3, 3e-15);
  close(b.total, 1, 3e-15);
  return { ...b };
});

check('absorbing 3-D evolution keeps a complete monotone probability budget', () => {
  const n = 8, g = lattice(n), state = seededState(n);
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = voxelIndex(x, y, z, n);
    g.detectorRate[i] = x >= n - 2 ? 0.3 : 0;
    g.edgeRate[i] = x === 0 || y === 0 || z === 0 ? 0.2 : 0;
    g.potential[i] = x === 3 ? 0.8 : 0;
  }
  let previous = budget(state), maxError = 0;
  for (let block = 0; block < 20; block++) {
    stepReference(state, g, 0.12, 'complex', 10);
    const b = budget(state);
    assert.ok(b.norm <= previous.norm + 1e-13);
    assert.ok(b.detected >= previous.detected && b.escaped >= previous.escaped);
    maxError = Math.max(maxError, Math.abs(b.total - 1));
    previous = b;
  }
  assert.ok(maxError < 2e-12);
  assert.ok(previous.detected > 0 && previous.escaped > 0 && previous.norm > 0);
  return { ...previous, maxBudgetError: maxError };
});

// Stationary scattering is an independent calculation, not the time stepper.
// Solve the tridiagonal retarded Green matrix of a constant barrier coupled
// to exact semi-infinite lattice leads. T = Gamma_L Gamma_R |G_N1|^2.
function divide(ar, ai, br, bi) {
  const d = br * br + bi * bi;
  return [(ar * br + ai * bi) / d, (ai * br - ar * bi) / d];
}
function stationaryTransmission(energy, height, width, h) {
  const n = Math.round(width / h), hopping = 1 / h ** 2;
  const q = Math.acos(1 - energy / (2 * hopping));
  const leadRe = hopping * Math.cos(q), leadIm = hopping * Math.sin(q);
  let cpRe = 0, cpIm = 0, dpRe = 0, dpIm = 0;
  for (let i = 0; i < n; i++) {
    const leadCount = (i === 0 ? 1 : 0) + (i === n - 1 ? 1 : 0);
    const re = energy - 2 * hopping - height + leadCount * leadRe - hopping * cpRe;
    const im = leadCount * leadIm - hopping * cpIm;
    const rhsRe = (i === 0 ? 1 : 0) - hopping * dpRe;
    const rhsIm = -hopping * dpIm;
    [cpRe, cpIm] = divide(hopping, 0, re, im);
    [dpRe, dpIm] = divide(rhsRe, rhsIm, re, im);
  }
  return (2 * leadIm) ** 2 * (dpRe ** 2 + dpIm ** 2);
}
function continuumTransmission(energy, height, width) {
  const kappa = Math.sqrt(height - energy);
  return 1 / (1 + height ** 2 * Math.sinh(kappa * width) ** 2 / (4 * energy * (height - energy)));
}

check('a fixed energy below a finite barrier has nonzero tunneling transmission', () => {
  const energy = 0.4, height = 1.2, width = 2;
  const exact = continuumTransmission(energy, height, width);
  const spacings = [0.25, 0.125, 0.0625];
  const transmissions = spacings.map(h => stationaryTransmission(energy, height, width, h));
  spacings.forEach(h => close(stationaryTransmission(energy, 0, width, h), 1, 1e-12, 'barrier-free transmission'));
  transmissions.forEach(t => assert.ok(t > 0 && t < 1));
  const errors = transmissions.map(t => Math.abs(t - exact));
  assert.ok(errors[1] < errors[0] && errors[2] < errors[1]);
  assert.ok(errors[2] < 0.001);
  assert.ok(energy < height);
  return { energy, barrierHeight: height, width, continuumTransmission: exact, spacings, latticeTransmissions: transmissions, absoluteErrors: errors };
});

console.log(`\n${passed} physics checks passed.`);
if (process.argv.includes('--json')) console.log(JSON.stringify({ passed, results }, null, 2));
