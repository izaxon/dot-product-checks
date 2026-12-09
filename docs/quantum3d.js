import { QuantumSimulation, DEFAULT_CONFIG } from './quantum3d-engine.js';
import { QuantumRenderer } from './quantum3d-renderer.js';

const $ = id => document.getElementById(id);
const canvas = $('scene');
const END_TIME = 70;
const number = (v, digits = 1) => Number(v).toLocaleString('sv-SE', { minimumFractionDigits: digits, maximumFractionDigits: digits });
const percent = v => number(100 * v) + ' %';
const names = { complex: 'Komplex', compact: 'Schackbräde' };
const params = new URLSearchParams(location.search);
const requestedN = Number(params.get('n'));
const config = { ...DEFAULT_CONFIG, n: [48, 64, 96, 128].includes(requestedN) ? requestedN : 64 };
const ui = {
  playing: !matchMedia('(prefers-reduced-motion: reduce)').matches && !params.has('paused'),
  comparing: false, speed: 4, view: 'volume', sliceAxis: 'z', slicePosition: 0.5,
  exposure: 1, phase: false, ready: false, failed: false
};
let gl, sim, second, renderer, diagnostic, secondDiagnostic;
let resetTimer, lastDiagnostic = 0, lastFpsTime = performance.now(), frames = 0, fps = 0;
const detectorContext = $('detector').getContext('2d');
const profileContext = $('profile').getContext('2d');
const heatmapBuffer = document.createElement('canvas');
let heatmapImage, heatmapN = 0;

function showError(error) {
  console.error(error);
  ui.playing = false;
  ui.failed = true;
  $('notice').hidden = false;
  $('notice').textContent = '3D-vyn kunde inte starta här. Den behöver WebGL 2 och stöd för flyttal på grafikkortet. Prova att ladda om sidan eller öppna den i en aktuell Chrome, Edge eller Safari. Detalj: ' + (error.message || String(error));
  $('run-state').textContent = 'Kunde inte köra';
  $('grid-info').textContent = '3D-stöd saknas i den här webbläsaren';
  $('scene-hint').textContent = 'Öppna länken i en webbläsare med WebGL 2';
  $('detector-state').textContent = 'Simuleringen kunde inte starta';
  for (const id of ['remaining', 'detected', 'escaped', 'balance']) $(id).textContent = '—';
  document.querySelectorAll('.scene-card button, .scene-card input, .scene-card select, .settings button, .settings input, .settings select').forEach(element => { element.disabled = true; });
}

function syncControls() {
  $('resolution').value = String(config.n);
  $('experiment').value = config.experiment;
  for (const key of ['wavelength', 'separation', 'slitWidth', 'slitHeight', 'potentialHeight', 'barrierWidth']) {
    $(key).value = String(config[key]);
    $(key + '-value').textContent = number(config[key], Number.isInteger(config[key]) ? 0 : 1);
  }
  const tunnel = config.experiment === 'tunnel';
  const slits = config.experiment === 'single' || config.experiment === 'double';
  $('slit-settings').hidden = !slits;
  $('potential-settings').hidden = !tunnel;
  $('separation').disabled = config.experiment !== 'double';
  document.querySelectorAll('[data-model]').forEach(button => {
    button.setAttribute('aria-pressed', String(button.dataset.model === config.mode));
    button.disabled = tunnel && button.dataset.model === 'compact';
  });
  $('compare').disabled = tunnel;
  $('compare').checked = ui.comparing;
  $('phase').disabled = config.mode === 'compact';
  if (config.mode === 'compact') ui.phase = false;
  $('phase').checked = ui.phase;
  $('model-note').textContent = tunnel
    ? 'En rumslig potential använder den komplexa modellen. Vågpulsen har en spridning i energi.'
    : config.mode === 'compact'
      ? 'En projektion av vågpaketet på det tvåfärgade nätet, med ett tal i varje cell.'
      : 'En komplex vågfunktion som också kan utvecklas i en potential.';
  $('primary-label').textContent = names[config.mode];
  $('secondary-label').textContent = names[config.mode === 'complex' ? 'compact' : 'complex'];
  $('secondary-legend').hidden = !ui.comparing;
  $('profile-note').textContent = ui.comparing
    ? 'Kurvorna är normaliserade var för sig. Schackbrädet startar med en projektion av samma vågpaket, så profilerna behöver inte vara identiska.'
    : 'Kurvan visar fördelningen bland detektorns registreringar. Färgskalan anpassas till mönstrets ljusaste punkt.';
  $('play').textContent = ui.playing ? 'Pausa' : sim && sim.t >= END_TIME ? 'Ny våg' : 'Spela';
  $('speed-value').textContent = String(ui.speed);
}

function restart(overrides = {}) {
  if (!gl || ui.failed) return;
  clearTimeout(resetTimer);
  Object.assign(config, overrides);
  if (config.experiment === 'tunnel') {
    config.mode = 'complex';
    ui.comparing = false;
  }
  try {
    // Drop the second volume before reallocating, especially on mobile GPUs.
    if (second) { second.dispose(); second = null; }
    if (sim) sim.reset(config);
    else sim = new QuantumSimulation(gl, config);
    Object.assign(config, sim.config);
    if (ui.comparing) second = new QuantumSimulation(gl, { ...config, mode: config.mode === 'complex' ? 'compact' : 'complex' });
    diagnostic = sim.readDiagnostics();
    secondDiagnostic = second ? second.readDiagnostics() : null;
    lastDiagnostic = 0;
    syncControls();
    updateReadouts();
    drawDetector();
    drawProfile();
  } catch (error) { showError(error); }
}

function scheduleRestart() {
  clearTimeout(resetTimer);
  resetTimer = setTimeout(() => restart(), 140);
}

function updateReadouts() {
  if (!diagnostic) return;
  $('remaining').textContent = percent(diagnostic.norm);
  $('detected').textContent = percent(diagnostic.detected);
  $('escaped').textContent = percent(diagnostic.escaped);
  $('balance').textContent = percent(diagnostic.total);
  $('balance').title = 'Avvikelse från 100 %: ' + (100 * diagnostic.balanceError).toExponential(2) + ' procentenheter';
  $('detector-state').textContent = diagnostic.detected < 1e-6 ? 'Väntar på vågen' : percent(diagnostic.detected) + ' av startvågen registrerad';
  $('comparison-metric').textContent = '';
  if (secondDiagnostic && diagnostic.detected > 1e-5 && secondDiagnostic.detected > 1e-5) {
    // Compare coarse physical bins; the compact encoding has a sublattice carrier.
    const bins = Math.min(24, sim.n), p = new Float64Array(bins), q = new Float64Array(bins);
    for (let y = 0; y < sim.n; y++) {
      const bin = Math.min(bins - 1, Math.floor(y / sim.n * bins));
      p[bin] += diagnostic.profile[y] / diagnostic.detected;
      q[bin] += secondDiagnostic.profile[y] / secondDiagnostic.detected;
    }
    let tv = 0;
    for (let i = 0; i < bins; i++) tv += Math.abs(p[i] - q[i]) / 2;
    $('comparison-metric').textContent = 'Profilskillnad ' + percent(tv);
    $('comparison-metric').title = 'Totalvariationsavstånd mellan normaliserade profiler i ' + bins + ' intervall. Detta jämför skärmens y-profil, inte de fulla vågfunktionerna.';
  }
}

function detectorColor(value) {
  const v = Math.max(0, Math.min(1, Math.sqrt(value)));
  const low = [11, 20, 31], mid = [45, 212, 191], high = [255, 229, 160];
  const a = v < 0.7 ? low : mid, b = v < 0.7 ? mid : high;
  const t = v < 0.7 ? v / 0.7 : (v - 0.7) / 0.3;
  return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
}

function drawDetector() {
  if (!diagnostic) return;
  const n = sim.n;
  if (n !== heatmapN) {
    heatmapN = n; heatmapBuffer.width = heatmapBuffer.height = n;
    heatmapImage = heatmapBuffer.getContext('2d').createImageData(n, n);
  }
  const peak = Math.max(diagnostic.maxScreen, 1e-12);
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) {
    const color = detectorColor(diagnostic.screen[y + n * z] / peak);
    const offset = 4 * (y + n * (n - 1 - z));
    heatmapImage.data[offset] = color[0];
    heatmapImage.data[offset + 1] = color[1];
    heatmapImage.data[offset + 2] = color[2];
    heatmapImage.data[offset + 3] = 255;
  }
  heatmapBuffer.getContext('2d').putImageData(heatmapImage, 0, 0);
  const target = $('detector'), size = Math.max(180, Math.round(target.clientWidth * Math.min(devicePixelRatio || 1, 2)));
  if (target.width !== size) target.width = target.height = size;
  detectorContext.imageSmoothingEnabled = true;
  detectorContext.drawImage(heatmapBuffer, 0, 0, size, size);
}

function drawProfile() {
  const target = $('profile'), ratio = Math.min(devicePixelRatio || 1, 2);
  const w = Math.max(220, target.clientWidth), h = Math.max(155, target.clientHeight);
  if (target.width !== Math.round(w * ratio) || target.height !== Math.round(h * ratio)) {
    target.width = Math.round(w * ratio); target.height = Math.round(h * ratio);
  }
  const ctx = profileContext;
  ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  ctx.clearRect(0, 0, w, h);
  const x0 = 28, x1 = w - 12, y0 = 18, y1 = h - 27;
  ctx.strokeStyle = '#293746'; ctx.lineWidth = 1;
  for (let i = 0; i <= 3; i++) {
    const y = y0 + (y1 - y0) * i / 3;
    ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.stroke();
  }
  ctx.fillStyle = '#91a2b3'; ctx.font = '10px system-ui'; ctx.textAlign = 'center';
  for (const f of [0, 0.25, 0.5, 0.75, 1]) ctx.fillText(String(Math.round(64 * f)), x0 + (x1 - x0) * f, y1 + 17);
  if (!diagnostic || diagnostic.detected < 1e-8) {
    ctx.fillStyle = '#8395a6'; ctx.font = '12px system-ui'; ctx.fillText('Mönstret växer fram när vågen når skärmen', (x0 + x1) / 2, (y0 + y1) / 2);
    return;
  }
  const curves = [{ data: diagnostic, color: '#2dd4bf' }];
  if (secondDiagnostic && secondDiagnostic.detected >= 1e-8) curves.push({ data: secondDiagnostic, color: '#f2b66d' });
  let max = 1e-12;
  curves.forEach(curve => {
    curve.values = Array.from(curve.data.profile, v => v / curve.data.detected);
    curve.values.forEach(v => { max = Math.max(max, v); });
  });
  curves.forEach((curve, index) => {
    ctx.beginPath();
    curve.values.forEach((v, i) => {
      const x = x0 + (i + 0.5) / curve.values.length * (x1 - x0), y = y1 - v / max * (y1 - y0 - 4);
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    });
    ctx.strokeStyle = curve.color; ctx.lineWidth = index ? 1.7 : 2;
    ctx.setLineDash(index ? [5, 3] : []); ctx.stroke(); ctx.setLineDash([]);
    if (!index) {
      ctx.lineTo(x1, y1); ctx.lineTo(x0, y1); ctx.closePath();
      const gradient = ctx.createLinearGradient(0, y0, 0, y1);
      gradient.addColorStop(0, '#2dd4bf20'); gradient.addColorStop(1, '#2dd4bf00');
      ctx.fillStyle = gradient; ctx.fill();
    }
  });
}

function refreshDiagnostics() {
  diagnostic = sim.readDiagnostics();
  secondDiagnostic = second ? second.readDiagnostics() : null;
  updateReadouts(); drawDetector(); drawProfile();
}

function frame(now) {
  if (!ui.ready || ui.failed) return;
  try {
    if (ui.playing && !document.hidden) {
      const remaining = Math.ceil((END_TIME - sim.t) / sim.dt);
      const count = Math.max(0, Math.min(ui.speed, remaining));
      if (count) { sim.step(count); if (second) second.step(count); }
      if (sim.t >= END_TIME - 1e-8) {
        ui.playing = false; syncControls(); lastDiagnostic = 0;
      }
    }
    if (!lastDiagnostic || now - lastDiagnostic > 650) { refreshDiagnostics(); lastDiagnostic = now; }
    if (!document.hidden) {
      renderer.render(sim, {
        view: ui.view, sliceAxis: ui.sliceAxis, slicePosition: ui.slicePosition,
        exposure: ui.exposure, phase: ui.phase, diagnostics: diagnostic
      });
    }
    $('time').textContent = 't = ' + number(sim.t);
    $('progress').value = Math.min(END_TIME, sim.t);
    $('run-state').textContent = sim.t >= END_TIME - 1e-8 ? 'Körningen är klar' : ui.playing ? 'Vågen utvecklas' : 'Pausad';
    frames++;
    if (now - lastFpsTime >= 1000) {
      fps = Math.round(frames * 1000 / (now - lastFpsTime)); frames = 0; lastFpsTime = now;
      $('grid-info').textContent = sim.n + '³ celler · ' + fps + ' fps';
    }
  } catch (error) { showError(error); return; }
  requestAnimationFrame(frame);
}

function wireControls() {
  $('play').addEventListener('click', () => {
    if (sim.t >= END_TIME - 1e-8) { restart(); ui.playing = true; }
    else ui.playing = !ui.playing;
    syncControls();
  });
  $('restart').addEventListener('click', () => { restart(); ui.playing = true; syncControls(); });
  $('experiment').addEventListener('change', event => { config.experiment = event.target.value; restart(); });
  $('resolution').addEventListener('change', event => { config.n = Number(event.target.value); restart(); });
  document.querySelectorAll('[data-model]').forEach(button => button.addEventListener('click', () => { config.mode = button.dataset.model; restart(); }));
  $('compare').addEventListener('change', event => { ui.comparing = event.target.checked; restart(); });
  for (const key of ['wavelength', 'separation', 'slitWidth', 'slitHeight', 'potentialHeight', 'barrierWidth']) {
    $(key).addEventListener('input', event => {
      config[key] = Number(event.target.value);
      $(key + '-value').textContent = number(config[key], Number.isInteger(config[key]) ? 0 : 1);
      scheduleRestart();
    });
  }
  $('speed').addEventListener('input', event => { ui.speed = Number(event.target.value); $('speed-value').textContent = String(ui.speed); });
  $('phase').addEventListener('change', event => { ui.phase = event.target.checked; });
  $('exposure').addEventListener('input', event => { ui.exposure = Number(event.target.value); });
  document.querySelectorAll('[data-view]').forEach(button => button.addEventListener('click', () => {
    ui.view = button.dataset.view;
    document.querySelectorAll('[data-view]').forEach(other => other.setAttribute('aria-pressed', String(other === button)));
    $('slice-controls').hidden = ui.view !== 'slice';
  }));
  $('slice-axis').addEventListener('change', event => { ui.sliceAxis = event.target.value; });
  $('slice-position').addEventListener('input', event => { ui.slicePosition = Number(event.target.value); });
  document.querySelectorAll('[data-camera]').forEach(button => button.addEventListener('click', () => renderer.setCameraPreset(button.dataset.camera)));
  canvas.addEventListener('keydown', event => {
    if (event.code === 'Space') { event.preventDefault(); $('play').click(); }
    else if (event.key.toLowerCase() === 'r') { event.preventDefault(); renderer.resetCamera(); }
  });
  canvas.addEventListener('webglcontextlost', event => { event.preventDefault(); showError(new Error('Grafikkortets sammanhang avbröts. Ladda om sidan.')); });
  window.addEventListener('resize', () => { if (diagnostic) { drawDetector(); drawProfile(); } });
  document.addEventListener('visibilitychange', () => { lastFpsTime = performance.now(); frames = 0; });
}

try {
  gl = canvas.getContext('webgl2', { alpha: false, antialias: false, depth: false, preserveDrawingBuffer: false, powerPreference: 'high-performance' });
  if (!gl || !gl.getExtension('EXT_color_buffer_float')) throw new Error('WebGL 2 / EXT_color_buffer_float saknas.');
  renderer = new QuantumRenderer(gl, canvas);
  wireControls();
  restart();
  if (!ui.failed) {
    ui.ready = true;
    $('play').disabled = $('restart').disabled = false;
    syncControls();
    // A small inspection interface also supports repeatable numerical browser checks.
    window.__quantumLab = {
      get sim() { return sim; }, get comparison() { return second; }, get renderer() { return renderer; },
      get diagnostics() { return diagnostic; }, get config() { return { ...config }; },
      get paused() { return !ui.playing; },
      pause() { ui.playing = false; syncControls(); },
      step(count = 1) { ui.playing = false; sim.step(count); if (second) second.step(count); refreshDiagnostics(); syncControls(); return diagnostic; },
      reset(overrides = {}) { ui.playing = false; restart(overrides); syncControls(); return diagnostic; }
    };
    requestAnimationFrame(frame);
  }
} catch (error) { showError(error); }
