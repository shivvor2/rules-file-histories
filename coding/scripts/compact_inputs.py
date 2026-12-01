#!/usr/bin/env python3
"""Generate compact per-rule inputs (first-appearance diff + commit-message list).

Usage: python3 compact_inputs.py <history_dir> <rule_id> <short_hash> <out_path>
The output contains (1) all commit subjects+dates up to and including the
first-appearance commit, and (2) the full diff of the first-appearance commit.
"""
import os
import re
import sys


def main():
    history_dir, rule_id, short_hash, out_path = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    patch_path = os.path.join(history_dir, "history.patch")
    lines = open(patch_path, encoding="utf-8", errors="replace").read().splitlines(keepends=True)
    starts = [i for i, l in enumerate(lines) if re.match(r"^commit [0-9a-f]{40}", l)]
    starts.append(len(lines))
    target = next((i for i in starts if lines[i].split()[1].startswith(short_hash)), None)
    if target is None:
        sys.exit(f"commit {short_hash} not found in {patch_path}")
    end = starts[starts.index(target) + 1]
    block = "".join(lines[target:end])
    # commits.tsv is oldest-first; take rows up to and including first appearance
    rows = []
    for row in open(os.path.join(history_dir, "commits.tsv"), encoding="utf-8"):
        rows.append(row)
        if row.split("\t")[0].startswith(short_hash):
            break
    header = rows[0]
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"COMPACT INPUT for rule {rule_id} (first appearance {short_hash})\n\n")
        fh.write("=== COMMIT MESSAGES up to and including first appearance (oldest first) ===\n")
        fh.write(header)
        fh.writelines(rows[1:])
        fh.write("\n=== FULL DIFF of the first-appearance commit ===\n")
        fh.write(block)
    print(f"{out_path}: {len(rows)-1} commit messages + first-appearance diff ({len(block)} chars)")


if __name__ == "__main__":
    main()
