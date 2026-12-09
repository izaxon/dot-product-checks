import { QuantumSimulation } from './quantum3d-engine.js';
import { QuantumRenderer } from './quantum3d-renderer.js';
import { buildGeometry, createInitialState, stepReference, atlasOffset } from './quantum3d-model.js';

const $ = id => document.getElementById(id);
const canvas = $('preview');
const button = $('run');
const summary = $('summary');
const results = $('results');
let running = false;
let gl;

const nextPaint = () => new Promise(resolve => requestAnimationFrame(() => resolve()));
const sci = number => Number.isFinite(number) ? number.toExponential(6) : String(number);

function report(title, passed, details) {
  const row = document.createElement('li');
  row.dataset.result = passed ? 'pass' : 'fail';
  const heading = document.createElement('strong');
  heading.className = passed ? 'pass' : 'fail';
  heading.textContent = `${passed ? 'PASS' : 'FAIL'} · ${title}`;
  const text = document.createElement('pre');
  text.textContent = details;
  row.append(heading, text);
  results.append(row);
  return passed;
}

function assertNoGLError(label) {
  const error = gl.getError();
  if (error !== gl.NO_ERROR) throw new Error(`${label}: WebGL error 0x${error.toString(16)}`);
  if (gl.isContextLost()) throw new Error(`${label}: WebGL context lost`);
}

function readState(sim) {
  const framebuffer = gl.createFramebuffer();
  if (!framebuffer) throw new Error('Cannot allocate a readback framebuffer.');
  try {
    gl.bindFramebuffer(gl.FRAMEBUFFER, framebuffer);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, sim.texture, 0);
    if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE) throw new Error('Readback framebuffer is incomplete.');
    const data = new Float32Array(sim.atlasWidth * sim.atlasHeight * 4);
    gl.bindBuffer(gl.PIXEL_PACK_BUFFER, null);
    gl.pixelStorei(gl.PACK_ALIGNMENT, 1);
    gl.readPixels(0, 0, sim.atlasWidth, sim.atlasHeight, gl.RGBA, gl.FLOAT, data);
    assertNoGLError('RGBA32F readback');
    return data;
  } finally {
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.deleteFramebuffer(framebuffer);
  }
}

function checkCase(test, renderer) {
  const config = test.config;
  const geometry = buildGeometry(config);
  const reference = createInitialState(config, geometry);
  const sim = new QuantumSimulation(gl, config);
  try {
    // Shader compilation occurs in the constructors. Interleave the same renderer
    // used by the app so viewport, framebuffer, texture, program and VAO state vary.
    for (let i = 0; i < test.steps; i++) {
      if (i === 0 || i === Math.floor(test.steps / 2)) {
        renderer.render(sim, { diagnostics: sim.readDiagnostics(), view: i ? 'volume' : 'slice', phase: true });
        assertNoGLError('Renderer draw');
      }
      sim.step(1);
    }
    stepReference(reference, geometry, sim.dt, sim.mode, test.steps);
    const diagnostics = sim.readDiagnostics();
    assertNoGLError('Evolution and detector reduction');
    const actual = readState(sim);
    let squaredError = 0, squaredReference = 0, maxError = 0, maxLossError = 0;
    let norm = 0, detected = 0, escaped = 0, blockedMaximum = 0, maxScreenError = 0;
    const screen = new Float64Array(sim.n * sim.n);
    for (let z = 0; z < sim.n; z++) for (let y = 0; y < sim.n; y++) for (let x = 0; x < sim.n; x++) {
      const i = x + sim.n * (y + sim.n * z);
      const a = atlasOffset(x, y, z, sim.n, sim.tiles);
      for (let channel = 0; channel < 4; channel++) {
        const delta = actual[a + channel] - reference[4 * i + channel];
        squaredError += delta * delta;
        squaredReference += reference[4 * i + channel] ** 2;
        maxError = Math.max(maxError, Math.abs(delta));
        if (channel >= 2) maxLossError = Math.max(maxLossError, Math.abs(delta));
      }
      const probability = actual[a] ** 2 + actual[a + 1] ** 2;
      norm += probability;
      detected += actual[a + 2];
      escaped += actual[a + 3];
      screen[y + sim.n * z] += actual[a + 2];
      if (!geometry.mask[i]) blockedMaximum = Math.max(blockedMaximum, probability);
    }
    for (let i = 0; i < screen.length; i++) maxScreenError = Math.max(maxScreenError, Math.abs(screen[i] - diagnostics.screen[i]));

    // Entire unused atlas tiles must remain zero in all four channels.
    let paddingMaximum = 0;
    const tileRows = Math.ceil(sim.n / sim.tiles);
    for (let z = sim.n; z < sim.tiles * tileRows; z++) for (let y = 0; y < sim.n; y++) for (let x = 0; x < sim.n; x++) {
      const a = atlasOffset(x, y, z, sim.n, sim.tiles);
      for (let channel = 0; channel < 4; channel++) paddingMaximum = Math.max(paddingMaximum, Math.abs(actual[a + channel]));
    }

    const relativeError = Math.sqrt(squaredError / Math.max(squaredReference, 1e-30));
    const total = norm + detected + escaped;
    const budgetError = Math.abs(total - 1);
    const reductionError = Math.max(Math.abs(norm - diagnostics.norm), Math.abs(detected - diagnostics.detected), Math.abs(escaped - diagnostics.escaped), maxScreenError);
    const values = [relativeError, maxError, maxLossError, total, reductionError, paddingMaximum, blockedMaximum];
    const passed = values.every(Number.isFinite) && relativeError < 1e-4 && maxError < 2e-5 && budgetError < 1e-4 && reductionError < 2e-5 && blockedMaximum === 0 && paddingMaximum === 0;
    renderer.render(sim, { diagnostics });
    assertNoGLError('Final renderer draw');
    return report(test.title, passed, [
      `${sim.n}³ voxels · ${sim.mode} · ${config.experiment} · ${test.steps} steps · dt=${sci(sim.dt)}`,
      `GPU/CPU relative L2 error: ${sci(relativeError)}`,
      `Maximum component error: ${sci(maxError)}; loss-channel error: ${sci(maxLossError)}`,
      `Surviving ${sci(norm)} + detected ${sci(detected)} + escaped ${sci(escaped)} = ${sci(total)}`,
      `Probability budget error: ${sci(budgetError)}; detector reduction error: ${sci(reductionError)}`,
      `Blocked-cell probability: ${sci(blockedMaximum)}; unused atlas magnitude: ${sci(paddingMaximum)}`,
      'Renderer calls were interleaved with simulation steps; WebGL error checks passed.',
    ].join('\n'));
  } finally {
    sim.dispose();
  }
}

async function run() {
  if (running) return;
  running = true;
  button.disabled = true;
  summary.className = '';
  summary.textContent = 'Running on this browser…';
  results.replaceChildren();
  const started = performance.now();
  let renderer;
  let passed = 0;
  let attempted = 0;
  try {
    await nextPaint();
    gl ||= canvas.getContext('webgl2', { antialias: false, alpha: false, preserveDrawingBuffer: true });
    if (!gl) throw new Error('WebGL2 is unavailable.');
    if (!gl.getExtension('EXT_color_buffer_float')) throw new Error('EXT_color_buffer_float is unavailable.');
    const vendor = gl.getParameter(gl.VENDOR);
    const rendererName = gl.getParameter(gl.RENDERER);
    $('device').textContent = `${gl.getParameter(gl.VERSION)} · ${vendor} · ${rendererName}`;
    renderer = new QuantumRenderer(gl, canvas);
    const tests = [
      { title: 'Complex free evolution, even grid and padded atlas', config: { n: 8, mode: 'complex', experiment: 'free', wavelength: 24, absorbers: false }, steps: 12 },
      { title: 'Complex free evolution with absorber accounting, odd grid', config: { n: 9, mode: 'complex', experiment: 'free', wavelength: 24, absorbers: true }, steps: 14 },
      { title: 'Compact checkerboard with double-slit hard walls', config: { n: 8, mode: 'compact', experiment: 'double', wavelength: 24, slitWidth: 10, slitHeight: 32, absorbers: false }, steps: 10 },
      { title: 'Compact odd grid, walls and absorber accounting', config: { n: 9, mode: 'compact', experiment: 'double', wavelength: 24, slitWidth: 10, slitHeight: 32, absorbers: true }, steps: 14 },
      { title: 'Complex potential barrier and absorber accounting', config: { n: 9, mode: 'complex', experiment: 'tunnel', wavelength: 24, barrierWidth: 10, potentialHeight: 1.2, absorbers: true }, steps: 12 },
    ];
    for (const test of tests) {
      summary.textContent = `Running ${attempted + 1} of ${tests.length}…`;
      await nextPaint();
      attempted++;
      try { if (checkCase(test, renderer)) passed++; }
      catch (error) { report(test.title, false, error.message || String(error)); }
    }
    const elapsed = (performance.now() - started) / 1000;
    summary.className = passed === attempted ? 'pass' : 'fail';
    summary.textContent = `${passed}/${attempted} GPU checks passed · ${elapsed.toFixed(2)} s`;
    document.documentElement.dataset.checkResult = passed === attempted ? 'pass' : 'fail';
  } catch (error) {
    report('GPU checks could not run', false, error.message || String(error));
    summary.className = 'fail';
    summary.textContent = 'GPU checks could not run';
    document.documentElement.dataset.checkResult = 'unavailable';
  } finally {
    renderer?.dispose();
    button.disabled = false;
    running = false;
  }
}

button.addEventListener('click', run);
run();
