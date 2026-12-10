#!/usr/bin/env python3
"""A measured representation frontier, not a reduced double-slit time integrator.

Run: python experiments/wave-structure-budget.py
Requires Node, NumPy and SciPy. Binary reference snapshots exist only temporarily.
The actual JS double-slit model is encoded by orthonormal DST-I modes; the hard
wall is reimposed when decoding. All errors are measured after that operation.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from scipy.fft import dstn, idstn

ROOT = Path(__file__).resolve().parents[1]
BUDGETS = [1, 2, 4, 8, 16, 32, 48, 64, 96, 128, 192, 256, 384, 512,
           768, 1024, 1536, 2048, 3072, 4096, 6144, 8192, 12288, 16384, 24576, 32768]
GATES = ['wave_relative_l2', 'mass_relative_error', 'density_relative_l1',
         'current_relative_l2', 'kinetic_energy_relative_error']


def bonds(psi, mask):
    """One orientation for each open nearest-neighbour bond; no periodic wrap."""
    for axis in range(3):
        left, right = [slice(None)] * 3, [slice(None)] * 3
        left[axis], right[axis] = slice(None, -1), slice(1, None)
        a, b = tuple(left), tuple(right)
        valid = mask[a] & mask[b]
        yield psi[a][valid], psi[b][valid]


def observables(psi, mask, h):
    j = 1 / h ** 2
    rho = np.abs(psi) ** 2
    mass = float(rho.sum())
    currents, overlap, differences, degree_mass = [], 0.0, 0.0, 0.0
    for a, b in bonds(psi, mask):
        currents.append(2 * j * np.imag(np.conj(a) * b))
        overlap += float(np.real(np.vdot(a, b)))
        differences += float(np.sum(np.abs(a - b) ** 2))
        degree_mass += float(np.sum(np.abs(a) ** 2 + np.abs(b) ** 2))
    # Keep the positive energy origin, even though 6J was gauged out of the lab.
    kinetic = 6 * j * mass - 2 * j * overlap
    edge_form = j * (differences + 6 * mass - degree_mass)
    assert abs(kinetic - edge_form) < 2e-12 * max(1, abs(kinetic))
    assert -1e-12 <= kinetic <= 12 * j * mass + 1e-12
    return {'rho': rho, 'mass': mass, 'current': np.concatenate(currents),
            'kinetic': max(0.0, kinetic), 'energy_per_mass': kinetic / mass if mass > 1e-30 else None}


def relative(value, reference, floor=1e-30):
    return float(value / max(abs(reference), floor))


def compare(reference, candidate, mask, h, ro=None):
    ro = observables(reference, mask, h) if ro is None else ro
    co = observables(candidate, mask, h)
    inner = np.vdot(reference, candidate)
    phase = np.exp(-1j * np.angle(inner)) if abs(inner) > 1e-30 else 1
    norm = math.sqrt(ro['mass'])
    current_scale = np.linalg.norm(ro['current'])
    # All published cases have nonzero currents. Keep a safe zero convention.
    current_error = np.linalg.norm(co['current'] - ro['current'])
    current_rel = relative(current_error, current_scale)
    density_tv = (float(np.sum(np.abs(co['rho'] / co['mass'] - ro['rho'] / ro['mass'])) / 2)
                  if co['mass'] > 1e-30 and ro['mass'] > 1e-30 else None)
    return {
        'wave_relative_l2': float(np.linalg.norm(candidate - reference) / norm),
        'wave_phase_aligned_relative_l2': float(np.linalg.norm(phase * candidate - reference) / norm),
        'mass_relative_error': relative(abs(co['mass'] - ro['mass']), ro['mass']),
        'reference_mass': ro['mass'], 'candidate_mass': co['mass'],
        'density_relative_l1': relative(np.sum(np.abs(co['rho'] - ro['rho'])), ro['mass']),
        'density_conditional_tv': density_tv,
        'current_relative_l2': current_rel,
        'current_absolute_l2': float(current_error),
        'reference_current_l2': float(current_scale),
        'kinetic_energy_relative_error': relative(abs(co['kinetic'] - ro['kinetic']), ro['kinetic']),
        'reference_kinetic_energy': ro['kinetic'], 'candidate_kinetic_energy': co['kinetic'],
        'energy_per_surviving_mass_relative_error': (relative(abs(co['energy_per_mass'] - ro['energy_per_mass']), ro['energy_per_mass'])
                                                   if co['energy_per_mass'] is not None else None),
    }


def eigenvalues(n, h):
    lam = 2 / h ** 2 * (1 - np.cos(np.pi * np.arange(1, n + 1) / (n + 1)))
    return lam[:, None, None] + lam[None, :, None] + lam[None, None, :]


def encode_modes(coefficients, order, count):
    """An actual sparse storage payload: UInt32 flat indices + complex128 values."""
    indices = np.asarray(order[:count], dtype=np.uint32)
    values = np.asarray(coefficients.ravel()[indices], dtype=np.complex128)
    return indices, values


def decode_modes(indices, values, n, mask):
    dense = np.zeros(n ** 3, dtype=np.complex128)
    dense[indices] = values
    return idstn(dense.reshape((n, n, n)), type=1, norm='ortho') * mask


def study_snapshot(psi, mask, h, t, detected, escaped):
    n = psi.shape[0]
    coefficients = dstn(psi, type=1, norm='ortho')
    lam = eigenvalues(n, h)
    baseline = observables(psi, mask, h)
    budgets = sorted(set(k for k in BUDGETS + [n ** 3] if k <= n ** 3))
    methods = []
    for method, label, score in [
        ('amplitude', 'Störst amplitud först', np.abs(coefficients) ** 2),
        ('energy', 'Störst sinusbasisenergi först', lam * np.abs(coefficients) ** 2),
    ]:
        order = np.argsort(-score.ravel(), kind='stable')
        rows = []
        for count in budgets:
            indices, values = encode_modes(coefficients, order, count)
            candidate = decode_modes(indices, values, n, mask)
            metrics = compare(psi, candidate, mask, h, baseline)
            rows.append({'modes': count, 'amplitude_scalars': 2 * count,
                         'value_bytes': values.nbytes, 'index_bytes': indices.nbytes,
                         'payload_bytes': values.nbytes + indices.nbytes,
                         'payload_fraction_of_full_amplitudes': (values.nbytes + indices.nbytes) / psi.nbytes,
                         'metrics': metrics,
                         'worst_gate': max(metrics[k] for k in GATES)})
        assert rows[-1]['worst_gate'] < 2e-12, 'All modes must reproduce the complete state.'
        thresholds = {}
        for tolerance in [0.1, 0.01, 0.001]:
            first = next((row for row in rows if row['worst_gate'] <= tolerance), None)
            thresholds[str(tolerance)] = None if first is None else {
                'modes': first['modes'], 'amplitude_scalars': first['amplitude_scalars'],
                'payload_bytes': first['payload_bytes'], 'worst_gate': first['worst_gate'],
                'payload_fraction_of_full_amplitudes': first['payload_fraction_of_full_amplitudes'],
                'limiting_metric': max(GATES, key=lambda key: first['metrics'][key]),
            }
        methods.append({'id': method, 'label': label, 'rows': rows, 'first_passing': thresholds})
    conjugate = compare(psi, np.conj(psi), mask, h, baseline)
    assert conjugate['density_relative_l1'] < 1e-14
    assert conjugate['kinetic_energy_relative_error'] < 1e-14
    assert abs(conjugate['current_relative_l2'] - 2) < 1e-12
    return {'time': t, 'reference': {'mass': baseline['mass'], 'kinetic_energy': baseline['kinetic'],
                                     'detected': detected, 'escaped': escaped,
                                     'probability_budget': baseline['mass'] + detected + escaped},
            'methods': methods, 'same_density_opposite_current_audit': conjugate}


def periodic_control():
    """Continuum free Schrödinger on a periodic 1D domain; a separate exact control."""
    n, epsilon, slow, fast = 512, 0.009, 1, 64
    x = 2 * np.pi * np.arange(n) / n
    a = math.sqrt(1 - epsilon ** 2)
    # Values use spatial-mean normalization; E=mean(|d_x psi|²), j=2 Im(psi* d_x psi).
    snapshots = []
    max_exact = 0.0
    for t in [0, 0.01, 0.37, 1.0, 2.0]:
        low = a * np.exp(1j * (slow * x - slow ** 2 * t))
        high = epsilon * np.exp(1j * (fast * x - fast ** 2 * t))
        psi = low + high
        derivative = 1j * (slow * low + fast * high)
        current = 2 * np.imag(np.conj(psi) * derivative)
        low_current = 2 * np.imag(np.conj(low) * (1j * slow * low))
        # A dense spectral propagation serves as an independent representation check.
        initial = a * np.exp(1j * slow * x) + epsilon * np.exp(1j * fast * x)
        k = np.fft.fftfreq(n, d=1 / n)
        dense = np.fft.ifft(np.fft.fft(initial) * np.exp(-1j * k * k * t))
        max_exact = max(max_exact, float(np.max(np.abs(psi - dense))))
        ref_energy = float(np.mean(np.abs(derivative) ** 2))
        low_energy = slow ** 2 * a ** 2
        snapshots.append({'time': t,
            'wave_relative_l2': float(np.sqrt(np.mean(np.abs(psi - low) ** 2))),
            'density_relative_l1': float(np.mean(np.abs(np.abs(psi) ** 2 - np.abs(low) ** 2))),
            'density_conditional_tv': float(np.mean(np.abs(np.abs(psi) ** 2 - np.abs(low) ** 2 / a ** 2)) / 2),
            'current_relative_l2': float(np.linalg.norm(current - low_current) / np.linalg.norm(current)),
            'kinetic_energy_relative_error': abs(ref_energy - low_energy) / ref_energy})
    assert max_exact < 2e-12
    energy_fraction = epsilon ** 2 * fast ** 2 / (a ** 2 * slow ** 2 + epsilon ** 2 * fast ** 2)
    assert abs(snapshots[0]['kinetic_energy_relative_error'] - energy_fraction) < 1e-12
    return {
        'equation': 'i*d_t psi = -d_xx psi; period 2*pi; hbar=1, m=1/2',
        'note': 'Continuum Fourier dispersion k^2, not the finite-difference dispersion of the 3D lab.',
        'sample_points': n, 'wavenumbers': [slow, fast], 'weak_amplitude': epsilon,
        'discarded_probability': epsilon ** 2, 'discarded_energy_fraction': energy_fraction,
        'two_mode_max_component_error_vs_dense_fft': max_exact,
        'full_amplitude_bytes': n * 16,
        'sparse_two_mode_value_bytes': 2 * 16, 'sparse_two_mode_index_bytes': 2 * 4,
        'known_law_initial_coefficients_and_time_suffice': True,
        'one_mode_omission': snapshots,
        'fixed_support_leakage': 0.0,
        'limitations': 'The exact two-mode evolution assumes known wavenumbers, time and the free Hamiltonian. This is not a double-slit solver or a universal lower bound.'}


def format_report(result):
    lines = [
        '# Hur många vågstrukturer behövs?', '',
        'Reproducerbart, avgränsat försök. Resultaten gäller en bestämd sinusbaskodning av',
        'ögonblicksbilder från den befintliga 3D-modellen. Ingen snabbare reducerad',
        'dubbelspaltssimulator byggs av denna kod.', '',
        '## Kvalitetskrav', '',
        'En budget godkänns bara om alla fem kodningsfel mot den angivna numeriska referensen är högst den valda gränsen: komplex',
        'våg (relativ L2 utan omnormalisering), massa, täthet (relativ L1), sannolikhetsström',
        'på gitterkanter (relativ L2) och positiv kinetisk energi (relativt fel).',
        'Globalfasjusterat vågfel och villkorad TV redovisas också, men kan inte dölja',
        'massförlust i godkännandekravet. Här är gränsen 1 procent.', '',
        '## Minsta provade budget vid 1 procent', '',
        '| Källa | Tid | Urval | Komplexa moder | Byte inkl. index | Andel av fulla amplituder |',
        '|---|---:|---|---:|---:|---:|',
    ]
    for case in result['cases']:
        for snap in case['snapshots']:
            for method in snap['methods']:
                p = method['first_passing']['0.01']
                lines.append(f"| {case['label']} | {snap['time']:g} | {method['label']} | {p['modes']} | {p['payload_bytes']} | {100*p['payload_fraction_of_full_amplitudes']:.2f}% |")
    p = result['periodic_control']
    lines += ['', '## Ett litet mönster kan bära mycket energi', '',
              f"En separat fri periodisk våg har två kända moder, k=1 och k=64. Den svaga modens amplitud är {p['weak_amplitude']}. Dess sannolikhetsandel är bara {100*p['discarded_probability']:.4f} procent, men den bär {100*p['discarded_energy_fraction']:.2f} procent av den kinetiska energin.", '',
              f"Två komplexa koefficienter och två UInt32-index är {p['sparse_two_mode_value_bytes']+p['sparse_two_mode_index_bytes']} byte, jämfört med {p['full_amplitude_bytes']} byte för 512 komplexa sampel. Den kända fria evolutionslagen håller dessa två moder slutna; största komponentfelet mot full FFT-utveckling är {p['two_mode_max_component_error_vs_dense_fft']:.3g}.", '',
              'Detta använder kontinuumets dispersion E=k², inte labbets gitterdispersion. Den kända basen, ekvationen och tiden räknas som gemensam modellinformation.', '',
              'En ytterligare kontroll konjugerar labbets hela våg: täthet och energi blir exakt samma, men strömmen får motsatt riktning. Strömmens relativa fel blir 200 procent.', '',
              '## Kodning och rättvis lagringsredovisning', '',
              '- Ortonormal tredimensionell DST-I. På den fulla kuben diagonaliserar den Hkin = 6J I − J A, J=1/h².',
              '- Den interna hårdväggen återställs efter avkodning. Alla fel mäts därefter. Energisorteringen är därför en heuristik, ingen optimalitetssats.',
              '- Varje sparad mod har en complex128-koefficient (16 byte) och ett UInt32-index (4 byte). Faktiska NumPy-payloadarrayer mäts.',
              f"- Fulla komplexa amplituder vid {result['parameters']['n']}³ kräver {result['full_amplitude_bytes']} byte. En gles kodning med alla moder kräver fler byte på grund av indexkostnaden.",
              '- Mask, ekvation, storlek och basformel är gemensam metadata. Detektorhistorik, escapehistorik och norm som separat register kodas inte. Rapportens massvärden beräknas vid mätning.',
              '- Avkodning och felmätning använder fortfarande fulla täta arbetsarrayer. Payloadbesparing är inte uppmätt processminne, GPU-minne eller prestandavinst.',
              '- Urvalet känner varje full ögonblicksbild. Detta är en oracle-komprimering; den förutsäger inte vilka moder som behövs senare.',
              '- Minsta provade budget är inte minsta möjliga representation. Andra baser, symmetrier, kvantisering och algoritmer kan ge andra resultat.', '',
              '## Referens och kontroll', '',
              f"Labbreferens: n={result['parameters']['n']}, dt={result['parameters']['dt']}, våglängd 12 och tiderna 0, 24, 48, 72. Två källor: symmetrisk respektive z-förskjutning 8 och faslutning 0,14.", '',
              f"Referensens tidssteg halveras separat. Största avvikelsen över de fem storheterna och alla provtider är {100 * result['maximum_half_timestep_difference']:.6g} procent. Representationens fel mäts alltid mot sin angivna referens. Gränserna gäller kodningsfel, inte totalfel mot kontinuumfysik. Inget rumsligt konvergensbevis görs.", '',
              'Energin räknas både direkt med 6J I − J A och som en summa över öppna kanter plus saknade grannar. Positivitetsgränsen 0 ≤ E ≤ 12J‖ψ‖² kontrolleras för alla kandidater. Absorberad sannolikhet behandlas inte som värme.', '',
              '```sh', 'python experiments/wave-structure-budget.py', 'python tests/wave-structure-budget.py', '```', '',
              'Maskinläsbara fullständiga kurvor: [wave-structure-budget.json](wave-structure-budget.json).', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, default=32)
    parser.add_argument('--dt', type=float, default=0.06)
    parser.add_argument('--out', type=Path, default=ROOT / 'experiments/results/wave-structure-budget')
    args = parser.parse_args()
    result = {'schema_version': 1, 'experiment': 'wave-structure-budget',
              'parameters': {'n': args.n, 'dt': args.dt, 'times': [0, 24, 48, 72]},
              'quality_gates': GATES, 'thresholds': [0.1, 0.01, 0.001],
              'full_amplitude_bytes': args.n ** 3 * 16,
              'command': 'python experiments/wave-structure-budget.py', 'cases': [],
              'storage_scope': 'Complex coefficient and UInt32 index payload only; dense working arrays and shared geometry, decoder, loss ledgers excluded.',
              'selection_scope': 'Snapshot oracle; smallest tested prefix in two fixed rankings. Not a dynamics model or universal optimum.'}
    for refine in [False, True]:
        dt = args.dt / (2 if refine else 1)
        with tempfile.TemporaryDirectory(prefix='wave-budget-') as tmp:
            subprocess.run(['node', str(ROOT / 'experiments/export-wave-snapshots.mjs'),
                            f'--out={tmp}', f'--n={args.n}', f'--dt={dt}'], check=True)
            meta = json.loads((Path(tmp) / 'metadata.json').read_text())
            for i, case in enumerate(meta['cases']):
                mask = np.fromfile(Path(tmp) / case['maskFile'], dtype=np.uint8).reshape((args.n,) * 3).astype(bool)
                if not refine:
                    result['cases'].append({'id': case['id'], 'label': case['label'], 'config': case['config'], 'snapshots': []})
                for j, snap in enumerate(case['snapshots']):
                    state = np.fromfile(Path(tmp) / snap['file'], dtype='<f8').reshape((args.n,) * 3 + (4,))
                    psi = state[..., 0] + 1j * state[..., 1]
                    if not refine:
                        report = study_snapshot(psi, mask, case['h'], snap['t'], float(state[..., 2].sum()), float(state[..., 3].sum()))
                        result['cases'][i]['snapshots'].append(report)
                        # The reference arrays stay in memory only until the refinement audit finishes.
                        report['_psi'] = psi
                        p = report['methods'][0]['first_passing']['0.01']
                        print(f"{case['id']} t={snap['t']}: amplitude rank needs {p['modes']} modes at 1% gates", flush=True)
                    else:
                        target = result['cases'][i]['snapshots'][j]
                        target['half_timestep_reference_difference'] = compare(psi, target.pop('_psi'), mask, case['h'])
    # One common capacity for the four fixed times, still with snapshot-specific
    # mode indices. This must not be mistaken for a single fixed dynamical basis.
    for case in result['cases']:
        aggregates = []
        for index, first_method in enumerate(case['snapshots'][0]['methods']):
            rows = []
            for row_index, first_row in enumerate(first_method['rows']):
                peers = [s['methods'][index]['rows'][row_index] for s in case['snapshots']]
                metrics = {key: max(row['metrics'][key] for row in peers) for key in GATES}
                row = {key: first_row[key] for key in ['modes', 'amplitude_scalars', 'value_bytes', 'index_bytes', 'payload_bytes', 'payload_fraction_of_full_amplitudes']}
                row.update(metrics=metrics, worst_gate=max(metrics.values()))
                rows.append(row)
            thresholds = {}
            for tolerance in result['thresholds']:
                chosen = next((row for row in rows if row['worst_gate'] <= tolerance), None)
                thresholds[str(tolerance)] = chosen
            aggregates.append({'id': first_method['id'], 'label': first_method['label'],
                               'rows': rows, 'first_passing': thresholds,
                               'scope': 'Maximum encoding error over fixed snapshots; fresh oracle-selected indices per snapshot.'})
        case['aggregate_methods'] = aggregates
    result['maximum_half_timestep_difference'] = max(
        s['half_timestep_reference_difference'][key]
        for c in result['cases'] for s in c['snapshots'] for key in GATES)
    result['periodic_control'] = periodic_control()
    result['validation'] = {
        'full_mode_reconstruction': 'passed <2e-12 on every snapshot and ranking',
        'kinetic_edge_identity_and_bounds': 'passed for every decoded candidate',
        'conjugation_audit': 'identical density/energy, current relative error 2',
        'half_timestep_comparison': 'recorded for every snapshot; fixed spatial lattice, no continuum-limit claim',
        'exact_periodic_two_mode': 'passed against dense FFT to <2e-12'}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.with_suffix('.json').write_text(json.dumps(result, indent=2, allow_nan=False) + '\n')
    args.out.with_suffix('.md').write_text(format_report(result))
    print(f"Saved {args.out.with_suffix('.json')}")


if __name__ == '__main__':
    main()
