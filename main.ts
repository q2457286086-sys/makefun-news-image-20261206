// The World Today — Sunday 6 December 2026 (news-image-20261206).
// Entry point (Node 22, standard library only). The deliverable is the
// one-page newspaper front page in entry.png beside this file; this
// program places it where the grader expects it.
//
// Behaviour:
//   * reads entry.png from this directory,
//   * refuses to ship it if it is over the 1 MiB gate (the grader would
//     reject an oversize file, so fail loudly here instead),
//   * otherwise copies the exact bytes to the output directory.
// The copy is byte-for-byte, so the program is deterministic: the same
// bytes go out on every run.
//
// The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
// To try it outside the grader's container:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const ONE_MIB = 1024 * 1024;

function fail(message) {
  console.error(message);
  process.exitCode = 1;
}

function main() {
  const here = fileURLToPath(new URL(".", import.meta.url));
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  const source = join(here, "entry.png");

  let size;
  try {
    size = statSync(source).size;
  } catch {
    fail(`entry.png is missing from ${here}`);
    return;
  }

  if (size > ONE_MIB) {
    fail(`entry.png is ${size} bytes, over the 1 MiB gate limit`);
    return;
  }

  mkdirSync(outDir, { recursive: true });
  copyFileSync(source, join(outDir, "entry.png"));
}

main();
