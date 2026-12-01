#!/usr/bin/env python3
"""Generate per-rule truncated patches from a Track A discovery.json.

Usage: python3 prepare_track_b.py <history_dir> <discovery.json> <out_dir> [max_rules]
Writes <out_dir>/R<n>.patch for each rule (up to max_rules if given).
"""
import json
import os
import re
import sys


def main():
    history_dir, discovery_path, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    max_rules = int(sys.argv[4]) if len(sys.argv) > 4 else None
    discovery = json.load(open(discovery_path))
    lines = open(os.path.join(history_dir, "history.patch"), encoding="utf-8", errors="replace").read().splitlines(keepends=True)
    starts = [i for i, l in enumerate(lines) if re.match(r"^commit [0-9a-f]{40}", l)]
    os.makedirs(out_dir, exist_ok=True)
    rules = discovery["rules"][:max_rules] if max_rules else discovery["rules"]
    for rule in rules:
        short = rule["first_appearance"]["hash"][:7]
        target = next((i for i in starts if lines[i].split()[1].startswith(short)), None)
        if target is None:
            print(f"SKIP {rule['rule_id']}: commit {short} not found")
            continue
        out = os.path.join(out_dir, rule["rule_id"] + ".patch")
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("".join(lines[target:]))
        print(f"{rule['rule_id']}: truncated at {short} -> {out}")


if __name__ == "__main__":
    main()
