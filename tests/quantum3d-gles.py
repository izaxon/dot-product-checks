#!/usr/bin/env python3
"""Run the actual app shaders in headless GLES3, without browser automation.

Requires system EGL/GLES libraries, numpy, Pillow and Node. This checks shader
compilation and numerical output, not browser DOM, WebGL validation or controls.
Run: python tests/quantum3d-gles.py [--image /tmp/quantum3d.png]
"""
import argparse
import ctypes as C
import ctypes.util
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys

import numpy as np

os.environ.setdefault('EGL_PLATFORM', 'surfaceless')
ROOT = Path(__file__).resolve().parents[1]
U, I, F, P = C.c_uint, C.c_int, C.c_float, C.c_void_p


def bind(lib, name, result, *args):
    function = getattr(lib, name)
    function.restype = result
    function.argtypes = list(args)
    return function


class GLES:
    def __init__(self):
        self.egl = C.CDLL(ctypes.util.find_library('EGL'))
        self.gl = C.CDLL(ctypes.util.find_library('GLESv2'))
        e = self.egl
        bind(e, 'eglGetDisplay', P, P)
        bind(e, 'eglInitialize', U, P, C.POINTER(I), C.POINTER(I))
        bind(e, 'eglBindAPI', U, U)
        bind(e, 'eglChooseConfig', U, P, C.POINTER(I), C.POINTER(P), I, C.POINTER(I))
        bind(e, 'eglCreateContext', P, P, P, P, C.POINTER(I))
        bind(e, 'eglCreatePbufferSurface', P, P, P, C.POINTER(I))
        bind(e, 'eglMakeCurrent', U, P, P, P, P)
        bind(e, 'eglGetError', U)
        self.display = e.eglGetDisplay(None)
        major, minor = I(), I()
        if not e.eglInitialize(self.display, C.byref(major), C.byref(minor)):
            raise RuntimeError(f'EGL initialization failed: {e.eglGetError():x}')
        if not e.eglBindAPI(0x30A0):
            raise RuntimeError('Cannot bind the OpenGL ES API')
        attributes = (I * 13)(0x3033, 1, 0x3040, 0x40, 0x3024, 8, 0x3023, 8, 0x3022, 8, 0x3021, 8, 0x3038)
        config, count = P(), I()
        if not e.eglChooseConfig(self.display, attributes, C.byref(config), 1, C.byref(count)) or not count.value:
            raise RuntimeError('No EGL GLES3 pbuffer configuration')
        self.context = e.eglCreateContext(self.display, config, None, (I * 3)(0x3098, 3, 0x3038))
        self.surface = e.eglCreatePbufferSurface(self.display, config, (I * 5)(0x3057, 400, 0x3056, 320, 0x3038))
        if not self.context or not self.surface or not e.eglMakeCurrent(self.display, self.surface, self.surface, self.context):
            raise RuntimeError(f'Cannot create/make current GLES3 context: {e.eglGetError():x}')
        declarations = {
            'glGetString': (C.c_char_p, U), 'glGetError': (U,),
            'glCreateShader': (U, U), 'glShaderSource': (None, U, I, C.POINTER(C.c_char_p), C.POINTER(I)),
            'glCompileShader': (None, U), 'glGetShaderiv': (None, U, U, C.POINTER(I)),
            'glGetShaderInfoLog': (None, U, I, C.POINTER(I), P),
            'glCreateProgram': (U,), 'glAttachShader': (None, U, U), 'glLinkProgram': (None, U),
            'glGetProgramiv': (None, U, U, C.POINTER(I)), 'glGetProgramInfoLog': (None, U, I, C.POINTER(I), P),
            'glDeleteShader': (None, U), 'glUseProgram': (None, U),
            'glGenTextures': (None, I, C.POINTER(U)), 'glBindTexture': (None, U, U),
            'glTexParameteri': (None, U, U, I), 'glTexImage2D': (None, U, I, I, I, I, I, U, U, P),
            'glActiveTexture': (None, U), 'glGenFramebuffers': (None, I, C.POINTER(U)),
            'glBindFramebuffer': (None, U, U), 'glFramebufferTexture2D': (None, U, U, U, U, I),
            'glCheckFramebufferStatus': (U, U), 'glGenVertexArrays': (None, I, C.POINTER(U)),
            'glBindVertexArray': (None, U), 'glViewport': (None, I, I, I, I),
            'glDisable': (None, U), 'glDrawArrays': (None, U, I, I),
            'glGetUniformLocation': (I, U, C.c_char_p), 'glUniform1i': (None, I, I),
            'glUniform1f': (None, I, F), 'glUniform2f': (None, I, F, F), 'glUniform3f': (None, I, F, F, F),
            'glReadPixels': (None, I, I, I, I, U, U, P), 'glFinish': (None,),
            'glDeleteTextures': (None, I, C.POINTER(U)), 'glDeleteFramebuffers': (None, I, C.POINTER(U)),
        }
        for name, signature in declarations.items():
            bind(self.gl, name, *signature)
        self.vao = U()
        self.gl.glGenVertexArrays(1, C.byref(self.vao))
        self.gl.glBindVertexArray(self.vao)
        print('BACKEND', json.dumps({name: self.gl.glGetString(enum).decode() for name, enum in [('vendor', 0x1F00), ('renderer', 0x1F01), ('version', 0x1F02), ('glsl', 0x8B8C)]}))

    def error(self, label):
        error = self.gl.glGetError()
        if error:
            raise RuntimeError(f'{label}: GL error 0x{error:x}')

    def program(self, vertex, fragment, name):
        g = self.gl
        program = g.glCreateProgram()
        for kind, source in [(0x8B31, vertex), (0x8B30, fragment)]:
            shader = g.glCreateShader(kind)
            encoded = C.c_char_p(source.encode())
            g.glShaderSource(shader, 1, C.byref(encoded), None)
            g.glCompileShader(shader)
            status = I()
            g.glGetShaderiv(shader, 0x8B81, C.byref(status))
            if not status.value:
                log = C.create_string_buffer(16384)
                g.glGetShaderInfoLog(shader, len(log), None, log)
                raise RuntimeError(f'{name} shader: {log.value.decode()}')
            g.glAttachShader(program, shader)
            g.glDeleteShader(shader)
        g.glLinkProgram(program)
        status = I()
        g.glGetProgramiv(program, 0x8B82, C.byref(status))
        if not status.value:
            log = C.create_string_buffer(16384)
            g.glGetProgramInfoLog(program, len(log), None, log)
            raise RuntimeError(f'{name} link: {log.value.decode()}')
        self.error(name)
        print('PASS shader compilation:', name)
        return program

    def uniform(self, program, name, *values, integer=False):
        location = self.gl.glGetUniformLocation(program, name.encode())
        if integer:
            self.gl.glUniform1i(location, int(values[0]))
        else:
            getattr(self.gl, f'glUniform{len(values)}f')(location, *values)

    def texture(self, width, height, array=None):
        g = self.gl
        texture = U()
        g.glGenTextures(1, C.byref(texture))
        g.glBindTexture(0x0DE1, texture)
        for key, value in [(0x2801, 0x2600), (0x2800, 0x2600), (0x2802, 0x812F), (0x2803, 0x812F)]:
            g.glTexParameteri(0x0DE1, key, value)
        data = np.asarray(array, dtype=np.float32) if array is not None else None
        g.glTexImage2D(0x0DE1, 0, 0x8814, width, height, 0, 0x1908, 0x1406, data.ctypes.data if data is not None else None)
        self.error('RGBA32F texture')
        return texture.value

    def framebuffer(self, texture):
        framebuffer = U()
        self.gl.glGenFramebuffers(1, C.byref(framebuffer))
        self.gl.glBindFramebuffer(0x8D40, framebuffer)
        self.gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0x0DE1, texture, 0)
        if self.gl.glCheckFramebufferStatus(0x8D40) != 0x8CD5:
            raise RuntimeError('RGBA32F framebuffer incomplete')
        return framebuffer.value

    def read(self, framebuffer, width, height):
        data = np.zeros((height, width, 4), dtype=np.float32)
        self.gl.glBindFramebuffer(0x8D40, framebuffer)
        self.gl.glReadPixels(0, 0, width, height, 0x1908, 0x1406, data.ctypes.data)
        self.error('float readback')
        return data


def shaders(path):
    source = path.read_text()
    constants = dict(re.findall(r'const\s+(\w+)\s*=\s*`([\s\S]*?)`;', source))
    return {name: text.replace('${COMMON}', constants.get('COMMON', '')) for name, text in constants.items()}


def model_data(config, steps):
    source = """
      import {makeInitialData,stepReference} from './docs/quantum3d-model.js';
      const {config,steps}=JSON.parse(process.argv[1]);
      const m=makeInitialData(config),dt=m.config.dt??0.12*m.h*m.h;
      stepReference(m.state,m.geometry,dt,m.config.mode,steps);
      console.log(JSON.stringify({n:m.n,h:m.h,tiles:m.tiles,width:m.width,height:m.height,dt,config:m.config,
        initial:Array.from(m.stateAtlas),geometry:Array.from(m.geometryAtlas),reference:Array.from(m.state)}));
    """
    return json.loads(subprocess.check_output(['node', '--input-type=module', '-e', source, json.dumps({'config': config, 'steps': steps})], cwd=ROOT, text=True))


class Simulation:
    def __init__(self, gpu, programs, data):
        self.gpu, self.programs, self.data = gpu, programs, data
        self.n, self.w, self.h = data['n'], data['width'], data['height']
        self.textures = [gpu.texture(self.w, self.h, data['initial']) for _ in range(2)]
        self.fbos = [gpu.framebuffer(t) for t in self.textures]
        self.geometry = gpu.texture(self.w, self.h, data['geometry'])
        self.screen = gpu.texture(self.n, self.n)
        self.screen_fbo = gpu.framebuffer(self.screen)
        self.current = 0

    def prepare(self, program, framebuffer, width, height):
        g = self.gpu.gl
        g.glBindFramebuffer(0x8D40, framebuffer)
        g.glViewport(0, 0, width, height)
        g.glBindVertexArray(self.gpu.vao)
        for cap in [0x0BE2, 0x0B71, 0x0B44, 0x0C11, 0x0BD0]:
            g.glDisable(cap)
        g.glUseProgram(program)
        g.glActiveTexture(0x84C0)
        g.glBindTexture(0x0DE1, self.textures[self.current])
        g.glActiveTexture(0x84C1)
        g.glBindTexture(0x0DE1, self.geometry)
        for name, value in [('uState', 0), ('uGeometry', 1), ('uN', self.n), ('uTiles', self.data['tiles']), ('uCompact', int(self.data['config']['mode'] == 'compact'))]:
            self.gpu.uniform(program, name, value, integer=True)

    def step(self, count):
        groups = [(axis, parity) for axis in range(3) for parity in range(2)]
        sequence = [(a, b, .5) for a, b in groups[:-1]] + [(2, 1, 1)] + [(a, b, .5) for a, b in groups[-2::-1]]
        dt = self.data['dt']
        for _ in range(count):
            for kind, group in [('LOCAL', None)] + [('BOND', x) for x in sequence] + [('LOCAL', None)]:
                program = self.programs[kind]
                destination = 1 - self.current
                self.prepare(program, self.fbos[destination], self.w, self.h)
                if group is None:
                    self.gpu.uniform(program, 'uDuration', dt / 2)
                else:
                    axis, parity, fraction = group
                    theta = dt * fraction / self.data['h'] ** 2
                    self.gpu.uniform(program, 'uAxis', axis, integer=True)
                    self.gpu.uniform(program, 'uParity', parity, integer=True)
                    self.gpu.uniform(program, 'uCos', math.cos(theta))
                    self.gpu.uniform(program, 'uSin', math.sin(theta))
                self.gpu.gl.glDrawArrays(4, 0, 3)
                self.current = destination
        self.gpu.error('evolution')

    def reduce(self):
        self.prepare(self.programs['REDUCE'], self.screen_fbo, self.n, self.n)
        self.gpu.gl.glDrawArrays(4, 0, 3)
        return self.gpu.read(self.screen_fbo, self.n, self.n)

    def render(self, program, filename=None):
        g, gpu = self.gpu.gl, self.gpu
        diagnostics = self.reduce()
        self.prepare(program, 0, 400, 320)
        g.glActiveTexture(0x84C1)
        g.glBindTexture(0x0DE1, self.screen)
        yaw, pitch, radius = .65, .34, 2.65
        offset = np.array([math.sin(yaw) * math.cos(pitch), -math.cos(yaw) * math.cos(pitch), math.sin(pitch)])
        forward = -offset
        right = np.cross(forward, [0, 0, 1]); right /= np.linalg.norm(right)
        up = np.cross(right, forward); up /= np.linalg.norm(up)
        cfg = self.data['config']
        ints = {'uScreen': 1, 'uOrtho': 0, 'uSteps': 72, 'uView': 0, 'uSliceAxis': 2, 'uPhase': 0,
                'uExperiment': {'double': 0, 'single': 1, 'tunnel': 2, 'free': 3}[cfg['experiment']]}
        for name, value in ints.items(): gpu.uniform(program, name, value, integer=True)
        floats = {'uAspect': 1.25, 'uScale': math.tan(math.pi / 10), 'uSlicePosition': .5, 'uExposure': 1,
                  'uMaxDensity': max(float(diagnostics[:, :, 3].max()), 1e-15), 'uMaxScreen': max(float(diagnostics[:, :, 0].max()), 1e-15),
                  'uSeparation': cfg['separation'] / 64, 'uSlitWidth': cfg['slitWidth'] / 64, 'uSlitHeight': cfg['slitHeight'] / 64,
                  'uWallThickness': max(1.5, self.data['h']) / 64}
        for name, value in floats.items(): gpu.uniform(program, name, value)
        gpu.uniform(program, 'uResolution', 400, 320)
        for name, value in [('uEye', .5 + offset * radius), ('uForward', forward), ('uRight', right), ('uUp', up)]: gpu.uniform(program, name, *value)
        g.glDrawArrays(4, 0, 3)
        gpu.error('actual renderer shader')
        if filename:
            from PIL import Image
            pixels = np.zeros((320, 400, 4), dtype=np.uint8)
            g.glReadPixels(0, 0, 400, 320, 0x1908, 0x1401, pixels.ctypes.data)
            gpu.error('renderer pixels')
            Image.fromarray(pixels[::-1]).save(filename)
            print('RENDER', str(filename), 'unique RGB colors', len(np.unique(pixels[:, :, :3].reshape(-1, 3), axis=0)))


def run_case(gpu, programs, config, steps):
    data = model_data(config, steps)
    simulation = Simulation(gpu, programs, data)
    simulation.step(steps // 2)
    simulation.render(programs['RENDERER'])
    simulation.step(steps - steps // 2)
    reduced = simulation.reduce()
    atlas = gpu.read(simulation.fbos[simulation.current], simulation.w, simulation.h)
    n, tiles = simulation.n, data['tiles']
    actual = np.zeros((n, n, n, 4), dtype=np.float64)
    for z in range(n): actual[z] = atlas[(z // tiles) * n:(z // tiles + 1) * n, (z % tiles) * n:(z % tiles + 1) * n]
    reference = np.asarray(data['reference']).reshape(n, n, n, 4)
    error = actual - reference
    relative = np.linalg.norm(error) / np.linalg.norm(reference)
    maximum = float(np.max(np.abs(error)))
    norm = float(np.sum(actual[:, :, :, :2] ** 2))
    detected = float(np.sum(actual[:, :, :, 2])); escaped = float(np.sum(actual[:, :, :, 3]))
    total = norm + detected + escaped
    reduction_error = max(abs(float(reduced[:, :, 0].sum(dtype=np.float64)) - detected), abs(float(reduced[:, :, 1].sum(dtype=np.float64)) - norm), abs(float(reduced[:, :, 2].sum(dtype=np.float64)) - escaped))
    if not (math.isfinite(relative) and relative < 1e-4 and maximum < 2e-5 and abs(total - 1) < 1e-4 and reduction_error < 2e-5):
        raise AssertionError(f'Shader comparison failed: relative={relative}, max={maximum}, total={total}, reduction={reduction_error}')
    print('PASS GLES3 shaders vs CPU', json.dumps({'n': n, 'mode': config['mode'], 'experiment': config['experiment'], 'steps': steps, 'relativeL2': relative, 'maxComponentError': maximum, 'norm': norm, 'detected': detected, 'escaped': escaped, 'total': total, 'reductionError': reduction_error}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', type=Path)
    parser.add_argument('--detector', type=Path)
    parser.add_argument('--image-grid', type=int, default=48)
    parser.add_argument('--image-time', type=float, default=40)
    args = parser.parse_args()
    gpu = GLES()
    engine = shaders(ROOT / 'docs/quantum3d-engine.js')
    renderer = shaders(ROOT / 'docs/quantum3d-renderer.js')
    programs = {name: gpu.program(engine['VERTEX'], engine[name], name) for name in ['BOND', 'LOCAL', 'REDUCE']}
    programs['RENDERER'] = gpu.program(renderer['VERTEX'], renderer['FRAGMENT'], 'RENDERER')
    cases = [
        {'n': 8, 'mode': 'complex', 'experiment': 'free', 'wavelength': 24, 'absorbers': False},
        {'n': 9, 'mode': 'complex', 'experiment': 'free', 'wavelength': 24, 'absorbers': True},
        {'n': 8, 'mode': 'compact', 'experiment': 'double', 'wavelength': 24, 'slitWidth': 10, 'slitHeight': 32, 'absorbers': False},
        {'n': 9, 'mode': 'compact', 'experiment': 'double', 'wavelength': 24, 'slitWidth': 10, 'slitHeight': 32, 'absorbers': True},
        {'n': 9, 'mode': 'complex', 'experiment': 'tunnel', 'wavelength': 24, 'barrierWidth': 10, 'potentialHeight': 1.2, 'absorbers': True},
        {'n': 9, 'mode': 'complex', 'experiment': 'double', 'wavelength': 24, 'slitWidth': 10, 'slitHeight': 32, 'sourceOffsetZ': 9, 'phaseTiltZ': 0.125},
        {'n': 8, 'mode': 'compact', 'experiment': 'double', 'wavelength': 24, 'slitWidth': 10, 'slitHeight': 32, 'sourceOffsetZ': -8, 'phaseTiltZ': -0.125},
    ]
    for config in cases: run_case(gpu, programs, config, 12)
    if args.image or args.detector:
        data = model_data({'n': args.image_grid, 'mode': 'complex', 'experiment': 'double'}, 0)
        simulation = Simulation(gpu, programs, data)
        steps = round(args.image_time / data['dt'])
        simulation.step(steps)
        if args.image:
            simulation.render(programs['RENDERER'], args.image)
        diagnostics = simulation.reduce()
        print('VOLUME', json.dumps({'n': data['n'], 'time': steps * data['dt'], 'norm': float(diagnostics[:, :, 1].sum(dtype=np.float64)), 'detected': float(diagnostics[:, :, 0].sum(dtype=np.float64)), 'escaped': float(diagnostics[:, :, 2].sum(dtype=np.float64)), 'total': float(diagnostics[:, :, :3].sum(dtype=np.float64))}))
        if args.detector:
            from PIL import Image
            screen = diagnostics[:, :, 0]
            strength = np.sqrt(np.clip(screen / max(float(screen.max()), 1e-30), 0, 1))
            low, middle, high = np.array([11, 20, 31]), np.array([45, 212, 191]), np.array([255, 229, 160])
            below = low + (middle - low) * np.minimum(strength[:, :, None] / .7, 1)
            above = middle + (high - middle) * np.maximum((strength[:, :, None] - .7) / .3, 0)
            rgb = np.where(strength[:, :, None] < .7, below, above).astype(np.uint8)
            Image.fromarray(rgb[::-1]).resize((384, 384), Image.Resampling.NEAREST).save(args.detector)
            profile = screen.sum(axis=0)
            peaks = [i for i in range(1, len(profile) - 1) if profile[i] > profile[i - 1] and profile[i] >= profile[i + 1]]
            print('DETECTOR', str(args.detector), 'profile maxima y=', [(round((i + .5) * data['h'], 3), round(float(profile[i] / max(float(profile.max()), 1e-30)), 5)) for i in peaks])
    print('PASS all native GLES3 checks. Browser DOM and browser WebGL validation remain separate.')


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print('FAIL', type(error).__name__, str(error), file=sys.stderr)
        raise
