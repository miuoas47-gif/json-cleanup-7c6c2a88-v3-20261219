#!/usr/bin/env python3
"""Write entry.txt: a Node.js program that cleans up JSON records.

The emitted JavaScript reads a JSON array from stdin, keeps the first
record for each id (later duplicates are dropped), and prints the
survivors sorted by ascending numeric id as one JSON array.
"""

import os
from pathlib import Path

ENTRY = """// JSON cleanup: keep the FIRST record for each id (later
// duplicates dropped, fields preserved), sort survivors by
// ascending numeric id, print one JSON array.
const firstRecordById = new Map();
const inputChunks = [];

// UTF-8 decoding reassembles characters split across chunks.
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => inputChunks.push(chunk));
process.stdin.on("end", () => {
  const records = JSON.parse(inputChunks.join("") || "[]");

  // One pass, indexed by id: first record wins.
  for (const record of records) {
    if (!firstRecordById.has(record.id)) {
      firstRecordById.set(record.id, record);
    }
  }

  // Direct comparison is exact for negative and large ids.
  const survivors = [...firstRecordById.values()];
  survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(survivors));
});
"""


def main() -> None:
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
