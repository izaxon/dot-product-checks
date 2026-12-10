#!/usr/bin/env python3
"""Independent checks of the observable definitions and real stored payload."""
import importlib.util
from pathlib import Path
import unittest

import numpy as np
from scipy.fft import dstn, idstn

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('budget', ROOT / 'experiments/wave-structure-budget.py')
budget = importlib.util.module_from_spec(spec)
spec.loader.exec_module(budget)


def direct_hamiltonian(psi, mask, h):
    result = 6 * psi.copy()
    for axis in range(3):
        left, right = [slice(None)] * 3, [slice(None)] * 3
        left[axis], right[axis] = slice(None, -1), slice(1, None)
        a, b = tuple(left), tuple(right)
        result[a] -= psi[b]
        result[b] -= psi[a]
    return result * mask / h ** 2


class WaveBudgetChecks(unittest.TestCase):
    def setUp(self):
        self.n, self.h = 8, 2.0
        rng = np.random.default_rng(20261210)
        self.mask = rng.uniform(size=(self.n,) * 3) > 0.16
        self.psi = (rng.normal(size=self.mask.shape) + 1j * rng.normal(size=self.mask.shape)) * self.mask
        self.psi /= np.linalg.norm(self.psi)

    def test_energy_against_independent_stencil(self):
        calculated = budget.observables(self.psi, self.mask, self.h)
        direct = np.vdot(self.psi, direct_hamiltonian(self.psi, self.mask, self.h))
        self.assertLess(abs(direct.imag), 1e-14)
        self.assertAlmostEqual(direct.real, calculated['kinetic'], places=13)

    def test_full_cube_sine_eigenvalue(self):
        coefficients = np.zeros((self.n,) * 3, dtype=complex)
        coefficients[1, 2, 3] = 1 + 0.5j
        psi = idstn(coefficients, type=1, norm='ortho')
        lam = budget.eigenvalues(self.n, self.h)[1, 2, 3]
        actual = direct_hamiltonian(psi, np.ones(psi.shape, dtype=bool), self.h)
        self.assertLess(np.max(np.abs(actual - lam * psi)), 2e-15)

    def test_payload_and_full_roundtrip(self):
        coefficients = dstn(self.psi, type=1, norm='ortho')
        order = np.argsort(-np.abs(coefficients.ravel()))
        indices, values = budget.encode_modes(coefficients, order, self.n ** 3)
        self.assertEqual(indices.nbytes + values.nbytes, 20 * self.n ** 3)
        decoded = budget.decode_modes(indices, values, self.n, self.mask)
        self.assertLess(np.max(np.abs(decoded - self.psi)), 2e-15)
        self.assertEqual(np.count_nonzero(decoded[~self.mask]), 0)
        indices, values = budget.encode_modes(coefficients, order, 9)
        self.assertEqual(indices.nbytes, 9 * 4)
        self.assertEqual(values.nbytes, 9 * 16)
        partial = budget.decode_modes(indices, values, self.n, self.mask)
        self.assertLess(np.linalg.norm(partial), np.linalg.norm(self.psi))
        self.assertEqual(np.count_nonzero(partial[~self.mask]), 0)

    def test_density_cannot_identify_current(self):
        result = budget.compare(self.psi, np.conj(self.psi), self.mask, self.h)
        self.assertEqual(result['density_relative_l1'], 0)
        self.assertEqual(result['kinetic_energy_relative_error'], 0)
        self.assertAlmostEqual(result['current_relative_l2'], 2, places=14)

    def test_global_phase_and_missing_mass(self):
        phase = budget.compare(self.psi, 1j * self.psi, self.mask, self.h)
        self.assertLess(phase['wave_phase_aligned_relative_l2'], 2e-15)
        self.assertLess(phase['current_relative_l2'], 2e-15)
        self.assertAlmostEqual(phase['wave_relative_l2'], np.sqrt(2), places=14)
        mass = budget.compare(self.psi, 0.5 * self.psi, self.mask, self.h)
        self.assertAlmostEqual(mass['mass_relative_error'], 0.75, places=14)
        self.assertLess(mass['density_conditional_tv'], 2e-15)
        self.assertAlmostEqual(mass['density_relative_l1'], 0.75, places=14)
        self.assertAlmostEqual(mass['kinetic_energy_relative_error'], 0.75, places=14)

    def test_periodic_two_modes_and_energy_counterexample(self):
        result = budget.periodic_control()
        self.assertLess(result['two_mode_max_component_error_vs_dense_fft'], 2e-12)
        self.assertAlmostEqual(result['discarded_probability'], 0.000081)
        self.assertGreater(result['discarded_energy_fraction'], 0.24)
        self.assertLess(result['one_mode_omission'][0]['wave_relative_l2'], 0.01)
        self.assertLess(result['one_mode_omission'][0]['density_conditional_tv'], 0.01)
        self.assertGreater(result['one_mode_omission'][0]['current_relative_l2'], 0.1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
