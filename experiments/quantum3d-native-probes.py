#!/usr/bin/env python3
"""Run the browser's actual GLSL with the new source controls via native GLES.

This verifies numerical shaders, not browser DOM integration or phone speed.
Requires the same Mesa/EGL/GLES + numpy setup as tests/quantum3d-gles.py.
Run: python experiments/quantum3d-native-probes.py
"""
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('native_gles', ROOT / 'tests/quantum3d-gles.py')
native = importlib.util.module_from_spec(spec)
spec.loader.exec_module(native)


def tv(first, second):
    a, b = float(first.sum()), float(second.sum())
    if min(a, b) <= 1e-8:
        return None
    return float(np.abs(first / a - second / b).sum() / 2)


def snapshot(gpu, programs, config):
    data = native.model_data(config, 0)
    simulation = native.Simulation(gpu, programs, data)
    steps = round(40 / data['dt'])
    simulation.step(steps)
    reduced = simulation.reduce().astype(np.float64)
    atlas = gpu.read(simulation.fbos[simulation.current], simulation.w, simulation.h)
    n, tiles = data['n'], data['tiles']
    volume = np.zeros((n, n, n, 4), dtype=np.float64)
    for z in range(n):
        volume[z] = atlas[(z // tiles) * n:(z // tiles + 1) * n,
                          (z % tiles) * n:(z % tiles + 1) * n]
    density = np.sum(volume[:, :, :, :2] ** 2, axis=-1)
    screen = reduced[:, :, 0]
    budget = {'remaining': float(density.sum()), 'detected': float(screen.sum()),
              'escaped': float(reduced[:, :, 2].sum())}
    budget['total'] = sum(budget.values())
    if not abs(budget['total'] - 1) < 1e-4:
        raise AssertionError(f'Probability budget failed: {budget}')
    return density, screen, budget, steps, steps * data['dt']


def main():
    gpu = native.GLES()
    engine = native.shaders(ROOT / 'docs/quantum3d-engine.js')
    programs = {key: gpu.program(engine['VERTEX'], engine[key], key)
                for key in ['BOND', 'LOCAL', 'REDUCE']}
    output = {
        'purpose': 'Actual GLSL comparison of full complex and independently normalized projected compact states',
        'limitations': ['Native GLES execution, not browser WebGL/DOM validation',
                       'No speed or GPU memory improvement is claimed',
                       'Different physical states are compared; this is not the lossless mirror decoder study'],
        'command': 'python experiments/quantum3d-native-probes.py',
        'backend': {name: gpu.gl.glGetString(enum).decode() for name, enum in
                    [('vendor', 0x1F00), ('renderer', 0x1F01), ('version', 0x1F02)]},
        'cases': [],
    }
    for name, offset, tilt in [('symmetric', 0, 0), ('offset', 10, 0), ('tilt', 0, 0.25)]:
        config = {'n': 48, 'experiment': 'double', 'sourceOffsetZ': offset, 'phaseTiltZ': tilt}
        full = snapshot(gpu, programs, {**config, 'mode': 'complex'})
        compact = snapshot(gpu, programs, {**config, 'mode': 'compact'})
        row = {'name': name, 'config': config, 'steps': full[3], 'time': full[4],
               'fullBudget': full[2], 'projectedCompactBudget': compact[2],
               'densityTV': tv(full[0], compact[0]),
               'screenTV': tv(full[1], compact[1]),
               'profileTV': tv(full[1].sum(axis=0), compact[1].sum(axis=0)),
               'detectedProbabilityGap': abs(full[2]['detected'] - compact[2]['detected'])}
        output['cases'].append(row)
        print('PROBE', json.dumps(row), flush=True)
    destination = ROOT / 'experiments/results/quantum3d-native-probes.json'
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2, allow_nan=False) + '\n')
    print('Saved', destination.relative_to(ROOT))


if __name__ == '__main__':
    main()
