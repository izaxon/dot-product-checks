/**
 * Controlled real-coordinate representations of the lattice wavefunction.
 * Pure ES module: no DOM, no WebGL, no dependencies other than the model.
 *
 * Gauge: psi = D(a + i b), where D=1 on white sites and D=i on black sites.
 * Thus white: (Re psi,Im psi)=(a,b); black: (Re psi,Im psi)=(-b,a).
 * Every a/b array stores one Float64 per voxel, in x+n*(y+n*z) order.
 *
 * Kinds:
 *   two-field  : arbitrary complex psi; two real arrays, no compression claim.
 *   sector-a   : b=0; one array for the restricted invariant real sector.
 *   mirror-even: Rz psi=psi, even n; b_i=s_i a_Rz(i), s=+1 white/-1 black.
 *
 * Mirror-even has the same number of amplitude degrees of freedom as a complex
 * wave on half the domain. Its potential term couples mirror cells. This is a
 * symmetry reduction, not a local replacement for arbitrary complex states.
 *
 * Loss arrays always hold FULL physical per-voxel detected/escaped probability,
 * not sector losses or half-domain losses. Keeping these two arrays intentionally
 * makes decodePacked lossless for the reference RGBA state; their memory is
 * reported separately from amplitude storage. Geometry is not stored here.
 * No encoder, decoder or evolution step renormalizes any state.
 */
import { makeBondSequence, voxelIndex } from './quantum3d-model.js';

const DEFAULT_TOLERANCE = 1e-12;

function validateSize(n) {
  if (!Number.isInteger(n) || n < 1) throw new RangeError('n must be a positive integer.');
  return n ** 3;
}

function validateFull(state, n) {
  const count = validateSize(n);
  if (!state || state.length !== 4 * count) throw new RangeError('Full state must have 4*n^3 interleaved components.');
  for (const value of state) if (!Number.isFinite(value)) throw new TypeError('State components must be finite.');
  return count;
}

function paritySign(index, n) {
  const x = index % n;
  const y = Math.floor(index / n) % n;
  const z = Math.floor(index / (n * n));
  return ((x + y + z) & 1) === 0 ? 1 : -1;
}

export function mirrorZIndex(index, n) {
  const layer = Math.floor(index / (n * n));
  return index + (n - 1 - 2 * layer) * n * n;
}

function newPacked(kind, n, twoFields) {
  const count = validateSize(n);
  return { kind, n, a: new Float64Array(count), b: twoFields ? new Float64Array(count) : null,
    detected: new Float64Array(count), escaped: new Float64Array(count), t: 0 };
}

function copyLosses(state, packed) {
  for (let i = 0; i < packed.a.length; i++) {
    packed.detected[i] = state[4 * i + 2];
    packed.escaped[i] = state[4 * i + 3];
  }
}

function validatePacked(packed) {
  const count = validateSize(packed?.n);
  if (!['two-field', 'sector-a', 'mirror-even'].includes(packed.kind)) throw new TypeError('Unknown packed representation.');
  for (const name of ['a', 'detected', 'escaped']) {
    if (!(packed[name] instanceof Float64Array) || packed[name].length !== count) throw new RangeError(`${name} must be a Float64Array with n^3 values.`);
  }
  if (packed.kind === 'two-field') {
    if (!(packed.b instanceof Float64Array) || packed.b.length !== count) throw new RangeError('two-field requires a Float64Array b with n^3 values.');
  } else if (packed.b !== null) throw new TypeError('A one-field representation must have b=null.');
  if (packed.kind === 'mirror-even' && (packed.n & 1)) throw new RangeError('mirror-even requires even n, so reflection exchanges checkerboard colours.');
  return count;
}

function toleranceValue(tolerance) {
  if (!Number.isFinite(tolerance) || tolerance < 0) throw new RangeError('tolerance must be finite and nonnegative.');
  return tolerance;
}

/** Lossless coordinate change for arbitrary full complex RGBA states. */
export function encodeTwoField(state, n) {
  const count = validateFull(state, n);
  const packed = newPacked('two-field', n, true);
  for (let i = 0; i < count; i++) {
    const white = paritySign(i, n) === 1;
    packed.a[i] = state[4 * i + (white ? 0 : 1)];
    packed.b[i] = white ? state[4 * i + 1] : -state[4 * i];
  }
  copyLosses(state, packed);
  return packed;
}

/** Strict one-sector encoding: reject a nonzero omitted b component. */
export function encodeSector(state, n, { tolerance = DEFAULT_TOLERANCE } = {}) {
  const count = validateFull(state, n);
  toleranceValue(tolerance);
  let total = 0, discarded = 0;
  for (let i = 0; i < count; i++) {
    const re = state[4 * i], im = state[4 * i + 1];
    total += re * re + im * im;
    const omitted = paritySign(i, n) === 1 ? im : re;
    discarded += omitted * omitted;
  }
  if (Math.sqrt(discarded) > tolerance * Math.max(Math.sqrt(total), Number.MIN_VALUE)) {
    throw new RangeError('sector-a cannot encode this state: the omitted real sector is nonzero. Use two-field or an explicit projection.');
  }
  const packed = newPacked('sector-a', n, false);
  for (let i = 0; i < count; i++) packed.a[i] = state[4 * i + (paritySign(i, n) === 1 ? 0 : 1)];
  copyLosses(state, packed);
  return packed;
}

/**
 * Explicit lossy projection of an INITIAL complex state onto sector-a.
 * The retained amplitude is not normalized. Already accumulated losses cannot
 * be retrospectively assigned to a sector, so nonzero loss channels are rejected.
 */
export function projectSector(state, n) {
  const count = validateFull(state, n);
  const packed = newPacked('sector-a', n, false);
  let retainedNorm = 0, discardedNorm = 0;
  for (let i = 0; i < count; i++) {
    if (state[4 * i + 2] !== 0 || state[4 * i + 3] !== 0) throw new RangeError('projectSector requires an initial state with zero accumulated detector/escape losses.');
    const white = paritySign(i, n) === 1;
    const a = state[4 * i + (white ? 0 : 1)];
    const b = state[4 * i + (white ? 1 : 0)];
    packed.a[i] = a;
    retainedNorm += a * a;
    discardedNorm += b * b;
  }
  packed.projection = { retainedNorm, discardedNorm, inputNorm: retainedNorm + discardedNorm };
  return packed;
}

/** Relative complex-amplitude error of Rz-even symmetry (no phase alignment). */
export function mirrorEvenError(state, n) {
  const count = validateFull(state, n);
  let error = 0, norm = 0;
  for (let i = 0; i < count; i++) {
    const r = mirrorZIndex(i, n);
    error += (state[4 * i] - state[4 * r]) ** 2 + (state[4 * i + 1] - state[4 * r + 1]) ** 2;
    norm += state[4 * i] ** 2 + state[4 * i + 1] ** 2;
  }
  return norm === 0 ? 0 : Math.sqrt(error / norm);
}

/** Strict encoding of an Rz-even FULL wavefunction; amplitudes keep their scale. */
export function encodeMirrorEven(state, n, { tolerance = DEFAULT_TOLERANCE } = {}) {
  validateFull(state, n);
  toleranceValue(tolerance);
  if (n & 1) throw new RangeError('mirror-even requires even n, so reflection exchanges checkerboard colours.');
  if (mirrorEvenError(state, n) > tolerance) throw new RangeError('mirror-even cannot encode this state: complex amplitudes are not Rz-even.');
  const packed = newPacked('mirror-even', n, false);
  for (let i = 0; i < packed.a.length; i++) packed.a[i] = state[4 * i + (paritySign(i, n) === 1 ? 0 : 1)];
  copyLosses(state, packed);
  return packed;
}

function bAt(packed, i) {
  if (packed.kind === 'two-field') return packed.b[i];
  if (packed.kind === 'mirror-even') return paritySign(i, packed.n) * packed.a[mirrorZIndex(i, packed.n)];
  return 0;
}

/** Decode the FULL complex RGBA state, including full physical loss histories. */
export function decodePacked(packed, output = null) {
  const count = validatePacked(packed);
  const state = output || new Float64Array(4 * count);
  if (!(state instanceof Float64Array) || state.length !== 4 * count) throw new RangeError('Decode output must be Float64Array(4*n^3).');
  for (let i = 0; i < count; i++) {
    const a = packed.a[i], b = bAt(packed, i);
    const white = paritySign(i, packed.n) === 1;
    state[4 * i] = white ? a : -b;
    state[4 * i + 1] = white ? b : a;
    state[4 * i + 2] = packed.detected[i];
    state[4 * i + 3] = packed.escaped[i];
  }
  return state;
}

/** Check the assumptions BEFORE changing any amplitudes or counters. */
export function validatePackedGeometry(packed, geometry, { tolerance = DEFAULT_TOLERANCE } = {}) {
  const count = validatePacked(packed);
  toleranceValue(tolerance);
  if (!geometry || geometry.n !== packed.n || !(geometry.h > 0) || !Number.isFinite(geometry.h)) throw new RangeError('Geometry n/h does not match the representation.');
  for (const name of ['mask', 'potential', 'detectorRate', 'edgeRate']) {
    if (!geometry[name] || geometry[name].length !== count) throw new RangeError(`Geometry ${name} must have n^3 values.`);
    for (let i = 0; i < count; i++) {
      const value = geometry[name][i];
      if (!Number.isFinite(value)) throw new TypeError(`Geometry ${name} must be finite.`);
      if ((name === 'detectorRate' || name === 'edgeRate') && value < 0) throw new RangeError('Absorber rates must be nonnegative.');
      if (packed.kind === 'mirror-even') {
        const reflected = geometry[name][mirrorZIndex(i, packed.n)];
        const limit = name === 'mask' ? 0 : tolerance * Math.max(1, Math.abs(value), Math.abs(reflected));
        if (Math.abs(value - reflected) > limit) throw new RangeError(`mirror-even requires Rz-symmetric geometry: ${name} differs at a mirror pair.`);
      }
      if (packed.kind === 'sector-a' && name === 'potential' && value !== 0) throw new RangeError('sector-a cannot evolve a nonzero potential: V mixes a and b. Use two-field, or mirror-even when its additional symmetry holds.');
    }
  }
  return true;
}

function addLoss(packed, i, before, after, detector, escape) {
  const gamma = detector + escape;
  if (gamma > 0) {
    const loss = Math.max(0, before - after);
    packed.detected[i] += loss * detector / gamma;
    packed.escaped[i] += loss * escape / gamma;
  }
}

/**
 * Same symmetric Strang sequence as stepReference, with in-place disjoint bonds.
 * Potential evolution: (a,b) -> (c*a+s*b, c*b-s*a), c=cos(V dt), s=sin(V dt).
 * In mirror-even this is a rotation of the two stored mirror amplitudes, using
 * their OLD values together. Absorbers remove full decoded probability and
 * assign that loss to the physical voxel's detector/escape histories.
 */
export function stepPacked(packed, geometry, dt, count = 1) {
  validatePackedGeometry(packed, geometry);
  if (!Number.isFinite(dt) || dt < 0) throw new RangeError('dt must be finite and nonnegative.');
  if (!Number.isInteger(count) || count < 0) throw new RangeError('count must be a nonnegative integer.');
  const { n, h, mask, potential, detectorRate, edgeRate } = geometry;
  const { a, b } = packed;
  const groups = makeBondSequence();
  const strides = [1, n, n * n];

  function local(duration) {
    if (packed.kind === 'mirror-even') {
      // n is even, so every voxel has exactly one distinct reflected partner.
      for (let z = 0; z < n / 2; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
        const i = voxelIndex(x, y, z, n), r = mirrorZIndex(i, n);
        if (!mask[i]) { a[i] = 0; a[r] = 0; continue; }
        const oldI = a[i], oldR = a[r];
        const phase = potential[i] * duration, c = Math.cos(phase), s = Math.sin(phase);
        const sign = ((x + y + z) & 1) === 0 ? 1 : -1;
        let nextI = c * oldI + sign * s * oldR;
        let nextR = c * oldR - sign * s * oldI;
        // This pair sum is the FULL density at EACH of the two mirror voxels.
        const before = nextI * nextI + nextR * nextR;
        const keep = Math.exp(-(detectorRate[i] + edgeRate[i]) * duration);
        nextI *= keep; nextR *= keep;
        const after = nextI * nextI + nextR * nextR;
        a[i] = nextI; a[r] = nextR;
        addLoss(packed, i, before, after, detectorRate[i], edgeRate[i]);
        addLoss(packed, r, before, after, detectorRate[r], edgeRate[r]);
      }
      return;
    }
    for (let i = 0; i < a.length; i++) {
      if (!mask[i]) { a[i] = 0; if (b) b[i] = 0; continue; }
      let nextA = a[i], nextB = b ? b[i] : 0;
      if (b && potential[i] !== 0) {
        const phase = potential[i] * duration, c = Math.cos(phase), s = Math.sin(phase);
        nextA = c * a[i] + s * b[i];
        nextB = c * b[i] - s * a[i];
      }
      const before = nextA * nextA + nextB * nextB;
      const keep = Math.exp(-(detectorRate[i] + edgeRate[i]) * duration);
      nextA *= keep; nextB *= keep;
      a[i] = nextA; if (b) b[i] = nextB;
      addLoss(packed, i, before, nextA * nextA + nextB * nextB, detectorRate[i], edgeRate[i]);
    }
  }

  for (let step = 0; step < count; step++) {
    local(dt / 2);
    for (const { axis, parity, fraction } of groups) {
      const theta = dt * fraction / (h * h), c = Math.cos(theta), s = Math.sin(theta);
      for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
        const coordinate = axis === 0 ? x : axis === 1 ? y : z;
        if ((coordinate & 1) !== parity || coordinate + 1 >= n) continue;
        const i = voxelIndex(x, y, z, n), j = i + strides[axis];
        if (!mask[i] || !mask[j]) continue;
        const orientation = ((x + y + z) & 1) === 0 ? -1 : 1;
        const ai = a[i], aj = a[j];
        a[i] = c * ai + orientation * s * aj;
        a[j] = c * aj - orientation * s * ai;
        if (b) {
          const bi = b[i], bj = b[j];
          b[i] = c * bi + orientation * s * bj;
          b[j] = c * bj - orientation * s * bi;
        }
      }
    }
    local(dt / 2);
    packed.t += dt;
  }
  return packed;
}

/** Actual owned typed-array bytes. Geometry, JS object overhead and decode
 * scratch space are excluded explicitly; detector/escape arrays are included.
 */
export function representationStorage(packed) {
  const voxelCount = validatePacked(packed);
  const amplitudeBytes = packed.a.byteLength + (packed.b?.byteLength || 0);
  const lossBytes = packed.detected.byteLength + packed.escaped.byteLength;
  return { kind: packed.kind, voxelCount, amplitudeArrays: packed.b ? 2 : 1,
    amplitudeScalars: amplitudeBytes / Float64Array.BYTES_PER_ELEMENT,
    amplitudeBytes, lossBytes, totalArrayBytes: amplitudeBytes + lossBytes,
    complexAmplitudeBytes: 2 * voxelCount * Float64Array.BYTES_PER_ELEMENT,
    referenceInterleavedBytes: 4 * voxelCount * Float64Array.BYTES_PER_ELEMENT };
}

/** Full physical budget, screen(y,z) and unbinned y profile; no normalization. */
export function diagnosePacked(packed) {
  const count = validatePacked(packed), { n } = packed;
  const screen = new Float64Array(n * n), profile = new Float64Array(n);
  let norm = 0, detected = 0, escaped = 0, maxDensity = 0, maxScreen = 0;
  for (let i = 0; i < count; i++) {
    const bi = bAt(packed, i), density = packed.a[i] ** 2 + bi ** 2;
    const yz = Math.floor(i / n), y = yz % n;
    norm += density; maxDensity = Math.max(maxDensity, density);
    detected += packed.detected[i]; escaped += packed.escaped[i];
    screen[yz] += packed.detected[i]; profile[y] += packed.detected[i];
  }
  for (const value of screen) maxScreen = Math.max(maxScreen, value);
  return { norm, detected, escaped, total: norm + detected + escaped,
    screen, profile, maxDensity, maxScreen, t: packed.t };
}

/**
 * Instantaneous probability current OUTWARD from site i toward adjacent j,
 * for H=-J A and J=1/h^2: current = 2J Im(conj(psi_i)*psi_j).
 * Accepts a full RGBA state or one of the packed objects. This is a probability
 * per time (cell amplitudes), not a classical mass/velocity or fluid solver.
 * Same-colour/non-neighbour pairs are not physical bonds of this lattice; callers
 * choose the adjacent, open pairs whose currents they want to sum.
 */
export function bondProbabilityCurrent(stateOrPacked, i, j, h) {
  if (!Number.isFinite(h) || h <= 0) throw new RangeError('h must be positive and finite.');
  const packed = stateOrPacked?.a ? stateOrPacked : null;
  const count = packed ? packed.a.length : stateOrPacked.length / 4;
  if (!Number.isInteger(i) || !Number.isInteger(j) || i < 0 || j < 0 || i >= count || j >= count) throw new RangeError('Bond indices are outside the state.');
  let ri, ii, rj, ij;
  if (packed) {
    const ai = packed.a[i], bi = bAt(packed, i), aj = packed.a[j], bj = bAt(packed, j);
    const wi = paritySign(i, packed.n) === 1, wj = paritySign(j, packed.n) === 1;
    ri = wi ? ai : -bi; ii = wi ? bi : ai;
    rj = wj ? aj : -bj; ij = wj ? bj : aj;
  } else {
    ri = stateOrPacked[4 * i]; ii = stateOrPacked[4 * i + 1];
    rj = stateOrPacked[4 * j]; ij = stateOrPacked[4 * j + 1];
  }
  return 2 * (ri * ij - ii * rj) / (h * h);
}
