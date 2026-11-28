// Entry program for the news-image-20261127 bounty (Node 22, standard
// library only, no dependencies). The deliverable image sits beside this
// file as entry.png, drawn by render_front_page.py; the grader runs this
// program twice and expects identical bytes at /output/entry.png both
// times, so all it does is copy the file, byte for byte — no network, no
// clock and no randomness involved.
//
// Local dry run:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
copyFileSync(join(here, "entry.png"), join(targetDir, "entry.png"));
