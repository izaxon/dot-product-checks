/**
 * Pure model for the 3-D lattice experiment. No DOM, WebGL or dependencies.
 *
 * Units: physical box length 64, h = 64 / n, hbar = 1, hbar^2 / (2m) = 1.
 * H = -J A + V, J = 1/h^2. The omitted 6J identity is a global phase.
 * A only contains bonds between valid voxels, including at a hard wall.
 * State is interleaved [real (or phi), imaginary (or zero), detected, escaped].
 * Amplitudes are cell amplitudes: sum |psi_j|^2 = 1, not density samples.
 */

export const DEFAULT_CONFIG = Object.freeze({
  n: 64,
  mode: 'complex',
  experiment: 'double',
  wavelength: 8,
  separation: 14,
  slitWidth: 4,
  slitHeight: 20,
  potentialHeight: 1.2,
  barrierWidth: 2,
  sourceOffsetZ: 0,
  phaseTiltZ: 0,
  absorbers: true,
});

export const BOX_LENGTH = 64;
export const WALL_POSITION = 25.6;
export const DETECTOR_START = 51.2;

const finite = (value, fallback) => Number.isFinite(Number(value)) ? Number(value) : fallback;
const clamp = (value, min, max) => Math.min(max, Math.max(min, value));

export function normalizeConfig(input = {}) {
  const c = { ...DEFAULT_CONFIG, ...input };
  c.n = Math.round(clamp(finite(c.n, 64), 4, 128));
  c.mode = c.mode === 'compact' ? 'compact' : 'complex';
  c.experiment = ['free', 'single', 'double', 'tunnel'].includes(c.experiment) ? c.experiment : 'double';
  if (c.experiment === 'tunnel') c.mode = 'complex';
  c.wavelength = clamp(finite(c.wavelength, 8), 2, 64);
  c.separation = clamp(finite(c.separation, 14), 0, 48);
  c.slitWidth = clamp(finite(c.slitWidth, 4), 0.1, 48);
  c.slitHeight = clamp(finite(c.slitHeight, 20), 0.1, 64);
  c.potentialHeight = clamp(finite(c.potentialHeight, 1.2), 0, 100);
  c.barrierWidth = clamp(finite(c.barrierWidth, 2), 0.1, 20);
  c.sourceOffsetZ = clamp(finite(c.sourceOffsetZ, 0), -16, 16);
  c.phaseTiltZ = clamp(finite(c.phaseTiltZ, 0), -0.5, 0.5);
  c.absorbers = c.absorbers !== false;
  // An optional smaller dt is useful for independent convergence checks.
  if (c.dt !== undefined) c.dt = clamp(finite(c.dt, 0.12 * (64 / c.n) ** 2), 1e-6, 0.5 * (64 / c.n) ** 2);
  return c;
}

export function atlasLayout(n) {
  const tiles = Math.ceil(Math.sqrt(n));
  const width = n * tiles;
  const height = n * Math.ceil(n / tiles);
  return { n, tiles, width, height, atlasWidth: width, atlasHeight: height };
}

export const voxelIndex = (x, y, z, n) => x + n * (y + n * z);

/** RGBA element offset into the atlas; each z slice is a tile. */
export function atlasOffset(x, y, z, n, tiles = Math.ceil(Math.sqrt(n))) {
  return 4 * (x + (z % tiles) * n + n * tiles * (y + Math.floor(z / tiles) * n));
}

export function buildGeometry(input = {}) {
  const config = normalizeConfig(input);
  const { n } = config;
  const h = BOX_LENGTH / n;
  const count = n ** 3;
  const mask = new Uint8Array(count);
  const potential = new Float64Array(count);
  const detectorRate = new Float64Array(count);
  const edgeRate = new Float64Array(count);
  const wallThickness = Math.max(1.5, h);
  const tunnelThickness = Math.max(config.barrierWidth, h);
  const centres = config.experiment === 'single' ? [32] : [32 - config.separation / 2, 32 + config.separation / 2];

  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = voxelIndex(x, y, z, n);
    const px = (x + 0.5) * h;
    const py = (y + 0.5) * h;
    const pz = (z + 0.5) * h;
    const inWall = Math.abs(px - WALL_POSITION) <= wallThickness / 2;
    const inSlit = Math.abs(pz - 32) <= config.slitHeight / 2 && centres.some(c => Math.abs(py - c) <= config.slitWidth / 2);
    const hard = (config.experiment === 'single' || config.experiment === 'double') && inWall && !inSlit;
    mask[i] = hard ? 0 : 1;
    if (config.experiment === 'tunnel' && Math.abs(px - WALL_POSITION) <= tunnelThickness / 2) potential[i] = config.potentialHeight;
    if (!config.absorbers || hard) continue;

    // Imaginary absorbing potentials: amplitude decays as exp(-gamma * dt).
    // The right layer is the detector. Left, top/bottom and front/back are escape.
    const detector = Math.max(0, (px - DETECTOR_START) / (64 - DETECTOR_START));
    const left = Math.max(0, (6 - px) / 6);
    const lowY = Math.max(0, (6 - py) / 6);
    const highY = Math.max(0, (py - 58) / 6);
    const lowZ = Math.max(0, (6 - pz) / 6);
    const highZ = Math.max(0, (pz - 58) / 6);
    detectorRate[i] = 0.8 * detector ** 2;
    edgeRate[i] = 0.8 * (left ** 2 + lowY ** 2 + highY ** 2 + lowZ ** 2 + highZ ** 2);
  }
  return { config, n, h, mask, potential, detectorRate, edgeRate, wallThickness, tunnelThickness };
}

/**
 * A normalized, finite Gaussian pulse. For barrier experiments its negligible
 * tail beyond the front of the wall is removed, so no initial probability is
 * already on the transmitted side. Compact mode is a parity projection of the
 * packet, not an arbitrary complex wavefunction encoded losslessly.
 */
export function createInitialState(input = {}, geometry = null) {
  const g = geometry || buildGeometry(input);
  const { config, n, h, mask } = g;
  const state = new Float64Array(4 * n ** 3);
  const k = 2 * Math.PI / config.wavelength;
  const front = WALL_POSITION - (config.experiment === 'tunnel' ? g.tunnelThickness : g.wallThickness) / 2;
  let norm = 0;
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = voxelIndex(x, y, z, n);
    const px = (x + 0.5) * h;
    if (!mask[i] || (config.experiment !== 'free' && px >= front)) continue;
    const py = (y + 0.5) * h;
    const pz = (z + 0.5) * h;
    const envelope = Math.exp(-((px - 12) ** 2) / 36 - ((py - 32) ** 2) / 576 - ((pz - 32 - config.sourceOffsetZ) ** 2) / 400);
    // The tilt is a physical wavevector component (radians per length unit).
    // Its origin stays at the box centre when the envelope is displaced.
    const phase = k * px + config.phaseTiltZ * (pz - 32);
    let re = envelope * Math.cos(phase);
    let im = envelope * Math.sin(phase);
    if (config.mode === 'compact') {
      re = ((x + y + z) & 1) === 0 ? re : im;
      im = 0;
    }
    state[4 * i] = re;
    state[4 * i + 1] = im;
    norm += re * re + im * im;
  }
  if (!(norm > 0) || !Number.isFinite(norm)) throw new Error('The initial wavepacket has zero or invalid norm.');
  const scale = 1 / Math.sqrt(norm);
  for (let i = 0; i < state.length; i += 4) {
    state[i] *= scale;
    state[i + 1] *= scale;
  }
  return state;
}

/** Symmetric Strang splitting of x-even,x-odd,y-even,y-odd,z-even,z-odd. */
export function makeBondSequence() {
  const groups = [];
  for (let axis = 0; axis < 3; axis++) for (let parity = 0; parity < 2; parity++) groups.push({ axis, parity });
  return [
    ...groups.slice(0, 5).map(g => ({ ...g, fraction: 0.5 })),
    { ...groups[5], fraction: 1 },
    ...groups.slice(0, 5).reverse().map(g => ({ ...g, fraction: 0.5 })),
  ];
}

/** Exact two-site rotation, also used to test the GPU formulas independently. */
export function rotateBond(aRe, aIm, bRe, bIm, theta, mode = 'complex', whiteA = true) {
  const c = Math.cos(theta), s = Math.sin(theta);
  if (mode === 'compact') {
    const sign = whiteA ? -1 : 1;
    return [c * aRe + sign * s * bRe, 0, c * bRe - sign * s * aRe, 0];
  }
  return [c * aRe - s * bIm, c * aIm + s * bRe, c * bRe - s * aIm, c * bIm + s * aRe];
}

/** Reference CPU implementation for small-grid tests; mutates state in place. */
export function stepReference(state, geometry, dt, mode = geometry.config.mode, count = 1) {
  const { n, h, mask, potential, detectorRate, edgeRate } = geometry;
  const groups = makeBondSequence();
  const stride = [1, n, n * n];

  function local(duration) {
    for (let i = 0; i < mask.length; i++) {
      const j = 4 * i;
      if (!mask[i]) { state[j] = 0; state[j + 1] = 0; continue; }
      let re = state[j], im = mode === 'compact' ? 0 : state[j + 1];
      if (mode !== 'compact' && potential[i] !== 0) {
        const c = Math.cos(potential[i] * duration), s = Math.sin(potential[i] * duration);
        const nextRe = c * re + s * im;
        im = c * im - s * re;
        re = nextRe;
      }
      const gamma = detectorRate[i] + edgeRate[i];
      if (gamma > 0) {
        const before = re * re + im * im;
        const keep = Math.exp(-gamma * duration);
        re *= keep; im *= keep;
        const loss = Math.max(0, before - re * re - im * im);
        state[j + 2] += loss * detectorRate[i] / gamma;
        state[j + 3] += loss * edgeRate[i] / gamma;
      }
      state[j] = re; state[j + 1] = im;
    }
  }

  for (let step = 0; step < count; step++) {
    local(dt / 2);
    for (const { axis, parity, fraction } of groups) {
      const theta = dt * fraction / (h * h);
      for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
        const coord = axis === 0 ? x : axis === 1 ? y : z;
        if ((coord & 1) !== parity || coord + 1 >= n) continue;
        const a = voxelIndex(x, y, z, n), b = a + stride[axis];
        if (!mask[a] || !mask[b]) continue;
        const p = 4 * a, q = 4 * b;
        const [ar, ai, br, bi] = rotateBond(state[p], state[p + 1], state[q], state[q + 1], theta, mode, ((x + y + z) & 1) === 0);
        state[p] = ar; state[p + 1] = ai; state[q] = br; state[q + 1] = bi;
      }
    }
    local(dt / 2);
  }
  return state;
}

/** GPU upload arrays plus the volume data used by independent CPU checks. */
export function makeInitialData(input = {}) {
  const geometry = buildGeometry(input);
  const state = createInitialState(geometry.config, geometry);
  const { n } = geometry;
  const layout = atlasLayout(n);
  const stateAtlas = new Float32Array(4 * layout.width * layout.height);
  const geometryAtlas = new Float32Array(stateAtlas.length);
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = voxelIndex(x, y, z, n);
    const a = atlasOffset(x, y, z, n, layout.tiles);
    stateAtlas[a] = state[4 * i]; stateAtlas[a + 1] = state[4 * i + 1];
    geometryAtlas[a] = geometry.mask[i];
    geometryAtlas[a + 1] = geometry.potential[i];
    geometryAtlas[a + 2] = geometry.detectorRate[i];
    geometryAtlas[a + 3] = geometry.edgeRate[i];
  }
  return { ...layout, geometry, state, stateAtlas, geometryAtlas, config: geometry.config, h: geometry.h };
}
