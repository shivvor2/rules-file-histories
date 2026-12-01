#!/usr/bin/env python3
"""Cut a history patch at a rule's first-appearance commit (P6 truncated input).

history.patch is in git log order (newest first). The P6 input is every commit
up to and including the first-appearance commit, i.e. from that commit's block
to the end of the file (older commits come after it in the file).

Usage: python3 truncate_patch.py <history_dir> <short_hash> <out_path>
"""
import os
import re
import sys


def main():
    history_dir, short_hash, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    patch_path = os.path.join(history_dir, "history.patch")
    lines = open(patch_path, encoding="utf-8", errors="replace").read().splitlines(keepends=True)
    starts = [i for i, l in enumerate(lines) if re.match(r"^commit [0-9a-f]{40}", l)]
    target = None
    for i in starts:
        if lines[i].split()[1].startswith(short_hash):
            target = i
            break
    if target is None:
        sys.exit(f"commit {short_hash} not found in {patch_path}")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("".join(lines[target:]))
    n_commits = sum(1 for l in lines[target:] if re.match(r"^commit [0-9a-f]{40}", l))
    print(f"{out_path}: truncated at {short_hash} ({n_commits} commits included)")


if __name__ == "__main__":
    main()
