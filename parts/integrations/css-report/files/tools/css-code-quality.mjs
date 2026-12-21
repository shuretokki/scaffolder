/** @fileoverview Print a JSON report for one compiled CSS file. */

import { readFile } from 'node:fs/promises';
import { calculate } from '@projectwallace/css-code-quality';

if (process.argv.length !== 3) {
  console.error('Usage: bun run css-report:quality <compiled.css>');
  process.exit(1);
}

const css = await readFile(process.argv[2], 'utf8');
console.log(JSON.stringify(calculate(css), null, 2));
