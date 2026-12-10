#!/usr/bin/env python3
"""Bounded Fourier information budgets for periodic 2-D incompressible flow.

Run: python experiments/flow-structure-budget.py
Requires Python 3 and NumPy. Writes JSON and a Swedish Markdown report beside
the other experiments. This is a CPU reference study, not a performance claim.

The domain is [0,2*pi)^2, density=1, no forcing. Vorticity coefficients use
fft2(..., norm='forward'), so Parseval sums directly give spatial means.
u=(psi_y,-psi_x)+U, omega=-Delta psi. Every RHS and RK4 stage is projected
onto a symmetric Fourier mask satisfying 3*abs(k_x),3*abs(k_y)<n.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import time

import numpy as np


PARAMETERS = {
    "domainLength": 2 * math.pi,
    "density": 1,
    "viscosity": 0.03,
    "meanVelocity": [0.35, -0.2],
    "grid": 64,
    "refinedGrid": 96,
    "dt": 0.005,
    "finalTime": 3.0,
    "sampleInterval": 0.1,
    "cutoffs": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16, 20, 21],
    "qualityTolerances": [0.01, 0.001],
}

CASES = [
    {
        "id": "closed_plane_wave",
        "label": "Slutet planvågsskjuvflöde",
        "modes": [[1, 1, 1.6]],
        "exactLinear": True,
        "cutoffs": [1, 2, 4, 8, 21],
        "description": "omega=1.6*cos(x+y). Självadvektionen är exakt noll.",
    },
    {
        "id": "interacting_modes",
        "label": "Två samverkande moder",
        "modes": [[1, 0, 1.6], [1, 2, 1.4]],
        "exactLinear": False,
        "cutoffs": PARAMETERS["cutoffs"],
        "description": "omega=1.6*cos(x)+1.4*cos(x+2*y). Olika |k| och icke-parallella k ger nya moder.",
    },
    {
        "id": "fine_shear",
        "label": "Liten rörelse med stora gradienter",
        "modes": [[0, 1, 1.0], [0, 20, 0.16]],
        "exactLinear": True,
        "cutoffs": [1, 2, 4, 8, 16, 20, 21],
        "description": "Två parallella skjuvmoder med hastighetsamplituder 1 och 0.008, vågtal 1 och 20. Självadvektionen är noll.",
    },
]


class SpectralFlow:
    def __init__(self, n: int, viscosity: float, mean_velocity, cutoff=None, support=None):
        self.n = n
        self.viscosity = viscosity
        self.mean = np.asarray(mean_velocity, dtype=np.float64)
        wave_numbers = np.fft.fftfreq(n, d=1 / n).astype(np.int64)
        self.kx, self.ky = np.meshgrid(wave_numbers, wave_numbers)
        self.k2 = self.kx**2 + self.ky**2
        self.inverse_k2 = np.zeros((n, n), dtype=np.float64)
        np.divide(1.0, self.k2, out=self.inverse_k2, where=self.k2 != 0)
        self.mask = (3 * np.abs(self.kx) < n) & (3 * np.abs(self.ky) < n) & (self.k2 != 0)
        if cutoff is not None:
            self.mask &= (np.abs(self.kx) <= cutoff) & (np.abs(self.ky) <= cutoff)
        if support is not None:
            supported = np.zeros((n, n), dtype=bool)
            for kx, ky in support:
                supported[ky % n, kx % n] = True
                supported[-ky % n, -kx % n] = True
            self.mask &= supported
        self.linear = -viscosity * self.k2 - 1j * (self.kx * self.mean[0] + self.ky * self.mean[1])
        self.canonical = self.mask & ((self.ky > 0) | ((self.ky == 0) & (self.kx > 0)))
        assert int(np.count_nonzero(self.mask)) == 2 * int(np.count_nonzero(self.canonical))

    def project(self, w):
        return w * self.mask

    def initial(self, case):
        w = np.zeros((self.n, self.n), dtype=np.complex128)
        for kx, ky, amplitude in case["modes"]:
            w[ky % self.n, kx % self.n] += amplitude / 2
            w[-ky % self.n, -kx % self.n] += amplitude / 2
        return self.project(w)

    def nonlinear(self, w):
        w = self.project(w)
        psi = w * self.inverse_k2
        ux = np.fft.ifft2(1j * self.ky * psi, norm="forward").real
        uy = np.fft.ifft2(-1j * self.kx * psi, norm="forward").real
        wx = np.fft.ifft2(1j * self.kx * w, norm="forward").real
        wy = np.fft.ifft2(1j * self.ky * w, norm="forward").real
        return -self.project(np.fft.fft2(ux * wx + uy * wy, norm="forward"))

    def rhs(self, w):
        w = self.project(w)
        return self.project(self.nonlinear(w) + self.linear * w)

    def energy(self, w):
        return 0.5 * float(np.sum(np.abs(w) ** 2 * self.inverse_k2))

    def enstrophy(self, w):
        return 0.5 * float(np.sum(np.abs(w) ** 2))

    def dissipation(self, w):
        return self.viscosity * float(np.sum(np.abs(w) ** 2))

    def rk4(self, w, heat, dt):
        # Heat is an independently integrated scalar with H'=nu*<omega^2>.
        # It is never assigned from E(0)-E(t).
        w0 = self.project(w)
        k1 = self.rhs(w0)
        w1 = self.project(w0 + dt * k1 / 2)
        k2 = self.rhs(w1)
        w2 = self.project(w0 + dt * k2 / 2)
        k3 = self.rhs(w2)
        w3 = self.project(w0 + dt * k3)
        k4 = self.rhs(w3)
        result = self.project(w0 + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6)
        heat += dt * (self.dissipation(w0) + 2 * self.dissipation(w1)
                      + 2 * self.dissipation(w2) + self.dissipation(w3)) / 6
        return result, heat

    def diagnostics(self, w, initial_energy, heat):
        nonlinear = self.nonlinear(w)
        transfer = np.real(np.conj(w) * nonlinear) * self.inverse_k2
        rhs = nonlinear + self.linear * w
        energy_rate = float(np.sum(np.real(np.conj(w) * rhs) * self.inverse_k2))
        enstrophy_rate = float(np.sum(np.real(np.conj(w) * rhs)))
        enstrophy_dissipation = self.viscosity * float(np.sum(self.k2 * np.abs(w) ** 2))
        psi = w * self.inverse_k2
        vx, vy = 1j * self.ky * psi, -1j * self.kx * psi
        divergence = 1j * self.kx * vx + 1j * self.ky * vy
        energy = self.energy(w)
        return {
            "fluctuationEnergy": energy,
            "totalKineticEnergy": energy + float(np.sum(self.mean**2)) / 2,
            "enstrophy": self.enstrophy(w),
            "dissipationRate": self.dissipation(w),
            "integratedHeat": heat,
            "energyLedgerResidualRelative": abs(initial_energy - energy - heat) / initial_energy,
            "energyRateIdentityAbsolute": abs(energy_rate + self.dissipation(w)),
            "enstrophyRateIdentityAbsolute": abs(enstrophy_rate + enstrophy_dissipation),
            "nonlinearEnergyTransferSumAbsolute": abs(float(np.sum(transfer))),
            "divergenceRms": float(np.sqrt(np.sum(np.abs(divergence) ** 2))),
            "meanVelocity": self.mean.tolist(),
            "zeroVorticityModeAbsolute": float(abs(w[0, 0])),
            "imaginaryPhysicalVorticityMaximum": float(np.max(np.abs(np.fft.ifft2(w, norm="forward").imag))),
        }

    def pack_roundtrip(self, w, heat, fixed_basis):
        # An actually allocated compact encoding; evolution above remains dense.
        coefficients = np.asarray(w[self.canonical], dtype=np.complex128).copy()
        mean_and_heat = np.asarray([*self.mean, heat], dtype=np.float64)
        coordinates = np.column_stack((self.kx[self.canonical], self.ky[self.canonical])).astype(np.int16)
        cutoff_metadata = np.asarray([max(np.max(np.abs(self.kx[self.mask])), np.max(np.abs(self.ky[self.mask])))], dtype=np.int32)
        metadata = cutoff_metadata if fixed_basis else coordinates
        decoded = np.zeros_like(w)
        for (kx, ky), coefficient in zip(coordinates, coefficients):
            decoded[int(ky) % self.n, int(kx) % self.n] = coefficient
            decoded[-int(ky) % self.n, -int(kx) % self.n] = np.conj(coefficient)
        error = float(np.max(np.abs(decoded - w)))
        assert error < 2e-13, "Hermitian-pair encoding must be lossless for the retained state"
        pairs = int(coefficients.size)
        return {
            "conjugatePairs": pairs,
            "independentRealVorticityCoefficients": 2 * pairs,
            "meanVelocityRealValues": 2,
            "integratedHeatRealValues": 1,
            "packedEvolvingStateRealValues": 2 * pairs + 3,
            "packedEvolvingStateBytes": int(coefficients.nbytes + mean_and_heat.nbytes),
            "basisMetadataBytes": int(metadata.nbytes),
            "basisMetadataConvention": "Int32 cutoff; deterministic canonical order" if fixed_basis else "Int16 (kx,ky) per conjugate pair",
            "packedStateAndBasisBytes": int(coefficients.nbytes + mean_and_heat.nbytes + metadata.nbytes),
            "denseIntegratorPersistentStateArrayBytes": int(w.nbytes + self.mean.nbytes),
            "denseIntegratorHeatScalarPayloadBytes": 8,
            "denseVelocityGridRealValues": 2 * self.n**2,
            "denseVelocityGridArrayBytes": 2 * self.n**2 * 8,
            "realVorticityGridPlusMeanArrayBytes": (self.n**2 + 2) * 8,
            "independentRealVorticityGridValues": self.n**2 - 1,
            "independentRealVorticityGridPlusMeanAndHeatValues": self.n**2 + 2,
            "decodedRoundtripMaximumError": error,
            "excludes": "Shared domain, viscosity, precision/schema, object overhead, result histories, FFT work arrays and RK4 temporaries. Dense evolution is NOT a sparse-memory implementation.",
        }


def expand(w, n):
    """Embed normalized coefficients into a larger comparison grid, no interpolation fit."""
    old = w.shape[0]
    assert n >= old
    k = np.fft.fftfreq(old, d=1 / old).astype(int)
    result = np.zeros((n, n), dtype=np.complex128)
    result[np.ix_(k % n, k % n)] = w
    return result


def errors(reference, candidate, inverse_k2, viscosity):
    reference_energy = 0.5 * float(np.sum(np.abs(reference) ** 2 * inverse_k2))
    candidate_energy = 0.5 * float(np.sum(np.abs(candidate) ** 2 * inverse_k2))
    reference_dissipation = viscosity * float(np.sum(np.abs(reference) ** 2))
    candidate_dissipation = viscosity * float(np.sum(np.abs(candidate) ** 2))
    error_squared = float(np.sum(np.abs(reference - candidate) ** 2 * inverse_k2))
    return {
        "velocityRelativeL2": math.sqrt(error_squared / (2 * reference_energy)),
        "fluctuationEnergyRelative": abs(candidate_energy - reference_energy) / reference_energy,
        "dissipationRateRelative": abs(candidate_dissipation - reference_dissipation) / reference_dissipation if reference_dissipation > 0 else None,
    }


def run(solver, case, dt, final_time, sample_interval):
    steps = round(final_time / dt)
    every = round(sample_interval / dt)
    assert abs(steps * dt - final_time) < 1e-12 and abs(every * dt - sample_interval) < 1e-12
    w = solver.initial(case)
    initial_energy = solver.energy(w)
    assert initial_energy > 0
    heat = 0.0
    snapshots = []
    history = []
    initial_mask = np.abs(w) > 0
    for step in range(steps + 1):
        if step % every == 0 or step == steps:
            snapshots.append(w.copy())
            item = solver.diagnostics(w, initial_energy, heat)
            item["time"] = step * dt
            outside = w.copy()
            outside[initial_mask] = 0
            item["energyOutsideInitialSupportFraction"] = solver.energy(outside) / solver.energy(w)
            history.append(item)
        if step < steps:
            w, heat = solver.rk4(w, heat, dt)
    return {"snapshots": snapshots, "history": history, "initialEnergy": initial_energy, "heat": heat, "final": w}


def maxima(rows):
    return {key: max(row[key] for row in rows if row[key] is not None)
            for key in rows[0] if any(row[key] is not None for row in rows)}


def compare_runs(reference, candidate, solver):
    rows = [errors(a, b, solver.inverse_k2, solver.viscosity)
            for a, b in zip(reference["snapshots"], candidate["snapshots"])]
    maximum = maxima(rows)
    heat_difference = abs(reference["heat"] - candidate["heat"])
    maximum["finalIntegratedHeatRelative"] = heat_difference / reference["heat"] if reference["heat"] > 0 else None
    maximum["maximumHeatAbsoluteOverReferenceInitialEnergy"] = max(
        abs(a["integratedHeat"] - b["integratedHeat"]) / reference["initialEnergy"]
        for a, b in zip(reference["history"], candidate["history"]))
    return maximum


def exact_linear(case, solver, time_value):
    return solver.initial(case) * np.exp(solver.linear * time_value)


def check_reference(case, reference, solver, dt, final_time, sample_interval):
    half_step = run(solver, case, dt / 2, final_time, sample_interval)
    time_errors = compare_runs(reference, half_step, solver)
    assert time_errors["velocityRelativeL2"] < 2e-6
    assert time_errors["dissipationRateRelative"] < 2e-6
    refined_solver = SpectralFlow(PARAMETERS["refinedGrid"], solver.viscosity, solver.mean)
    refined = run(refined_solver, case, dt, final_time, sample_interval)
    expanded = {**reference, "snapshots": [expand(w, refined_solver.n) for w in reference["snapshots"]]}
    space_errors = compare_runs(refined, expanded, refined_solver)
    assert space_errors["velocityRelativeL2"] < 2e-5
    assert space_errors["dissipationRateRelative"] < 2e-5
    diagnostic_keys = ["energyLedgerResidualRelative", "energyRateIdentityAbsolute", "enstrophyRateIdentityAbsolute",
                       "nonlinearEnergyTransferSumAbsolute", "divergenceRms", "zeroVorticityModeAbsolute",
                       "imaginaryPhysicalVorticityMaximum"]
    diagnostics = {key: max(row[key] for row in reference["history"]) for key in diagnostic_keys}
    assert diagnostics["energyLedgerResidualRelative"] < 2e-7
    assert diagnostics["energyRateIdentityAbsolute"] < 1e-12
    assert diagnostics["enstrophyRateIdentityAbsolute"] < 1e-11
    assert diagnostics["divergenceRms"] < 1e-13
    assert diagnostics["imaginaryPhysicalVorticityMaximum"] < 2e-12
    exact_errors = None
    if case["exactLinear"]:
        exact_errors = maxima([errors(exact_linear(case, solver, row["time"]), w, solver.inverse_k2, solver.viscosity)
                              for row, w in zip(reference["history"], reference["snapshots"])])
        assert exact_errors["velocityRelativeL2"] < 2e-7
        assert exact_errors["dissipationRateRelative"] < 2e-7
    return {"timeStepRefinement": time_errors, "spatialCutoffRefinement": space_errors,
            "maximumDiagnostics": diagnostics, "exactLinearSolutionErrors": exact_errors}


def study_case(case):
    p = PARAMETERS
    base = SpectralFlow(p["grid"], p["viscosity"], p["meanVelocity"])
    reference = run(base, case, p["dt"], p["finalTime"], p["sampleInterval"])
    validation = check_reference(case, reference, base, p["dt"], p["finalTime"], p["sampleInterval"])
    supports = [(kx, ky) for kx, ky, _ in case["modes"]]
    candidates = [("initial_support", None, supports)]
    if len(supports) > 1:
        # This selection uses initial energy only, never the future reference.
        dominant = max(case["modes"], key=lambda mode: mode[2]**2 / (mode[0]**2 + mode[1]**2))
        candidates.append(("dominant_initial_support", None, [(dominant[0], dominant[1])]))
    candidates += [(f"square_cutoff_{k}", k, None) for k in case["cutoffs"]]
    rows = []
    for name, cutoff, support in candidates:
        solver = SpectralFlow(p["grid"], p["viscosity"], p["meanVelocity"], cutoff=cutoff, support=support)
        candidate = run(solver, case, p["dt"], p["finalTime"], p["sampleInterval"])
        max_errors = compare_runs(reference, candidate, base)
        snapshot_errors = maxima([errors(w, solver.project(w), base.inverse_k2, p["viscosity"])
                                 for w in reference["snapshots"]])
        quality = {}
        for tolerance in p["qualityTolerances"]:
            quality[str(tolerance)] = {
                "velocity": max_errors["velocityRelativeL2"] <= tolerance,
                "velocityAndEnergy": max(max_errors["velocityRelativeL2"], max_errors["fluctuationEnergyRelative"]) <= tolerance,
                "velocityEnergyAndDissipation": max(max_errors["velocityRelativeL2"], max_errors["fluctuationEnergyRelative"], max_errors["dissipationRateRelative"]) <= tolerance,
                "allIncludingFinalHeat": max(max_errors["velocityRelativeL2"], max_errors["fluctuationEnergyRelative"], max_errors["dissipationRateRelative"], max_errors["finalIntegratedHeatRelative"]) <= tolerance,
            }
        row = {"id": name, "cutoff": cutoff,
               "support": support,
               "storage": solver.pack_roundtrip(candidate["final"], candidate["heat"], fixed_basis=cutoff is not None),
               "maximumTrajectoryErrors": max_errors,
               "maximumSnapshotProjectionErrors": snapshot_errors,
               "qualityGates": quality,
               "maximumOwnEnergyLedgerResidualRelative": max(x["energyLedgerResidualRelative"] for x in candidate["history"]),
               "final": candidate["history"][-1]}
        assert row["maximumOwnEnergyLedgerResidualRelative"] < 2e-7
        rows.append(row)
    smallest = {}
    for tolerance in p["qualityTolerances"]:
        smallest[str(tolerance)] = {}
        for gate in rows[0]["qualityGates"][str(tolerance)]:
            passed = [r for r in rows if r["qualityGates"][str(tolerance)][gate]]
            best = min(passed, key=lambda row: row["storage"]["packedStateAndBasisBytes"]) if passed else None
            smallest[str(tolerance)][gate] = None if best is None else {
                "id": best["id"],
                "packedStateAndBasisBytes": best["storage"]["packedStateAndBasisBytes"],
                "conjugatePairs": best["storage"]["conjugatePairs"],
                "independentRealVorticityCoefficients": best["storage"]["independentRealVorticityCoefficients"],
                "maximumTrajectoryErrors": best["maximumTrajectoryErrors"],
            }
    first = base.initial(case)
    nonlinear = base.nonlinear(first)
    nonlinear[np.abs(first) > 0] = 0
    new_mode_derivative = math.sqrt(float(np.sum(np.abs(nonlinear) ** 2 * base.inverse_k2)))
    if case["exactLinear"]:
        assert new_mode_derivative < 1e-13
    else:
        assert new_mode_derivative > 0.1
        assert rows[0]["maximumTrajectoryErrors"]["velocityRelativeL2"] > 0.1
    return {"id": case["id"], "label": case["label"], "description": case["description"],
            "initialModes": case["modes"], "exactLinear": case["exactLinear"],
            "reference": {"history": reference["history"],
                          "storage": base.pack_roundtrip(reference["final"], reference["heat"], fixed_basis=True),
                          "maximumEnergyOutsideInitialSupportFraction": max(x["energyOutsideInitialSupportFraction"] for x in reference["history"]),
                          "initialOutsideSupportVelocityDerivativeL2": new_mode_derivative},
            "validation": validation, "candidates": rows, "smallestTested": smallest}


def inviscid_check():
    case = CASES[1]
    solver = SpectralFlow(64, 0, PARAMETERS["meanVelocity"])
    result = run(solver, case, 0.0025, 1.0, 0.1)
    e0, z0 = result["history"][0]["fluctuationEnergy"], result["history"][0]["enstrophy"]
    max_e = max(abs(row["fluctuationEnergy"] - e0) / e0 for row in result["history"])
    max_z = max(abs(row["enstrophy"] - z0) / z0 for row in result["history"])
    assert max_e < 2e-9 and max_z < 2e-9
    assert result["heat"] == 0
    return {"finalTime": 1, "dt": 0.0025, "maximumEnergyRelativeDrift": max_e,
            "maximumEnstrophyRelativeDrift": max_z, "integratedHeat": result["heat"]}


def analytic_triad_check():
    # Independent physical-space derivation for omega=A*cos(x)+B*cos(x+2*y):
    # -u.grad(omega)=(4*A*B/5)*(cos(2*y)-cos(2*x+2*y)).
    # Each cosine coefficient splits equally between its two Fourier modes.
    solver = SpectralFlow(32, 0, [0, 0])
    case = CASES[1]
    actual = solver.nonlinear(solver.initial(case))
    expected = np.zeros_like(actual)
    a, b = case["modes"][0][2], case["modes"][1][2]
    for kx, ky, coefficient in [(0, 2, 0.4 * a * b), (2, 2, -0.4 * a * b)]:
        expected[ky % solver.n, kx % solver.n] = coefficient
        expected[-ky % solver.n, -kx % solver.n] = coefficient
    error = float(np.max(np.abs(actual - expected)))
    assert error < 1e-13, "Independent analytic triad must match Fourier derivative signs and normalization"
    return {"equation": "N=(4*A*B/5)*(cos(2*y)-cos(2*x+2*y))", "maximumCoefficientError": error,
            "generatedConjugatePairs": [[0, 2], [2, 2]], "fourierCoefficientMagnitudes": [0.4 * a * b, 0.4 * a * b]}


def percent(value):
    return f"{100 * value:.6g} %" if value is not None else "ej definierat"


def markdown(result):
    p = result["parameters"]
    lines = ["# Hur få strukturer räcker för ett flöde?", "", "Reproducerbar, avgränsad CPU-studie: 10 december 2026.", "",
             "## Frågan och det som faktiskt mäts", "",
             "Vi testar hur många Fouriermoder som behövs för att självständigt utveckla ett bestämt flöde med högst 1 % eller 0,1 % fel. Vi jämför även ögonblicksbilder som projiceras från den fulla lösningen: de är lättare att komprimera än en modell som måste förutsäga framtiden utan att se referensen.", "",
             "Minst betyder **minst bland de testade representationerna**, under dessa initialvillkor, mättider, felmått och tidshorisont. Ingen universell minsta representation eller beräkningsvinst har visats.", "",
             "## Modell och numerik", "",
             "Periodisk inkompressibel Navier–Stokes i två dimensioner, täthet 1, utan drivning. Området är [0,2π)². Med u=(∂yψ,−∂xψ)+U och ω=−Δψ utvecklas ∂tω=−u·∇ω+νΔω. Medelhastigheten U=(0,35,−0,2) är konstant och lagras separat.", "",
             f"Referens: {p['grid']}² FFT-nät, ν={p['viscosity']}, dt={p['dt']}, t=0…{p['finalTime']}, observation var {p['sampleInterval']}. Vi använder strikt 3|kx|<N och 3|ky|<N för avaliasering. Den högsta referensmoden är därför |kx|,|ky|≤21. Varje RK4-steg och mellansteg projiceras på samma Galerkin-rum. Ingen normalisering återställer bortkastad energi.", "",
             "De kompakta modellernas baser är antingen det initiala modstödet, dess energimässigt starkaste modpar eller alla moder i en given kvadrat |kx|,|ky|≤K. Den starkaste startmoden väljs bara från initialenergin, aldrig från framtida referensdata. ±k behålls tillsammans. Modellerna utvecklas självständigt från sina projicerade initialvillkor; full referens används bara vid utvärderingen.", "",
             "## Felmått och energibalans", "",
             "Hastighetsfelet är relativt L2-fel för den rumsligt varierande hastigheten. Den gemensamma medelströmmen får inte dölja felet. Energifel avser fluktuationernas kinetiska energi E=½Σ|ωk|²/|k|². Dissipationshastigheten är D=νΣ|ωk|². Global energi inkluderar också |U|²/2, som bevaras.", "",
             "Vi mäter varje fels största värde över de 31 förutbestämda observationstiderna. Nollnormaliserade relativa mått används inte: huvudfallen har strikt positiv referensenergi och dissipation; ν=0-kontrollen använder bevarandefel och exakt noll värme i stället. Den integrerade värmen H beräknas som en egen RK4-ekvation H′=D. Den sätts aldrig till E(0)−E(t). Identiteten E(0)−E(t)−H≈0 blir därför ett oberoende numeriskt kontrollmått. H är en energibokföring per massa, inte en temperatur-PDE.", "",
             "## Resultat vid högst 1 % fel", "",
             "Tabellen visar minsta testade representation som klarar **hastighet, energi, dissipationshastighet och slutlig integrerad värme samtidigt**.", "",
             "| Fall | Representation | Oberoende reella ω-värden | Tillstånd + bas | Max hastighetsfel | Max energifel | Max dissipationsfel |", "| --- | --- | ---: | ---: | ---: | ---: | ---: |"]
    for case in result["cases"]:
        best = case["smallestTested"]["0.01"]["allIncludingFinalHeat"]
        err = best["maximumTrajectoryErrors"]
        lines.append(f"| {case['label']} | {best['id']} | {best['independentRealVorticityCoefficients']} | {best['packedStateAndBasisBytes']} byte | {percent(err['velocityRelativeL2'])} | {percent(err['fluctuationEnergyRelative'])} | {percent(err['dissipationRateRelative'])} |")
    lines += ["", "Tillståndet inkluderar dessutom två medelhastigheter och en värmeintegral. Varje konjugatpar har en komplex koefficient, alltså två reella frihetsgrader. Fast kvadratbas behöver en Int32-gräns; en fri modlista behöver två Int16-koordinater per par. Fourierkoefficienterna sparar fortfarande fas, även om man beskriver dem med två reella tal.", "",
              "### När få moder räcker", "",
              "Det första fallet har identiskt noll självadvektion. Dess enda konjugatpar dämpas och förskjuts enligt exp[−ν|k|²t−i(k·U)t]. Stödet är invariant under utvecklingen. Den lilla representationen bär därför rätt framtida hastighet, energi och viskös energiomvandling.", "",
              "### När initialt få moder inte räcker", ""]
    interacting = next(c for c in result["cases"] if c["id"] == "interacting_modes")
    initial = next(c for c in interacting["candidates"] if c["id"] == "initial_support")
    lines += [f"De två sneda startmoderna utvecklar nya vågtal. Som mest ligger {percent(interacting['reference']['maximumEnergyOutsideInitialSupportFraction'])} av fluktuationsenergin utanför startstödet. Modellen som bara följer startmoderna når {percent(initial['maximumTrajectoryErrors']['velocityRelativeL2'])} hastighetsfel. Det gäller trots att även den reducerade modellen bevarar sin egen korrekta energi–värmebalans: en intern balans är inte bevis på att rätt flöde har simulerats.", "",
              "Den icke-linjära advektionen flyttar energi mellan moder utan att själv minska totalsumman. Viskositeten omvandlar kinetisk energi till intern energi. Vi kontrollerar dessa två effekter separat genom nollsumma för den icke-linjära energitransfern och en positiv dissipationshastighet i värmeintegralen.", ""]
    snapshot_example = next(c for c in interacting["candidates"] if c["id"] == "square_cutoff_6")
    strict = interacting["smallestTested"]["0.001"]["allIncludingFinalHeat"]
    lines += ["### En kompakt bild kan vara lättare än en kompakt framtidsmodell", "",
              f"Med K=6 blir det största hastighetsfelet {percent(snapshot_example['maximumSnapshotProjectionErrors']['velocityRelativeL2'])} om vi varje gång komprimerar den redan kända referensbilden. När samma bas själv måste utveckla flödet blir felet {percent(snapshot_example['maximumTrajectoryErrors']['velocityRelativeL2'])}. Därmed klarar bildkompressionen 1 %-gränsen men den självständiga modellen misslyckas. Med den striktare gränsen 0,1 % på alla fyra dynamiska mått krävs minsta testade {strict['id']}, med {strict['independentRealVorticityCoefficients']} reella ω-värden och {strict['packedStateAndBasisBytes']} byte inklusive bas och medel/värme.", "",
              "### Rätt hastighet och energi kan ändå ge fel dissipationshastighet", ""]
    fine = next(c for c in result["cases"] if c["id"] == "fine_shear")
    coarse = next(c for c in fine["candidates"] if c["id"] == "dominant_initial_support")
    err = coarse["maximumTrajectoryErrors"]
    lines += [f"Det tredje fallet har en fin skjuvmod med bara 0,8 % av den grova modens hastighetsamplitud och 20 gånger högre vågtal. Att kasta den ger högst {percent(err['velocityRelativeL2'])} hastighetsfel och {percent(err['fluctuationEnergyRelative'])} energifel, men {percent(err['dissipationRateRelative'])} fel i momentan dissipationshastighet. Gradienter väger in vågtalet: D innehåller |k|² gånger hastighetsenergin. En energitröskel ensam räcker därför inte för rätt viskös energiöverföring.", "",
              "## Alla testade budgetar", ""]
    for case in result["cases"]:
        lines += [f"### {case['label']}", "", case["description"], "",
                  "| Bas | Reella ω-värden | Byte inkl bas | Max hastighetsfel | Max E-fel | Max D-fel | Slutligt H-fel | Klarar alla 1 % |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
        for row in case["candidates"]:
            err = row["maximumTrajectoryErrors"]
            lines.append(f"| {row['id']} | {row['storage']['independentRealVorticityCoefficients']} | {row['storage']['packedStateAndBasisBytes']} | {percent(err['velocityRelativeL2'])} | {percent(err['fluctuationEnergyRelative'])} | {percent(err['dissipationRateRelative'])} | {percent(err['finalIntegratedHeatRelative'])} | {'ja' if row['qualityGates']['0.01']['allIncludingFinalHeat'] else 'nej'} |")
        lines.append("")
    lines += ["## Vad lagringssiffrorna betyder", "",
              "En 64²-hastighetsbild med två Float64-komponenter använder 65 536 byte. Ett reellt virvelfält med separat medelhastighet använder 32 784 byte; för ett periodiskt, inkompressibelt 2D-flöde bestämmer virvelfält och medelhastighet hela hastigheten. Virvelfältets nollmedel ger N²−1 oberoende reella värden även om en faktisk tät array lagrar N². Med två medelhastigheter och en värmeintegral blir den teoretiska referensbudgeten N²+2 reella värden. Den jämförelsen är också relevant och redovisas i JSON. Nätet och de Galerkin-trunkerade modellernas funktionsklasser är inte identiska.", "",
              "Vi allokerar faktiskt de kompakta koefficientarrayerna, koordinaterna och medel/värmevärdena och testar exakt avkodning till det behållna tillståndet. Själva tidsintegrationen använder fortfarande täta komplexa FFT-arrayer: 65 536 byte för ω plus 16 byte medelhastighet och en värmeskalär med 8 bytes numerisk payload, utöver arbetsarrayer och objekt. Vi hävdar därför ingen uppmätt minnes- eller tidsvinst för körningen. Lagringsbudgeten avser det kodade dynamiska tillståndet och dess bas, inte hela programmet.", "",
              "## Verifiering", "",
              "| Fall | Halvt dt: max hastighetsfel | 96²: max hastighetsfel | Max relativ energibudgetrest |", "| --- | ---: | ---: | ---: |"]
    for case in result["cases"]:
        v = case["validation"]
        lines.append(f"| {case['label']} | {percent(v['timeStepRefinement']['velocityRelativeL2'])} | {percent(v['spatialCutoffRefinement']['velocityRelativeL2'])} | {v['maximumDiagnostics']['energyLedgerResidualRelative']:.3g} |")
    iv = result["inviscidValidation"]
    lines += ["", f"En separat ν=0-körning bevarar energi till relativt {iv['maximumEnergyRelativeDrift']:.3g}, enstrofi till {iv['maximumEnstrophyRelativeDrift']:.3g} och ger exakt noll integrerad viskös värme. Alla huvudkörningar kontrollerar också divergens, konjugatsymmetri, nollmedelvirvel, total icke-linjär energitransfer samt energi- och enstrofibalans direkt från högerledet. De slutna skjuvfallen jämförs med sina analytiska exponentiella lösningar.", "",
              "## Reproduktion och gränser", "", "```sh", "python experiments/flow-structure-budget.py", "```", "",
              "Fullständiga värden, referenshistorik, alla felmått, kvalitetsgränser och lagringsposter finns i [flow-structure-budget.json](flow-structure-budget.json). Skriptet avbryter om kontrollerna misslyckas.", "",
              "Detta är tre valda släta 2D-fall på en periodisk domän under tre tidsenheter. Ingen turbulens, väggmodell, temperaturutveckling, 3D-virvelsträckning, adaptiv modselektion eller universell optimalitet testas. Vi har testat två fasta basfamiljer, inte hittat det bästa möjliga sättet att beskriva varje flöde. Felgränserna gäller de angivna observationstiderna; de är inte ett matematiskt bevis för varje mellanliggande tidpunkt. Nästa mätbara fråga är om en adaptiv metod kan lägga till de moder som behövs för flöde **och gradienter**, med kostnaden för urval och rekonstruktion inkluderad.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default=str(Path(__file__).with_name("results") / "flow-structure-budget"))
    args = parser.parse_args()
    started = time.monotonic()
    cases = []
    for case in CASES:
        print(f"Running {case['id']}...", flush=True)
        result = study_case(case)
        cases.append(result)
        best = result["smallestTested"]["0.01"]["allIncludingFinalHeat"]
        print(f"PASS {case['id']}: smallest tested all-1%={best['id']}, {best['packedStateAndBasisBytes']} bytes", flush=True)
    result = {"schemaVersion": 1, "experiment": "periodic-2d-flow-structure-budget", "status": "passed",
              "command": "python experiments/flow-structure-budget.py", "parameters": PARAMETERS,
              "method": {"equation": "omega_t=-(u.grad)omega+nu*Delta(omega)",
                         "velocity": "u=(psi_y,-psi_x)+U; omega=-Delta(psi)",
                         "fourierNormalization": "numpy fft2/ifft2 norm=forward; squared coefficient sums are spatial means",
                         "dealiasing": "Strict 3*abs(kx)<N and 3*abs(ky)<N; symmetric Galerkin projection each RK4 stage",
                         "timeMethod": "Classical explicit RK4; heat integrated as H'=nu*sum(abs(omega_hat)^2) using the same stage states",
                         "qualityGate": "Maximum sampled relative velocity L2, fluctuation energy and instantaneous dissipation errors; final relative integrated heat error; 31 predetermined observations",
                         "zeroMetricConvention": "Reference E and D are positive in all main cases. D-relative error is null if reference D=0; inviscid verification instead checks invariants and exact zero heat.",
                         "selection": "Smallest encoded bytes among full initial support, the energetically dominant initial conjugate pair and square-cutoff bases; no claim of universal minimum",
                         "execution": "Dense FFT implementation; compact coefficient arrays are allocated and roundtrip-checked but not used for time stepping"},
              "cases": cases, "inviscidValidation": inviscid_check(), "analyticTriadValidation": analytic_triad_check(),
              "limitations": ["Three selected smooth periodic 2D initial conditions and a fixed finite horizon, not arbitrary 3D fluid dynamics.",
                              "Quality is checked at predetermined sample times, not certified continuously between them.",
                              "Heat is an integrated mechanical-energy ledger; no temperature PDE is solved.",
                              "Compact states do not imply sparse execution or wall-clock speedup.",
                              "Only two basis families are compared. No adaptive support search or globally minimal encoding is implemented."],
              "elapsedSecondsForReproductionOnly": round(time.monotonic() - started, 3)}
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.with_suffix(".json").write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    output.with_suffix(".md").write_text(markdown(result))
    print(f"PASS all validations. Saved {output.with_suffix('.json')} and {output.with_suffix('.md')}", flush=True)


if __name__ == "__main__":
    main()
