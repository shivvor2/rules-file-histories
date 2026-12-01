#!/usr/bin/env python3
"""Prepare Track B batches from a Track A discovery.json.

Usage: python3 prepare_batches.py <history_dir> <discovery.json> <out_root> [rules_per_batch]
Writes <out_root>/batchNN/<ID>.patch and <ID>_loosening.patch (when needed),
and prints a per-batch task spec for dispatching flag children.
"""
import json
import os
import re
import sys


def main():
    history_dir, discovery_path, out_root = sys.argv[1], sys.argv[2], sys.argv[3]
    per_batch = int(sys.argv[4]) if len(sys.argv) > 4 else 10
    discovery = json.load(open(discovery_path))
    lines = open(os.path.join(history_dir, "history.patch"), encoding="utf-8", errors="replace").read().splitlines(keepends=True)
    starts = [i for i, l in enumerate(lines) if re.match(r"^commit [0-9a-f]{40}", l)]

    def trunc(short, out_path):
        target = next((i for i in starts if lines[i].split()[1].startswith(short)), None)
        if target is None:
            print(f"  WARN commit {short} not found for {out_path}")
            return False
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("".join(lines[target:]))
        return True

    rules = discovery["rules"]
    for b, start in enumerate(range(0, len(rules), per_batch), 1):
        batch = rules[start:start + per_batch]
        bdir = os.path.join(out_root, f"batch{b:02d}")
        os.makedirs(bdir, exist_ok=True)
        spec_lines = []
        print(f"BATCH {b:02d} ({len(batch)} rules) -> {bdir}")
        for rule in batch:
            rid = rule["rule_id"]
            short = rule["first_appearance"]["hash"][:7]
            trunc(short, os.path.join(bdir, rid + ".patch"))
            line = f"{rid} | first {short} ({rule['first_appearance'].get('date', '')}) | {rule['text']}"
            spec_lines.append(line)
            print(f"  {rid} | first {short} | {rule['text'][:70]}")
            for ev in rule.get("loosening_events", []):
                lh = ev["hash"][:7]
                trunc(lh, os.path.join(bdir, rid + "_loosening.patch"))
                spec_lines.append(f"  {rid} LOOSENING at {lh} ({ev.get('date', '')}): {ev['what_changed']}")
                print(f"     loosening {lh}: {ev['what_changed'][:70]}")
        with open(os.path.join(bdir, "SPEC.txt"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(spec_lines) + "\n")


if __name__ == "__main__":
    main()
