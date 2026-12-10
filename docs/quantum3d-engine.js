/** WebGL2 evolution of a single-particle cubic lattice. */
import { DEFAULT_CONFIG, makeInitialData, makeBondSequence } from './quantum3d-model.js';
export { DEFAULT_CONFIG } from './quantum3d-model.js';

const VERTEX = `#version 300 es
void main() {
  vec2 p = vec2(float((gl_VertexID << 1) & 2), float(gl_VertexID & 2));
  gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0);
}`;

const COMMON = `
precision highp float;
precision highp int;
uniform highp sampler2D uState;
uniform highp sampler2D uGeometry;
uniform int uN;
uniform int uTiles;
uniform int uCompact;
layout(location = 0) out vec4 result;
ivec3 positionFromAtlas(ivec2 uv) {
  return ivec3(uv.x % uN, uv.y % uN, (uv.y / uN) * uTiles + uv.x / uN);
}
ivec2 atlas(ivec3 p) {
  return ivec2(p.x + (p.z % uTiles) * uN, p.y + (p.z / uTiles) * uN);
}
`;

const BOND = `#version 300 es
${COMMON}
uniform int uAxis;
uniform int uParity;
uniform float uCos;
uniform float uSin;
void main() {
  ivec2 uv = ivec2(gl_FragCoord.xy);
  ivec3 p = positionFromAtlas(uv);
  if (p.z >= uN) { result = vec4(0.0); return; }
  vec4 value = texelFetch(uState, uv, 0);
  if (texelFetch(uGeometry, uv, 0).r < 0.5) {
    result = vec4(0.0, 0.0, value.ba); return;
  }
  ivec3 neighbour = p;
  neighbour[uAxis] += ((p[uAxis] & 1) == uParity) ? 1 : -1;
  if (neighbour[uAxis] < 0 || neighbour[uAxis] >= uN) { result = value; return; }
  ivec2 neighbourUV = atlas(neighbour);
  if (texelFetch(uGeometry, neighbourUV, 0).r < 0.5) { result = value; return; }
  vec2 other = texelFetch(uState, neighbourUV, 0).rg;
  vec2 next;
  if (uCompact == 1) {
    float orientation = ((p.x + p.y + p.z) & 1) == 0 ? -1.0 : 1.0;
    next = vec2(uCos * value.r + orientation * uSin * other.r, 0.0);
  } else {
    next = uCos * value.rg + uSin * vec2(-other.y, other.x);
  }
  result = vec4(next, value.ba);
}`;

const LOCAL = `#version 300 es
${COMMON}
uniform float uDuration;
void main() {
  ivec2 uv = ivec2(gl_FragCoord.xy);
  ivec3 p = positionFromAtlas(uv);
  if (p.z >= uN) { result = vec4(0.0); return; }
  vec4 value = texelFetch(uState, uv, 0);
  vec4 geometry = texelFetch(uGeometry, uv, 0);
  if (geometry.r < 0.5) { result = vec4(0.0, 0.0, value.ba); return; }
  vec2 amplitude = value.rg;
  if (uCompact == 1) {
    amplitude.y = 0.0;
  } else if (geometry.g != 0.0) {
    float phase = geometry.g * uDuration;
    amplitude = cos(phase) * amplitude + sin(phase) * vec2(amplitude.y, -amplitude.x);
  }
  float gamma = geometry.b + geometry.a;
  vec2 lost = value.ba;
  if (gamma > 0.0) {
    float before = dot(amplitude, amplitude);
    amplitude *= exp(-gamma * uDuration);
    float loss = max(0.0, before - dot(amplitude, amplitude));
    lost += loss * geometry.ba / gamma;
  }
  result = vec4(amplitude, lost);
}`;

const REDUCE = `#version 300 es
${COMMON}
void main() {
  ivec2 yz = ivec2(gl_FragCoord.xy);
  float detected = 0.0;
  float surviving = 0.0;
  float escaped = 0.0;
  float maximum = 0.0;
  for (int x = 0; x < 128; x++) {
    if (x >= uN) break;
    vec4 value = texelFetch(uState, atlas(ivec3(x, yz.x, yz.y)), 0);
    float density = dot(value.rg, value.rg);
    detected += value.b;
    surviving += density;
    escaped += value.a;
    maximum = max(maximum, density);
  }
  result = vec4(detected, surviving, escaped, maximum);
}`;

function compileProgram(gl, fragmentSource, label) {
  const shaders = [];
  let program = null;
  try {
    for (const [type, source] of [[gl.VERTEX_SHADER, VERTEX], [gl.FRAGMENT_SHADER, fragmentSource]]) {
      const shader = gl.createShader(type);
      if (!shader) throw new Error('Could not allocate a WebGL shader.');
      shaders.push(shader);
      gl.shaderSource(shader, source);
      gl.compileShader(shader);
      if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw new Error(`${label}: ${gl.getShaderInfoLog(shader) || 'shader compilation failed'}`);
    }
    program = gl.createProgram();
    if (!program) throw new Error('Could not allocate a WebGL program.');
    for (const shader of shaders) gl.attachShader(program, shader);
    gl.linkProgram(program);
    if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error(`${label}: ${gl.getProgramInfoLog(program) || 'shader linking failed'}`);
    const uniforms = {};
    for (const name of ['uState', 'uGeometry', 'uN', 'uTiles', 'uCompact', 'uAxis', 'uParity', 'uCos', 'uSin', 'uDuration']) uniforms[name] = gl.getUniformLocation(program, name);
    return { program, uniforms };
  } catch (error) {
    if (program) gl.deleteProgram(program);
    throw error;
  } finally {
    for (const shader of shaders) gl.deleteShader(shader);
  }
}

function makeTexture(gl, width, height, data = null) {
  const texture = gl.createTexture();
  if (!texture) throw new Error('Could not allocate a WebGL texture.');
  gl.bindTexture(gl.TEXTURE_2D, texture);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.bindBuffer(gl.PIXEL_UNPACK_BUFFER, null);
  gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, width, height, 0, gl.RGBA, gl.FLOAT, data);
  return texture;
}

function makeFramebuffer(gl, texture) {
  const framebuffer = gl.createFramebuffer();
  if (!framebuffer) throw new Error('Could not allocate a WebGL framebuffer.');
  gl.bindFramebuffer(gl.FRAMEBUFFER, framebuffer);
  gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, texture, 0);
  if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE) {
    gl.deleteFramebuffer(framebuffer);
    throw new Error('This device cannot render to RGBA32F textures.');
  }
  return framebuffer;
}

export class QuantumSimulation {
  constructor(gl, config = {}) {
    if (!gl || typeof gl.createVertexArray !== 'function') throw new Error('A WebGL2 context is required.');
    if (!gl.getExtension('EXT_color_buffer_float')) throw new Error('This device needs WebGL2 with EXT_color_buffer_float to run the simulation.');
    this.gl = gl;
    this._programs = [];
    this._textures = [];
    this._framebuffers = [];
    this._vao = gl.createVertexArray();
    this._disposed = false;
    this._sequence = makeBondSequence();
    try {
      this._bond = compileProgram(gl, BOND, 'Bond rotation');
      this._programs.push(this._bond.program);
      this._local = compileProgram(gl, LOCAL, 'Potential and absorbers');
      this._programs.push(this._local.program);
      this._reduce = compileProgram(gl, REDUCE, 'Detector reduction');
      this._programs.push(this._reduce.program);
      this.reset(config);
    } catch (error) {
      this.dispose();
      throw error;
    }
  }

  get texture() { return this._stateTextures[this._current]; }

  reset(config = {}) {
    if (this._disposed) throw new Error('This simulation has been disposed.');
    const gl = this.gl;
    const initial = makeInitialData({ ...DEFAULT_CONFIG, ...config });
    if (Math.max(initial.width, initial.height) > gl.getParameter(gl.MAX_TEXTURE_SIZE)) throw new Error('The requested grid exceeds this device’s texture size limit.');
    this._releaseFields();
    this.config = initial.config;
    this.n = initial.n;
    this.h = initial.h;
    this.tiles = initial.tiles;
    this.atlasWidth = initial.width;
    this.atlasHeight = initial.height;
    this.mode = this.config.mode;
    this.dt = this.config.dt ?? 0.12 * this.h * this.h;
    this.t = 0;
    this._current = 0;
    this._stateTextures = [];
    this._stateFramebuffers = [];
    gl.activeTexture(gl.TEXTURE0);

    for (let i = 0; i < 2; i++) {
      const texture = makeTexture(gl, this.atlasWidth, this.atlasHeight, initial.stateAtlas);
      this._textures.push(texture);
      this._stateTextures.push(texture);
      const framebuffer = makeFramebuffer(gl, texture);
      this._framebuffers.push(framebuffer);
      this._stateFramebuffers.push(framebuffer);
    }
    this._geometryTexture = makeTexture(gl, this.atlasWidth, this.atlasHeight, initial.geometryAtlas);
    this._textures.push(this._geometryTexture);
    this.detectorTexture = makeTexture(gl, this.n, this.n);
    this._textures.push(this.detectorTexture);
    this._detectorFramebuffer = makeFramebuffer(gl, this.detectorTexture);
    this._framebuffers.push(this._detectorFramebuffer);
    this._readback = new Float32Array(4 * this.n * this.n);
    this._diagnosticsDirty = true;
    // Populate the small detector texture immediately for the first render.
    this.readDiagnostics();
    return this;
  }

  _prepare(program, framebuffer, width, height) {
    const gl = this.gl;
    gl.bindFramebuffer(gl.FRAMEBUFFER, framebuffer);
    gl.viewport(0, 0, width, height);
    gl.disable(gl.BLEND);
    gl.disable(gl.DEPTH_TEST);
    gl.disable(gl.CULL_FACE);
    gl.disable(gl.SCISSOR_TEST);
    gl.disable(gl.STENCIL_TEST);
    gl.disable(gl.DITHER);
    gl.disable(gl.RASTERIZER_DISCARD);
    gl.colorMask(true, true, true, true);
    gl.bindVertexArray(this._vao);
    gl.useProgram(program.program);
    gl.activeTexture(gl.TEXTURE0);
    gl.bindSampler(0, null);
    gl.bindTexture(gl.TEXTURE_2D, this.texture);
    gl.activeTexture(gl.TEXTURE1);
    gl.bindSampler(1, null);
    gl.bindTexture(gl.TEXTURE_2D, this._geometryTexture);
    const u = program.uniforms;
    gl.uniform1i(u.uState, 0);
    gl.uniform1i(u.uGeometry, 1);
    gl.uniform1i(u.uN, this.n);
    gl.uniform1i(u.uTiles, this.tiles);
    gl.uniform1i(u.uCompact, this.mode === 'compact' ? 1 : 0);
  }

  _localPass(duration) {
    const gl = this.gl;
    const next = 1 - this._current;
    this._prepare(this._local, this._stateFramebuffers[next], this.atlasWidth, this.atlasHeight);
    gl.uniform1f(this._local.uniforms.uDuration, duration);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    this._current = next;
  }

  _bondPass(axis, parity, fraction) {
    const gl = this.gl;
    const next = 1 - this._current;
    this._prepare(this._bond, this._stateFramebuffers[next], this.atlasWidth, this.atlasHeight);
    const theta = this.dt * fraction / (this.h * this.h);
    const u = this._bond.uniforms;
    gl.uniform1i(u.uAxis, axis);
    gl.uniform1i(u.uParity, parity);
    gl.uniform1f(u.uCos, Math.cos(theta));
    gl.uniform1f(u.uSin, Math.sin(theta));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    this._current = next;
  }

  step(count = 1) {
    if (this._disposed) throw new Error('This simulation has been disposed.');
    count = Math.max(0, Math.min(10000, Math.floor(Number(count) || 0)));
    for (let i = 0; i < count; i++) {
      this._localPass(this.dt / 2);
      for (const group of this._sequence) this._bondPass(group.axis, group.parity, group.fraction);
      this._localPass(this.dt / 2);
      this.t += this.dt;
    }
    if (count) this._diagnosticsDirty = true;
    return this;
  }

  readDiagnostics() {
    if (this._disposed) throw new Error('This simulation has been disposed.');
    if (!this._diagnosticsDirty && this._lastDiagnostics) return this._lastDiagnostics;
    const gl = this.gl;
    this._prepare(this._reduce, this._detectorFramebuffer, this.n, this.n);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.bindBuffer(gl.PIXEL_PACK_BUFFER, null);
    gl.pixelStorei(gl.PACK_ALIGNMENT, 1);
    gl.readPixels(0, 0, this.n, this.n, gl.RGBA, gl.FLOAT, this._readback);
    const screen = new Float32Array(this.n * this.n);
    const profile = new Float32Array(this.n);
    let norm = 0, detected = 0, escaped = 0, maxDensity = 0, maxScreen = 0;
    for (let z = 0; z < this.n; z++) for (let y = 0; y < this.n; y++) {
      const i = y + this.n * z;
      const j = 4 * i;
      const d = this._readback[j];
      screen[i] = d;
      profile[y] += d;
      detected += d;
      norm += this._readback[j + 1];
      escaped += this._readback[j + 2];
      maxDensity = Math.max(maxDensity, this._readback[j + 3]);
      maxScreen = Math.max(maxScreen, d);
    }
    const total = norm + detected + escaped;
    this._lastDiagnostics = { norm, detected, escaped, total, balanceError: total - 1, screen, profile, maxDensity, maxScreen, t: this.t };
    this._diagnosticsDirty = false;
    return this._lastDiagnostics;
  }

  /** One-shot full-volume density comparison, conditional on surviving mass.
   * Read one z tile at a time: only two n*n RGBA scratch arrays are allocated.
   * This can stall the GPU, so the UI requests it explicitly while paused.
   * It compares the physical densities of the two states as displayed, not a
   * mirror reconstruction and not equality of their complex amplitudes.
   */
  compareDensity(other) {
    if (this._disposed || other?._disposed) throw new Error('Cannot compare a disposed simulation.');
    if (!other || this.gl !== other.gl || this.n !== other.n || Math.abs(this.t - other.t) > 1e-8) throw new Error('Density comparison needs the same context, grid and time.');
    const first = this.readDiagnostics(), second = other.readDiagnostics();
    if (Math.min(first.norm, second.norm) <= 1e-12) return { densityTV: null, t: this.t };
    const gl = this.gl, n = this.n;
    const a = new Float32Array(4 * n * n), b = new Float32Array(a.length);
    gl.bindBuffer(gl.PIXEL_PACK_BUFFER, null);
    gl.pixelStorei(gl.PACK_ALIGNMENT, 1);
    let tv = 0;
    for (let z = 0; z < n; z++) {
      gl.bindFramebuffer(gl.FRAMEBUFFER, this._stateFramebuffers[this._current]);
      gl.readPixels((z % this.tiles) * n, Math.floor(z / this.tiles) * n, n, n, gl.RGBA, gl.FLOAT, a);
      gl.bindFramebuffer(gl.FRAMEBUFFER, other._stateFramebuffers[other._current]);
      gl.readPixels((z % other.tiles) * n, Math.floor(z / other.tiles) * n, n, n, gl.RGBA, gl.FLOAT, b);
      for (let i = 0; i < a.length; i += 4) {
        const p = (a[i] ** 2 + a[i + 1] ** 2) / first.norm;
        const q = (b[i] ** 2 + b[i + 1] ** 2) / second.norm;
        tv += Math.abs(p - q) / 2;
      }
    }
    return { densityTV: tv, t: this.t, remaining: [first.norm, second.norm] };
  }

  _releaseFields() {
    const gl = this.gl;
    for (const framebuffer of this._framebuffers) gl.deleteFramebuffer(framebuffer);
    for (const texture of this._textures) gl.deleteTexture(texture);
    this._framebuffers = [];
    this._textures = [];
    this._lastDiagnostics = null;
  }

  dispose() {
    if (this._disposed) return;
    this._releaseFields();
    for (const program of this._programs) this.gl.deleteProgram(program);
    if (this._vao) this.gl.deleteVertexArray(this._vao);
    this._programs = [];
    this._disposed = true;
  }
}
