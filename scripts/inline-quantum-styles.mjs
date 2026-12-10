#!/usr/bin/env node
// Keep the lab styled even when a separate stylesheet request fails.
// Edit docs/quantum3d.css, then run this script before publishing.
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const htmlPath = fileURLToPath(new URL('../docs/quantum3d.html', import.meta.url));
const cssPath = fileURLToPath(new URL('../docs/quantum3d.css', import.meta.url));
const start = '  <!-- BEGIN embedded quantum3d.css; update with node scripts/inline-quantum-styles.mjs -->';
const end = '  <!-- END embedded quantum3d.css -->';
const css = readFileSync(cssPath, 'utf8').trimEnd();
if (/<\/style\b/i.test(css)) throw new Error('Stylesheet contains an HTML style terminator.');
const block = `${start}\n  <style>\n${css}\n  </style>\n${end}`;
const html = readFileSync(htmlPath, 'utf8');
const first = html.indexOf(start);
const last = html.indexOf(end);
let updated;
if (first >= 0 && last >= first) {
  updated = html.slice(0, first) + block + html.slice(last + end.length);
} else if (first < 0 && last < 0) {
  const link = '  <link rel="stylesheet" href="quantum3d.css">';
  if (!html.includes(link)) throw new Error('No stylesheet link or embedded-style markers found.');
  updated = html.replace(link, block);
} else {
  throw new Error('Incomplete embedded-style markers.');
}
if (process.argv.includes('--check')) {
  if (updated !== html) {
    console.error('Embedded styles are stale. Run node scripts/inline-quantum-styles.mjs.');
    process.exitCode = 1;
  } else {
    console.log('PASS: embedded lab styles match docs/quantum3d.css.');
  }
} else if (updated !== html) {
  writeFileSync(htmlPath, updated);
  console.log('Updated the embedded lab styles.');
} else {
  console.log('Embedded lab styles are already up to date.');
}
