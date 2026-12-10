#!/usr/bin/env node
/** Temporary binary snapshots of the actual lab model, consumed by wave-structure-budget.py. */
import fs from 'node:fs';
import path from 'node:path';
import { buildGeometry, createInitialState, stepReference } from '../docs/quantum3d-model.js';

const options = Object.fromEntries(process.argv.slice(2).map(s => s.replace(/^--/, '').split('=')));
if (!options.out) throw new Error('Provide --out=<temporary-directory>.');
const n = Number(options.n || 32), dt = Number(options.dt || 0.06);
const times = [0, 24, 48, 72];
if (!Number.isInteger(n) || n < 8 || n > 64 || !(dt > 0)) throw new Error('Invalid size or timestep.');
fs.mkdirSync(options.out, { recursive: true });
const cases = [
  { id: 'symmetric', label: 'Symmetrisk dubbelspalt', sourceOffsetZ: 0, phaseTiltZ: 0 },
  { id: 'asymmetric', label: 'Flyttad och faslutad källa', sourceOffsetZ: 8, phaseTiltZ: 0.14 },
];
const metadata = { n, dt, times, axes: 'z,y,x,channel; x is contiguous', channelOrder: ['real', 'imaginary', 'detected', 'escaped'], cases: [] };
function saveArray(name, a) {
  fs.writeFileSync(path.join(options.out, name), Buffer.from(a.buffer, a.byteOffset, a.byteLength));
  return name;
}
for (const item of cases) {
  const config = { n, mode: 'complex', experiment: 'double', wavelength: 12, sourceOffsetZ: item.sourceOffsetZ, phaseTiltZ: item.phaseTiltZ, absorbers: true };
  const g = buildGeometry(config), state = createInitialState(config, g);
  const row = { ...item, config: g.config, h: g.h, maskFile: saveArray(`${item.id}-mask.u8`, g.mask), snapshots: [] };
  let step = 0;
  for (const t of times) {
    const target = Math.round(t / dt);
    if (Math.abs(target * dt - t) > 1e-10) throw new Error('Snapshot times must be integer multiples of dt.');
    stepReference(state, g, dt, 'complex', target - step);
    step = target;
    row.snapshots.push({ t, file: saveArray(`${item.id}-${t}.f64`, state) });
  }
  metadata.cases.push(row);
  console.log(`Exported ${item.id}: ${n}^3, dt=${dt}, t=${times.join(',')}`);
}
fs.writeFileSync(path.join(options.out, 'metadata.json'), JSON.stringify(metadata, null, 2) + '\n');
