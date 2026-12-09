/* A small, dependency-free WebGL 2 view of the three-dimensional lattice.
   Simulation and renderer deliberately share a context. Every draw binds its
   own framebuffer, program, vertex array, textures and relevant GL state. */

const VERTEX = `#version 300 es
void main() {
  vec2 p = vec2(float((gl_VertexID << 1) & 2), float(gl_VertexID & 2));
  gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0);
}`;

const FRAGMENT = `#version 300 es
precision highp float;
precision highp int;
precision highp sampler2D;

uniform sampler2D uState;
uniform sampler2D uScreen;
uniform vec2 uResolution;
uniform vec3 uEye, uForward, uRight, uUp;
uniform float uAspect, uScale;
uniform int uOrtho, uN, uTiles, uCompact, uSteps;
uniform int uView, uSliceAxis, uPhase, uExperiment;
uniform float uSlicePosition, uExposure, uMaxDensity, uMaxScreen;
uniform float uSeparation, uSlitWidth, uSlitHeight, uWallThickness;
out vec4 outColor;

const vec3 MINT = vec3(0.176, 0.831, 0.749);
const float FAR = 10000.0;

vec2 intersectBox(vec3 ro, vec3 rd, vec3 lo, vec3 hi) {
  vec3 safe = vec3(rd.x >= 0.0 ? max(rd.x, 0.000001) : min(rd.x, -0.000001),
                   rd.y >= 0.0 ? max(rd.y, 0.000001) : min(rd.y, -0.000001),
                   rd.z >= 0.0 ? max(rd.z, 0.000001) : min(rd.z, -0.000001));
  vec3 a = (lo - ro) / safe, b = (hi - ro) / safe;
  vec3 near = min(a, b), far = max(a, b);
  return vec2(max(near.x, max(near.y, near.z)), min(far.x, min(far.y, far.z)));
}

vec4 cell(ivec3 p) {
  p = clamp(p, ivec3(0), ivec3(uN - 1));
  return texelFetch(uState, ivec2(p.x + (p.z % uTiles) * uN,
                                p.y + (p.z / uTiles) * uN), 0);
}

// For the compact representation, display an eight-cell local average.
// This suppresses the white/black carrier without inventing pointwise phase.
vec3 field(vec3 p) {
  ivec3 q = clamp(ivec3(p * float(uN)), ivec3(0), ivec3(uN - 1));
  if (uCompact == 1) {
    ivec3 b = (q / 2) * 2;
    float sum = 0.0;
    for (int z = 0; z < 2; z++) for (int y = 0; y < 2; y++) for (int x = 0; x < 2; x++) {
      float f = cell(b + ivec3(x, y, z)).r;
      sum += f * f;
    }
    return vec3(sum * 0.125, 0.0, 0.0);
  }
  vec2 f = cell(q).rg;
  return vec3(dot(f, f), f);
}

vec3 fieldColor(vec3 f) {
  float strength = clamp(f.x / uMaxDensity, 0.0, 1.0);
  if (uPhase == 1 && uCompact == 0) {
    float phase = f.x > 1e-30 ? atan(f.z, f.y) : 0.0;
    vec3 wheel = 0.54 + 0.44 * cos(phase + vec3(0.0, 2.0943951, 4.1887902));
    return mix(wheel * 0.70, wheel + vec3(0.12), sqrt(strength));
  }
  return mix(vec3(0.055, 0.43, 0.39), vec3(0.42, 0.99, 0.86), sqrt(strength));
}

void over(inout vec4 c, vec3 rgb, float alpha) {
  float a = clamp(alpha, 0.0, 1.0) * (1.0 - c.a);
  c.rgb += rgb * a;
  c.a += a;
}

float cubeEdge(vec3 p) {
  vec3 d = min(abs(p), abs(1.0 - p));
  float second = min(max(d.x, d.y), min(max(d.x, d.z), max(d.y, d.z)));
  return 1.0 - smoothstep(0.002, 0.006, second);
}

float holeDistance(vec2 yz, float centre) {
  vec2 d = abs(yz - vec2(centre, 0.5)) - vec2(uSlitWidth, uSlitHeight) * 0.5;
  return length(max(d, 0.0)) + min(max(d.x, d.y), 0.0);
}

float openingDistance(vec2 yz) {
  if (uExperiment == 1) return holeDistance(yz, 0.5);
  return min(holeDistance(yz, 0.5 - uSeparation * 0.5),
             holeDistance(yz, 0.5 + uSeparation * 0.5));
}

void wallSurface(inout vec4 c, vec3 p, bool back) {
  if (uExperiment == 3) return;
  if (uExperiment == 2) {
    // A finite potential is translucent so the transmitted packet remains visible.
    float stripe = 1.0 - smoothstep(0.02, 0.06, abs(fract((p.y + p.z) * 12.0) - 0.5));
    over(c, mix(vec3(0.34, 0.22, 0.51), vec3(0.69, 0.46, 0.85), stripe * 0.18), back ? 0.06 : 0.18);
    return;
  }
  float hole = openingDistance(p.yz);
  if (hole < 0.0) return;
  float rim = 1.0 - smoothstep(0.002, 0.012, hole);
  float outer = cubeEdge(p);
  vec3 shade = mix(vec3(0.20, 0.225, 0.26), vec3(0.92, 0.58, 0.26), max(rim, outer * 0.40));
  over(c, shade, back ? 0.18 : mix(0.56, 0.88, rim));
}

void screenSurface(inout vec4 c, vec3 p) {
  ivec2 q = clamp(ivec2(p.yz * float(uN)), ivec2(0), ivec2(uN - 1));
  float raw = texelFetch(uScreen, q, 0).r;
  float heat = pow(clamp(raw / uMaxScreen, 0.0, 1.0), 0.62);
  float border = 1.0 - smoothstep(0.004, 0.009,
    min(min(p.y, 1.0 - p.y), min(p.z, 1.0 - p.z)));
  vec3 color = mix(vec3(0.07, 0.14, 0.17), MINT, heat);
  color = mix(color, vec3(0.80, 1.0, 0.93), max(0.0, heat - 0.70) / 0.30);
  color = mix(color, vec3(0.34, 0.60, 0.59), border);
  over(c, color, max(border * 0.65, 0.055 + heat * 0.84));
}

float component(vec3 p, int axis) {
  return axis == 0 ? p.x : axis == 1 ? p.y : p.z;
}

void sliceSurface(inout vec4 c, vec3 p) {
  vec3 f = field(p);
  float strength = max(f.x / uMaxDensity - 0.002, 0.0);
  float a = 1.0 - exp(-uExposure * strength * 3.2);
  float edge = cubeEdge(p);
  over(c, mix(vec3(0.08, 0.12, 0.16), fieldColor(f), min(a * 1.5, 1.0)),
    max(edge * 0.45, 0.06 + a * 0.91));
}

void main() {
  vec2 uv = gl_FragCoord.xy / uResolution;
  vec2 ndc = uv * 2.0 - 1.0;
  vec3 bg = mix(vec3(0.033, 0.045, 0.064), vec3(0.052, 0.070, 0.095), uv.y);
  vec3 ro = uEye;
  vec3 rd;
  if (uOrtho == 1) {
    ro += (uRight * ndc.x * uAspect + uUp * ndc.y) * uScale;
    rd = uForward;
  } else {
    rd = normalize(uForward + (uRight * ndc.x * uAspect + uUp * ndc.y) * uScale);
  }
  vec2 box = intersectBox(ro, rd, vec3(0.0), vec3(1.0));
  float start = max(box.x, 0.0), finish = box.y;
  if (finish <= start) { outColor = vec4(bg, 1.0); return; }

  float thick = uWallThickness * 0.5;
  vec2 wall = intersectBox(ro, rd, vec3(0.4 - thick, 0.0, 0.0), vec3(0.4 + thick, 1.0, 1.0));
  if (wall.y < max(wall.x, 0.0) || uExperiment == 3) wall = vec2(FAR);
  wall.x = max(wall.x, start);
  vec2 detector = intersectBox(ro, rd, vec3(0.798, 0.0, 0.0), vec3(0.802, 1.0, 1.0));
  float screen = detector.y > max(detector.x, 0.0) ? max(detector.x, start) : FAR;
  float slice = FAR;
  if (uView == 1 && abs(component(rd, uSliceAxis)) > 0.000001) {
    float hit = (uSlicePosition - component(ro, uSliceAxis)) / component(rd, uSliceAxis);
    if (hit >= start && hit <= finish) slice = hit;
  }

  vec4 c = vec4(0.0);
  over(c, vec3(0.32, 0.43, 0.48), cubeEdge(ro + rd * start) * 0.56);
  float ds = (finish - start) / float(uSteps);
  // A fixed subpixel dither avoids visible layers without flickering over time.
  float jitter = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453);
  for (int i = 0; i < 112; i++) {
    if (i >= uSteps || c.a > 0.995) break;
    float t = start + float(i) * ds;
    float end = t + ds + 0.0000001;
    vec3 p = ro + rd * (t + ds * (0.25 + 0.50 * jitter));
    if (uView == 0) {
      vec3 f = field(p);
      float strength = max(f.x / uMaxDensity - 0.0025, 0.0);
      float alpha = 1.0 - exp(-18.0 * uExposure * pow(strength, 0.72) * ds);
      over(c, fieldColor(f), alpha);
    }
    if (wall.x >= t && wall.x < end) wallSurface(c, ro + rd * wall.x, false);
    if (wall.y >= t && wall.y < end) wallSurface(c, ro + rd * wall.y, true);
    if (screen >= t && screen < end) screenSurface(c, ro + rd * screen);
    if (slice >= t && slice < end) sliceSurface(c, ro + rd * slice);
  }
  vec3 exitPoint = ro + rd * finish;
  over(c, vec3(0.27, 0.37, 0.42), cubeEdge(exitPoint) * 0.32);
  outColor = vec4(c.rgb + (1.0 - c.a) * bg, 1.0);
}`;

const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
const norm = v => {
  const length = Math.hypot(...v) || 1;
  return v.map(x => x / length);
};
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];

function makeProgram(gl) {
  const program = gl.createProgram();
  const shaders = [];
  try {
    for (const [type, source] of [[gl.VERTEX_SHADER, VERTEX], [gl.FRAGMENT_SHADER, FRAGMENT]]) {
      const shader = gl.createShader(type);
      shaders.push(shader);
      gl.shaderSource(shader, source);
      gl.compileShader(shader);
      if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(shader) || 'Kunde inte kompilera 3D-vyn.');
      gl.attachShader(program, shader);
    }
    gl.linkProgram(program);
    if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(program) || 'Kunde inte starta 3D-vyn.');
    return program;
  } catch (error) {
    gl.deleteProgram(program);
    throw error;
  } finally {
    for (const shader of shaders) gl.deleteShader(shader);
  }
}

export class QuantumRenderer {
  constructor(gl, canvas) {
    this.gl = gl;
    this.canvas = canvas;
    this.program = makeProgram(gl);
    this.vao = gl.createVertexArray();
    this.uniforms = {};
    const count = gl.getProgramParameter(this.program, gl.ACTIVE_UNIFORMS);
    for (let i = 0; i < count; i++) {
      const name = gl.getActiveUniform(this.program, i).name;
      this.uniforms[name] = gl.getUniformLocation(this.program, name);
    }
    this._listeners = [];
    this._pointers = new Map();
    this._previousTouchAction = canvas.style.touchAction;
    canvas.style.touchAction = 'none';
    this.resetCamera();
    this._installControls();
  }

  resetCamera() {
    this.yaw = 0.65;
    this.pitch = 0.34;
    this.radius = 2.65;
    this.orthographic = false;
    this.onChange?.();
  }

  setCameraPreset(preset) {
    if (preset === 'top') {
      // The x/y section, seen from +z: propagation reads left to right.
      this.yaw = 0;
      this.pitch = Math.PI / 2;
      this.radius = 2.30;
      this.orthographic = true;
    } else if (preset === 'front') {
      // Look straight at the detector's y/z plane from +x.
      this.yaw = Math.PI / 2;
      this.pitch = 0;
      this.radius = 2.30;
      this.orthographic = true;
    } else {
      this.resetCamera();
      return;
    }
    this.onChange?.();
  }

  _listen(type, fn, options) {
    this.canvas.addEventListener(type, fn, options);
    this._listeners.push([type, fn, options]);
  }

  _installControls() {
    const distance = () => {
      const p = [...this._pointers.values()];
      return p.length >= 2 ? Math.hypot(p[0].x - p[1].x, p[0].y - p[1].y) : 0;
    };
    this._listen('pointerdown', event => {
      if (event.button !== 0 && event.pointerType === 'mouse') return;
      event.preventDefault();
      this.canvas.setPointerCapture?.(event.pointerId);
      this._pointers.set(event.pointerId, { x: event.clientX, y: event.clientY });
      this._pinch = distance();
      this.canvas.style.cursor = 'grabbing';
    });
    this._listen('pointermove', event => {
      const old = this._pointers.get(event.pointerId);
      if (!old) return;
      const next = { x: event.clientX, y: event.clientY };
      this._pointers.set(event.pointerId, next);
      if (this._pointers.size >= 2) {
        const now = distance();
        if (now > 0 && this._pinch > 0) this.radius = clamp(this.radius * this._pinch / now, 1.25, 5.5);
        this._pinch = now;
      } else {
        this.yaw -= (next.x - old.x) * 0.007;
        this.pitch = clamp(this.pitch + (next.y - old.y) * 0.007, -1.35, 1.35);
      }
      this.onChange?.();
    });
    const release = event => {
      this._pointers.delete(event.pointerId);
      this._pinch = distance();
      this.canvas.style.cursor = this._pointers.size ? 'grabbing' : 'grab';
    };
    this._listen('pointerup', release);
    this._listen('pointercancel', release);
    this._listen('lostpointercapture', release);
    this._listen('wheel', event => {
      event.preventDefault();
      this.radius = clamp(this.radius * Math.exp(clamp(event.deltaY, -150, 150) * 0.0016), 1.25, 5.5);
      this.onChange?.();
    }, { passive: false });
    this._listen('dblclick', () => this.resetCamera());
    this.canvas.style.cursor = 'grab';
  }

  render(sim, options = {}) {
    if (!this.program || !sim?.texture || !sim?.detectorTexture || this.gl.isContextLost()) return;
    const gl = this.gl, u = this.uniforms;
    const rect = this.canvas.getBoundingClientRect();
    const cssWidth = Math.max(1, rect.width || this.canvas.width);
    const cssHeight = Math.max(1, rect.height || this.canvas.height);
    // Bound fill cost, especially while the simulation runs its own GPU passes.
    const ratio = Math.min(1.5, globalThis.devicePixelRatio || 1, Math.sqrt(650000 / (cssWidth * cssHeight)));
    const width = Math.max(2, Math.round(cssWidth * ratio));
    const height = Math.max(2, Math.round(cssHeight * ratio));
    if (this.canvas.width !== width || this.canvas.height !== height) {
      this.canvas.width = width;
      this.canvas.height = height;
    }
    const aspect = width / height;
    const cameraRadius = this.radius * Math.max(1, 1 / aspect);
    // z is physical height, so slit height and the detector's upright axis agree.
    const offset = [Math.sin(this.yaw) * Math.cos(this.pitch), -Math.cos(this.yaw) * Math.cos(this.pitch), Math.sin(this.pitch)];
    const eye = offset.map(x => 0.5 + x * cameraRadius);
    const forward = offset.map(x => -x);
    const worldUp = Math.abs(offset[2]) > 0.99 ? [0, 1, 0] : [0, 0, 1];
    const right = norm(cross(forward, worldUp));
    const up = norm(cross(right, forward));
    const config = sim.config || {};
    const diagnostics = options.diagnostics || {};
    const compact = sim.mode === 'compact';
    const experiment = config.experiment === 'single' ? 1 : config.experiment === 'tunnel' ? 2 : config.experiment === 'free' ? 3 : 0;
    const numeric = (value, fallback) => Number.isFinite(Number(value)) ? Number(value) : fallback;

    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.drawBuffers([gl.BACK]);
    gl.viewport(0, 0, width, height);
    gl.disable(gl.DEPTH_TEST);
    gl.disable(gl.BLEND);
    gl.disable(gl.CULL_FACE);
    gl.disable(gl.SCISSOR_TEST);
    gl.disable(gl.RASTERIZER_DISCARD);
    gl.colorMask(true, true, true, true);
    gl.useProgram(this.program);
    gl.bindVertexArray(this.vao);
    gl.activeTexture(gl.TEXTURE0);
    gl.bindSampler(0, null);
    gl.bindTexture(gl.TEXTURE_2D, sim.texture);
    gl.uniform1i(u.uState, 0);
    gl.activeTexture(gl.TEXTURE1);
    gl.bindSampler(1, null);
    gl.bindTexture(gl.TEXTURE_2D, sim.detectorTexture);
    gl.uniform1i(u.uScreen, 1);
    gl.uniform2f(u.uResolution, width, height);
    gl.uniform3fv(u.uEye, eye);
    gl.uniform3fv(u.uForward, forward);
    gl.uniform3fv(u.uRight, right);
    gl.uniform3fv(u.uUp, up);
    gl.uniform1f(u.uAspect, aspect);
    gl.uniform1f(u.uScale, this.orthographic ? cameraRadius * 0.30 : Math.tan(36 * Math.PI / 360));
    gl.uniform1i(u.uOrtho, this.orthographic ? 1 : 0);
    gl.uniform1i(u.uN, sim.n);
    gl.uniform1i(u.uTiles, sim.tiles);
    gl.uniform1i(u.uCompact, compact ? 1 : 0);
    gl.uniform1i(u.uSteps, Math.min(96, Math.max(72, Math.round(sim.n * 0.75))));
    gl.uniform1i(u.uView, options.view === 'slice' ? 1 : 0);
    gl.uniform1i(u.uSliceAxis, options.sliceAxis === 'x' ? 0 : options.sliceAxis === 'y' ? 1 : 2);
    gl.uniform1f(u.uSlicePosition, clamp(numeric(options.slicePosition, 0.5), 0.001, 0.999));
    gl.uniform1i(u.uPhase, options.phase && !compact ? 1 : 0);
    gl.uniform1i(u.uExperiment, experiment);
    gl.uniform1f(u.uExposure, clamp(numeric(options.exposure, 1), 0.05, 12));
    gl.uniform1f(u.uMaxDensity, Math.max(numeric(diagnostics.maxDensity, 0.001), 1e-15));
    gl.uniform1f(u.uMaxScreen, Math.max(numeric(diagnostics.maxScreen ?? diagnostics.maxDetector, 0.0001), 1e-15));
    gl.uniform1f(u.uSeparation, numeric(config.separation, 14) / 64);
    gl.uniform1f(u.uSlitWidth, numeric(config.slitWidth, 4) / 64);
    gl.uniform1f(u.uSlitHeight, numeric(config.slitHeight, 20) / 64);
    const wallThickness = experiment === 2 ? Math.max(numeric(sim.h, 1), numeric(config.barrierWidth, 2)) : Math.max(numeric(sim.h, 1), 1.5);
    gl.uniform1f(u.uWallThickness, wallThickness / 64);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }

  dispose() {
    for (const [type, fn, options] of this._listeners) this.canvas.removeEventListener(type, fn, options);
    this._listeners = [];
    this._pointers.clear();
    this.canvas.style.touchAction = this._previousTouchAction;
    this.canvas.style.cursor = '';
    if (this.program) this.gl.deleteProgram(this.program);
    if (this.vao) this.gl.deleteVertexArray(this.vao);
    this.program = null;
    this.vao = null;
  }
}
