#!/usr/bin/env node
/**
 * One exact, deliberately limited Navier–Stokes experiment.
 *
 * v=(Umean+A(t)*sin(k*y), 0), constant density and constant pressure, periodic y.
 * The flow is incompressible. Since it is independent of x and has v_y=0,
 * (v.grad)v vanishes identically; NS reduces to du/dt = nu*d²u/dy².
 * A(t)=A0*exp(-nu*k²*t), mean momentum is conserved, and fluctuation kinetic
 * energy per unit mass is A²/4. Its lost energy becomes heat in a full energy
 * balance. This file records that ledger; it does not solve a temperature PDE.
 *
 * Grid computation: actual conservative periodic flux divergence, forward Euler,
 * nu*dt/dy² <= 0.4 (below the 1-D explicit diffusion stability limit 0.5).
 * A known one-mode model is compared only within this guaranteed ansatz.
 *
 * Run from anywhere: node /path/to/experiments/viscous-shear.mjs
 * Writes only experiments/results/viscous-shear.json beside this script.
 */
import assert from 'node:assert/strict';
import { mkdir, writeFile } from 'node:fs/promises';
import { dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const PARAMETERS = Object.freeze({
  length: 2 * Math.PI,
  waveNumber: 1,
  meanVelocity: 0.7,
  initialAmplitude: 1.2,
  density: 1,
  viscosity: 0.2,
  finalTime: 2,
  maximumDiffusionNumber: 0.4,
  gridSizes: [32, 64, 128],
});

function mean(values) {
  let total = 0;
  for (const value of values) total += value;
  return total / values.length;
}

function amplitude(values, average, dy) {
  let result = 0;
  for (let j = 0; j < values.length; j++) {
    result += (values[j] - average) * Math.sin(PARAMETERS.waveNumber * (j + 0.5) * dy);
  }
  return 2 * result / values.length;
}

function energy(values, average) {
  let total = 0;
  for (const value of values) total += (value - average) ** 2;
  return total / (2 * values.length);
}

function runCase(n, viscosity) {
  const { length, waveNumber: k, meanVelocity, initialAmplitude: a0, finalTime, maximumDiffusionNumber } = PARAMETERS;
  const dy = length / n;
  const maximumDt = viscosity > 0 ? maximumDiffusionNumber * dy * dy / viscosity : finalTime / 100;
  const steps = Math.max(1, Math.ceil(finalTime / maximumDt));
  const dt = finalTime / steps;
  const diffusionNumber = viscosity * dt / (dy * dy);
  assert.ok(diffusionNumber <= maximumDiffusionNumber + 1e-14);

  let velocity = new Float64Array(n);
  let next = new Float64Array(n);
  for (let j = 0; j < n; j++) velocity[j] = meanVelocity + a0 * Math.sin(k * (j + 0.5) * dy);
  // Only these two numbers evolve in the restricted known-mode description.
  // k, phase=0, density and domain length are fixed model metadata in both models.
  const modeState = new Float64Array([meanVelocity, a0]);
  const modeMultiplier = Math.exp(-viscosity * k * k * dt);
  const initialMean = mean(velocity);
  const initialEnergy = energy(velocity, initialMean);
  let previousEnergy = initialEnergy;
  let maximumMeanDrift = 0;
  let maximumEnergyIncrease = 0;
  let maximumAmplitudeError = 0;
  let maximumEnergyError = 0;
  let maximumHeatingDecrease = 0;
  let previousHeat = 0;
  let strictlyDecreasingEnergy = viscosity > 0;
  const history = [];

  function record(step) {
    const time = step * dt;
    const average = mean(velocity);
    const actualAmplitude = amplitude(velocity, average, dy);
    const actualEnergy = energy(velocity, average);
    const exactAmplitude = a0 * Math.exp(-viscosity * k * k * time);
    const exactEnergy = exactAmplitude ** 2 / 4;
    const heat = initialEnergy - actualEnergy;
    maximumMeanDrift = Math.max(maximumMeanDrift, Math.abs(average - initialMean));
    maximumEnergyIncrease = Math.max(maximumEnergyIncrease, actualEnergy - previousEnergy);
    maximumHeatingDecrease = Math.max(maximumHeatingDecrease, previousHeat - heat);
    maximumAmplitudeError = Math.max(maximumAmplitudeError, Math.abs(actualAmplitude - exactAmplitude));
    maximumEnergyError = Math.max(maximumEnergyError, Math.abs(actualEnergy - exactEnergy));
    if (step > 0 && viscosity > 0 && !(actualEnergy < previousEnergy)) strictlyDecreasingEnergy = false;
    previousEnergy = actualEnergy;
    previousHeat = heat;
    if (step === 0 || step === steps || step % Math.max(1, Math.round(steps / 8)) === 0) {
      history.push({ step, time, meanVelocity: average, gridAmplitude: actualAmplitude,
        analyticAmplitude: exactAmplitude, gridFluctuationEnergy: actualEnergy,
        analyticFluctuationEnergy: exactEnergy, gridEnergyLoss: heat,
        analyticHeat: a0 ** 2 / 4 - exactEnergy });
    }
    return { average, actualAmplitude, actualEnergy, exactAmplitude, exactEnergy, heat };
  }

  record(0);
  let final;
  for (let step = 1; step <= steps; step++) {
    for (let j = 0; j < n; j++) {
      const left = j === 0 ? n - 1 : j - 1;
      const right = j === n - 1 ? 0 : j + 1;
      const rightFlux = -viscosity * (velocity[right] - velocity[j]) / dy;
      const leftFlux = -viscosity * (velocity[j] - velocity[left]) / dy;
      next[j] = velocity[j] - dt * (rightFlux - leftFlux) / dy;
    }
    [velocity, next] = [next, velocity];
    modeState[1] *= modeMultiplier;
    final = record(step);
  }

  // A separate discrete eigenmode formula checks the actual loop, independently
  // of the continuum error that is expected at finite dy and dt.
  const discreteEigenvalue = 4 * Math.sin(k * dy / 2) ** 2 / (dy * dy);
  const discreteAmplitude = a0 * (1 - viscosity * dt * discreteEigenvalue) ** steps;
  let shapeRms = 0;
  let maximumInviscidChange = 0;
  for (let j = 0; j < n; j++) {
    const sine = Math.sin(k * (j + 0.5) * dy);
    shapeRms += (velocity[j] - final.average - final.actualAmplitude * sine) ** 2;
    maximumInviscidChange = Math.max(maximumInviscidChange, Math.abs(velocity[j] - (meanVelocity + a0 * sine)));
  }
  shapeRms = Math.sqrt(shapeRms / n);
  const amplitudeError = Math.abs(final.actualAmplitude - final.exactAmplitude);
  const energyError = Math.abs(final.actualEnergy - final.exactEnergy);
  const discreteLoopError = Math.abs(final.actualAmplitude - discreteAmplitude);

  assert.ok(maximumMeanDrift < 2e-12, 'periodic conservative flux must preserve mean velocity');
  assert.ok(discreteLoopError < 2e-12, 'grid loop must match the independent discrete eigenmode formula');
  assert.ok(shapeRms < 2e-12, 'linear diffusion must preserve the sampled one-mode shape');
  assert.ok(maximumEnergyIncrease < 2e-13, 'stable diffusion must not increase fluctuation energy');
  assert.ok(maximumHeatingDecrease < 2e-13, 'energy-loss ledger must not decrease');
  assert.ok(Math.abs(modeState[1] - final.exactAmplitude) < 2e-12, 'known-mode exact evolution must agree with the analytic curve');
  assert.ok(modeState[0] === meanVelocity, 'known-mode mean is constant');
  if (viscosity > 0) {
    assert.ok(strictlyDecreasingEnergy);
    assert.ok(final.heat > 0);
  } else {
    assert.equal(maximumInviscidChange, 0, 'nu=0 must leave every stored velocity exactly unchanged');
    assert.ok(Math.abs(final.actualEnergy - initialEnergy) < 2e-15);
  }

  return {
    n, viscosity, dy, dt, steps, diffusionNumber,
    initial: { meanVelocity: initialMean, fluctuationEnergy: initialEnergy, amplitude: a0,
      meanMotionEnergyPerUnitMass: initialMean ** 2 / 2,
      totalKineticEnergyPerUnitMass: initialMean ** 2 / 2 + initialEnergy },
    final: { time: finalTime, meanVelocity: final.average,
      meanMomentumDensity: PARAMETERS.density * final.average,
      gridAmplitude: final.actualAmplitude, analyticAmplitude: final.exactAmplitude,
      gridFluctuationEnergy: final.actualEnergy, analyticFluctuationEnergy: final.exactEnergy,
      meanMotionEnergyPerUnitMass: final.average ** 2 / 2,
      totalKineticEnergyPerUnitMass: final.average ** 2 / 2 + final.actualEnergy,
      gridEnergyLoss: final.heat, analyticHeat: a0 ** 2 / 4 - final.exactEnergy,
      knownModeAmplitude: modeState[1] },
    errors: { amplitudeAbsolute: amplitudeError, amplitudeRelative: amplitudeError / final.exactAmplitude,
      energyAbsolute: energyError, energyRelative: energyError / final.exactEnergy,
      maximumAmplitudeError, maximumEnergyError, maximumMeanDrift,
      discreteLoopAmplitudeError: discreteLoopError, residualOutsideKnownModeRms: shapeRms,
      maximumEnergyIncrease, maximumHeatingDecrease,
      maximumVelocityChangeWhenInviscid: viscosity === 0 ? maximumInviscidChange : null },
    checks: { meanPreserved: true, stableStep: true, discreteEigenmodeVerified: true,
      energyNonincreasing: true, strictlyDecreasingWhenViscous: viscosity > 0 ? strictlyDecreasingEnergy : null,
      inviscidStateUnchanged: viscosity === 0 ? true : null },
    storage: {
      precision: 'Float64', knownModeStoredFloats: modeState.length,
      knownModeStateBytes: modeState.byteLength,
      gridStoredFloats: velocity.length, gridStateBytes: velocity.byteLength,
      gridWorkFloatsIncludingBothBuffers: velocity.length + next.length,
      gridWorkBytesIncludingBothBuffers: velocity.byteLength + next.byteLength,
      excludes: 'Shared fixed model parameters, scalar loop variables, runtime object overhead and result history.',
    },
    history,
  };
}

const viscous = PARAMETERS.gridSizes.map(n => runCase(n, PARAMETERS.viscosity));
const inviscid = PARAMETERS.gridSizes.map(n => runCase(n, 0));
const convergence = [];
for (let i = 1; i < viscous.length; i++) {
  const previous = viscous[i - 1], current = viscous[i];
  const amplitudeRatio = previous.errors.amplitudeAbsolute / current.errors.amplitudeAbsolute;
  const energyRatio = previous.errors.energyAbsolute / current.errors.energyAbsolute;
  assert.ok(amplitudeRatio > 3.5 && amplitudeRatio < 4.5, 'combined space/time refinement should be second order in dy');
  assert.ok(energyRatio > 3.5 && energyRatio < 4.5);
  convergence.push({ fromN: previous.n, toN: current.n, amplitudeErrorRatio: amplitudeRatio,
    energyErrorRatio: energyRatio, observedAmplitudeOrder: Math.log2(amplitudeRatio),
    observedEnergyOrder: Math.log2(energyRatio) });
}

const result = {
  schemaVersion: 1,
  experiment: 'periodic-incompressible-viscous-shear',
  status: 'passed',
  command: 'node experiments/viscous-shear.mjs',
  source: 'experiments/viscous-shear.mjs',
  parameters: PARAMETERS,
  model: { velocity: 'v(x,y,t)=(Umean+A(t)*sin(k*y),0)', density: 'constant', pressure: 'constant',
    incompressibility: 'div(v)=0', advection: '(v.grad)v=0 identically',
    reducedEquation: 'du/dt=nu*d²u/dy²', exactAmplitude: 'A0*exp(-nu*k²*t)',
    fluctuationEnergyPerUnitMass: 'A(t)²/4', meanMomentumDensity: 'rho*Umean, constant',
    heatLedgerPerUnitMass: '(A0²-A(t)²)/4',
    continuumDissipationRatePerUnitMass: 'nu*mean((du/dy)²)=nu*k²*A(t)²/2',
    gridMethod: 'periodic conservative flux divergence; forward Euler; dt proportional to dy²',
    comparison: 'The exact one-mode model and grid evolve the same restricted shear-flow family.' },
  limitations: [
    'This is one exact Navier–Stokes shear solution, not a general fluid solver.',
    'The one-mode representation assumes a fixed wavenumber and phase; no compression claim for arbitrary flows.',
    'Grid energy loss includes finite-step numerical error. It approaches the analytic heat ledger under refinement.',
    'Temperature is not evolved. Density and mass are fixed by the model assumptions.',
    'The preserved uniform velocity can be nonzero: viscosity damps velocity differences, not all global motion.',
    'Quantum absorber loss removes modeled probability from a domain; this viscous energy conversion is a different mechanism.',
  ],
  viscous, inviscid, convergence,
};

const output = new URL('./results/viscous-shear.json', import.meta.url);
await mkdir(dirname(fileURLToPath(output)), { recursive: true });
await writeFile(output, JSON.stringify(result, null, 2) + '\n');
console.log('PASS periodic shear: conservative grid diffusion, exact known mode, energy decay, nu=0, mean momentum and convergence.');
for (const row of viscous) console.log(`N=${row.n}: amplitude error=${row.errors.amplitudeAbsolute.toExponential(6)}, energy error=${row.errors.energyAbsolute.toExponential(6)}, mean drift=${row.errors.maximumMeanDrift.toExponential(3)}, grid=${row.storage.gridStateBytes}B, mode=${row.storage.knownModeStateBytes}B`);
console.log('Refinement ratios:', convergence.map(row => row.amplitudeErrorRatio.toFixed(5)).join(', '));
console.log('Saved experiments/results/viscous-shear.json');
