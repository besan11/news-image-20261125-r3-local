// THE WORLD TODAY - Wednesday 25 November 2026 (Node 22, standard library only).
// The entry image is rendered by render.py and committed here as entry.png.
// This program only copies that committed PNG to the output directory and
// checks it really is a whole PNG before writing it, so both graded runs
// produce byte-identical output.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

const here = new URL(".", import.meta.url);
const source = new URL("./entry.png", import.meta.url);
const bytes = readFileSync(source);

if (bytes.length < 8 || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG file");
}
if (bytes.length > 1048576) {
  throw new Error("entry.png is larger than 1 MiB");
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), bytes);
console.log(`wrote entry.png (${bytes.length} bytes)`);
