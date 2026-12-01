// Tiny Robot Coffee Buddy — @syukuran entry
// u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f
//
// Entrypoint for the grader (Node 22, standard library only).
//
// The picture itself is rendered offline by draw.py (Pillow, fully
// deterministic: no network, no clock, no randomness) and committed here
// as entry.png. All this program does is place that file where the
// grader expects it, so the two grading runs produce identical bytes.
//
// Usage (outside the grader sandbox):
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const repoRoot = dirname(fileURLToPath(import.meta.url));
const destination = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(destination, { recursive: true });
copyFileSync(resolve(repoRoot, 'entry.png'), resolve(destination, 'entry.png'));
