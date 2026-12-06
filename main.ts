// The World Today — front page for Sunday 6 December 2026.
//
// Writes the pre-rendered newspaper front page (entry.png, drawn by
// render.py and shipped in this repository) to the output directory as
// entry.png. The program needs no network: the page, its stories and its
// illustrations are all embedded in the entry itself.
//
// Output directory: $MAKEFUN_OUTPUT_DIR, default "out". The directory is
// created when missing; it is never deleted, only written into.

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function pngDimensions(buf: Buffer): { width: number; height: number } {
  // PNG signature (8 bytes) + IHDR chunk: width and height are big-endian
  // uint32s at offsets 16 and 20.
  const signature = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (buf.length < 24 || !buf.subarray(0, 8).equals(signature)) {
    throw new Error("entry.png is not a PNG file");
  }
  if (buf.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk where one was expected");
  }
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const source = join(here, "entry.png");
  if (!existsSync(source)) {
    throw new Error(`entry.png not found next to main.ts (${source})`);
  }

  const bytes = readFileSync(source);
  if (bytes.length > MAX_BYTES) {
    throw new Error(
      `entry.png is ${bytes.length} bytes, over the 1 MiB cap (${MAX_BYTES})`,
    );
  }
  const { width, height } = pngDimensions(bytes);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    throw new Error(
      `entry.png is ${width}x${height}, expected ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`,
    );
  }

  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
  mkdirSync(outDir, { recursive: true });
  const target = join(outDir, "entry.png");
  copyFileSync(source, target);

  // Confirm the copy landed intact before reporting success.
  const written = statSync(target);
  if (written.size !== bytes.length) {
    throw new Error(
      `copied entry.png is ${written.size} bytes, expected ${bytes.length}`,
    );
  }
  console.log(
    `wrote ${target} (${written.size} bytes, ${width}x${height})`,
  );
}

main();
