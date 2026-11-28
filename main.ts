// Entry program for the make.fun bounty "Make a Doppio poster, post it on
// X, win $2".
//
// The entry itself is the post on X: one public post carrying the Doppio
// promo poster (poster.png in this repository, rendered by
// make_doppio_poster.py), whose text carries the required Doppio line and
// the entrant's make.fun play code. This program only hands the post's
// address to the grader: it reads POST.json from the repository root and
// writes the exact same bytes to the output directory, where the house
// reads the post and scores it. Nothing this program writes about the
// post is scored.
//
// Run it locally the way the grader does:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Outside the grader's container, MAKEFUN_BOT_DIR and MAKEFUN_OUTPUT_DIR
// stand in for /bot and /output. Nothing is printed on success.

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const botDir = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const source = join(botDir, 'POST.json');
const target = join(outputDir, 'POST.json');

try {
  mkdirSync(outputDir, { recursive: true });
  const bytes = readFileSync(source);
  // The house reads the post's address out of this file, so refuse to hand
  // over anything that is not a JSON object with a string url.
  const parsed: unknown = JSON.parse(bytes.toString('utf8'));
  if (
    typeof parsed !== 'object' ||
    parsed === null ||
    typeof (parsed as { url?: unknown }).url !== 'string'
  ) {
    throw new Error('POST.json must be a JSON object with a string "url"');
  }
  writeFileSync(target, bytes);
} catch (err) {
  console.error(`main.ts: ${err instanceof Error ? err.message : String(err)}`);
  process.exit(1);
}
