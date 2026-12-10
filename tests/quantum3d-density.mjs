#!/usr/bin/env node
/** Headless integration checks for compareDensity and DOM identifiers.
 * Uses the actual engine method and uploaded Float32 atlases, with a minimal
 * readPixels stub. This is NOT a browser, WebGL-driver or renderer test.
 * Run: node tests/quantum3d-density.mjs
 */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { QuantumSimulation } from '../docs/quantum3d-engine.js';
import { makeInitialData, atlasOffset } from '../docs/quantum3d-model.js';

let passed = 0;
function test(name, fn) {
  const result = fn(); passed++;
  console.log(`PASS ${name}${result ? ' ' + JSON.stringify(result) : ''}`);
}
function close(a, b, tol = 2e-13) {
  assert.ok(Number.isFinite(a) && Math.abs(a - b) <= tol, `${a} != ${b} (tolerance ${tol})`);
}
function fakeContext() {
  return {
    FRAMEBUFFER: 0x8d40, PIXEL_PACK_BUFFER: 0x88eb, PACK_ALIGNMENT: 0x0d05,
    RGBA: 0x1908, FLOAT: 0x1406, reads: 0, current: null, packCleared: false,
    bindFramebuffer(target, framebuffer) { assert.equal(target, this.FRAMEBUFFER); this.current = framebuffer; },
    bindBuffer(target, value) { assert.equal(target, this.PIXEL_PACK_BUFFER); assert.equal(value, null); this.packCleared = true; },
    pixelStorei(parameter, value) { assert.equal(parameter, this.PACK_ALIGNMENT); assert.equal(value, 1); },
    readPixels(x, y, width, height, format, type, output) {
      assert.equal(format, this.RGBA); assert.equal(type, this.FLOAT);
      assert.ok(this.packCleared);
      const { data, atlasWidth, atlasHeight } = this.current;
      assert.ok(x >= 0 && y >= 0 && x + width <= atlasWidth && y + height <= atlasHeight);
      assert.equal(output.length, 4 * width * height);
      for (let row = 0; row < height; row++) {
        const start = 4 * (x + (y + row) * atlasWidth);
        output.set(data.subarray(start, start + 4 * width), 4 * width * row);
      }
      this.reads++;
    },
  };
}
function samples(initial) {
  const result = new Float64Array(initial.n ** 3);
  let total = 0, i = 0;
  for (let z = 0; z < initial.n; z++) for (let y = 0; y < initial.n; y++) for (let x = 0; x < initial.n; x++) {
    const p = atlasOffset(x, y, z, initial.n, initial.tiles);
    result[i] = initial.stateAtlas[p] ** 2 + initial.stateAtlas[p + 1] ** 2;
    total += result[i++];
  }
  return { values: result, total };
}
function simulation(gl, initial, current = 0) {
  const sim = Object.create(QuantumSimulation.prototype);
  Object.assign(sim, { gl, n: initial.n, tiles: initial.tiles, t: 12.5, _disposed: false, _current: current });
  const real = { data: initial.stateAtlas, atlasWidth: initial.width, atlasHeight: initial.height };
  const decoy = { data: new Float32Array(initial.stateAtlas.length), atlasWidth: initial.width, atlasHeight: initial.height };
  sim._stateFramebuffers = current === 0 ? [real, decoy] : [decoy, real];
  sim.readDiagnostics = () => ({ norm: samples(initial).total });
  return sim;
}
function directTV(a, b) {
  const x = samples(a), y = samples(b);
  let tv = 0;
  for (let i = 0; i < x.values.length; i++) tv += Math.abs(x.values[i] / x.total - y.values[i] / y.total) / 2;
  return tv;
}

test('tile readback agrees with direct voxel densities on square and padded atlases', () => {
  let worst = 0;
  for (const n of [7, 8, 16, 48]) {
    const gl = fakeContext();
    const a = makeInitialData({ n, mode: 'complex', wavelength: 12, sourceOffsetZ: 5, phaseTiltZ: 0.14 });
    const b = makeInitialData({ n, mode: 'compact', wavelength: 12, sourceOffsetZ: 5, phaseTiltZ: 0.14 });
    const actual = simulation(gl, a, 1).compareDensity(simulation(gl, b));
    const expected = directTV(a, b);
    worst = Math.max(worst, Math.abs(actual.densityTV - expected));
    close(actual.densityTV, expected);
    assert.equal(gl.reads, 2 * n);
    assert.equal(actual.t, 12.5);
    assert.equal(actual.remaining.length, 2);
  }
  return { maxTVError: worst };
});

test('identical atlases give zero and an asymmetric source gives a positive density difference', () => {
  const gl = fakeContext(), base = makeInitialData({ n: 16, wavelength: 12 });
  close(simulation(gl, base).compareDensity(simulation(gl, base, 1)).densityTV, 0, 0);
  const offset = makeInitialData({ n: 16, wavelength: 12, sourceOffsetZ: 8 });
  const actual = simulation(gl, base).compareDensity(simulation(gl, offset, 1));
  close(actual.densityTV, directTV(base, offset));
  assert.ok(actual.densityTV > 0.1);
  return { shiftedSourceTV: actual.densityTV };
});

test('phase-only changes need not change initial density', () => {
  const gl = fakeContext(), base = makeInitialData({ n: 48, wavelength: 12 });
  const tilted = makeInitialData({ n: 48, wavelength: 12, phaseTiltZ: 0.25 });
  const actual = simulation(gl, base).compareDensity(simulation(gl, tilted, 1));
  close(actual.densityTV, directTV(base, tilted));
  assert.ok(actual.densityTV < 1e-7); // independently rounded Float32 components
  return { initialDensityTVDespitePhaseChange: actual.densityTV };
});

test('different grids, contexts, times and disposed states are rejected before readback', () => {
  const gl = fakeContext(), a = makeInitialData({ n: 8 });
  const first = simulation(gl, a);
  assert.throws(() => first.compareDensity(simulation(gl, makeInitialData({ n: 10 }))), /same context, grid and time/);
  assert.throws(() => first.compareDensity(simulation(fakeContext(), a)), /same context, grid and time/);
  const later = simulation(gl, a); later.t += 0.01;
  assert.throws(() => first.compareDensity(later), /same context, grid and time/);
  const disposed = simulation(gl, a); disposed._disposed = true;
  assert.throws(() => first.compareDensity(disposed), /disposed/);
  assert.throws(() => first.compareDensity(null), /same context, grid and time/);
  assert.equal(gl.reads, 0);
});

test('zero surviving probability has no conditional density distribution', () => {
  const gl = fakeContext(), initial = makeInitialData({ n: 8 });
  const full = simulation(gl, initial), empty = simulation(gl, initial);
  empty.readDiagnostics = () => ({ norm: 0 });
  assert.equal(full.compareDensity(empty).densityTV, null);
  assert.equal(gl.reads, 0);
});

test('UI literal and parameter-generated DOM identifiers all exist uniquely', () => {
  const html = fs.readFileSync(new URL('../docs/quantum3d.html', import.meta.url), 'utf8');
  const js = fs.readFileSync(new URL('../docs/quantum3d.js', import.meta.url), 'utf8');
  const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map(m => m[1]);
  const unique = new Set(ids);
  assert.equal(unique.size, ids.length, 'duplicate HTML ids');
  const literalReferences = [...js.matchAll(/\$\('([^']+)'\)/g)].map(m => m[1]);
  for (const id of literalReferences) assert.ok(unique.has(id), `missing #${id}`);
  const parameterList = js.match(/const parameterKeys = \[([^\]]+)\]/)?.[1];
  assert.ok(parameterList);
  const parameters = [...parameterList.matchAll(/'([^']+)'/g)].map(m => m[1]);
  for (const key of parameters) {
    assert.ok(unique.has(key), `missing parameter #${key}`);
    assert.ok(unique.has(key + '-value'), `missing output #${key}-value`);
  }
  const probes = [...html.matchAll(/data-probe="([^"]+)"/g)].map(m => m[1]);
  assert.deepEqual(probes.sort(), ['offset', 'symmetric', 'tilt']);
  assert.match(html, /<script type="module" src="quantum3d\.js"><\/script>/);
  return { uniqueIds: unique.size, literalReferences: new Set(literalReferences).size, parameters: parameters.length };
});

console.log(`\n${passed} headless density/integration checks passed. No browser WebGL was used.`);
