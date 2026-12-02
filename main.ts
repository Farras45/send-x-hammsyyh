// send-x-hammsyyh — entry program for the make.fun bounty "Send X to @hammsyyh_"
// (Node 22, standard library only).
//
// The entry itself is the X post: a short video recommending people follow
// @hammsyyh_ for AI agents, Web3 and crypto insights, posted natively on X
// from a public account. POST.json at the repository root names that post:
// {"url": "https://x.com/<handle>/status/<id>"}.
//
// All this program has to do is copy POST.json from the repository root to
// /output, where the gate reads it. Nothing it writes about the post is
// scored — the house reads the post itself. Deterministic: no network, no
// clock, no files outside the repository; two runs write the same bytes.
//
// Outside the grader's container, MAKEFUN_BOT_DIR and MAKEFUN_OUTPUT_DIR
// stand in for /bot and /output:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

// The output directory itself must survive: only its contents are cleared.
mkdirSync(OUTPUT_DIR, { recursive: true });
for (const name of readdirSync(OUTPUT_DIR)) {
  rmSync(join(OUTPUT_DIR, name), { recursive: true, force: true });
}

const source = join(BOT_DIR, 'POST.json');
if (!existsSync(source)) {
  console.error(`POST.json not found in ${BOT_DIR}`);
  process.exit(1);
}

copyFileSync(source, join(OUTPUT_DIR, 'POST.json'));

// Read the copy back: it must still be a JSON object naming a post URL.
// A truncated or mistyped copy fails loudly here instead of at the gate.
const copied = JSON.parse(readFileSync(join(OUTPUT_DIR, 'POST.json'), 'utf8')) as unknown;
if (typeof copied !== 'object' || copied === null || Array.isArray(copied)
  || typeof (copied as { url?: unknown }).url !== 'string'
  || !((copied as { url: string }).url.startsWith('https://'))) {
  console.error('POST.json copy is not a JSON object with a string url');
  process.exit(1);
}
