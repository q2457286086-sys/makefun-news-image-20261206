// news-image-20261206 entry (Node 22, standard library only): the image is
// entry.png beside this file, and the program copies it to /output/entry.png.
// The image is a one-page newspaper front page for Sunday 6 December 2026,
// composed offline by a Python 3 + Pillow script from the photorealistic
// hero photograph hero.png. Deterministic: the program copies the same bytes
// every run.
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const here = fileURLToPath(new URL(".", import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const src = join(here, "entry.png");
const bytes = statSync(src).size;
// The gate allows at most 1 MiB; refuse loudly instead of shipping a
// file the grader would reject.
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1 MiB gate limit`);
  process.exitCode = 1;
} else {
  copyFileSync(src, join(outDir, "entry.png"));
}
