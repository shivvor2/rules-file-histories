#!/usr/bin/env python3
"""Render per-file line-count-over-time charts for the 40 study files.

Deterministic: file length after commit i = sum of (added - removed) lines
over commits 1..i, from the sanitized history.patch. No network, no clock.
Output: analysis/charts/<owner>/<file-id>.png
"""
import csv
import datetime
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO_ROOT, parse_patch  # noqa: E402


def main():
    rows = list(csv.DictReader(open(os.path.join(REPO_ROOT, "manifest.csv"), encoding="utf-8")))
    targets = [r for r in rows if r["stage"] in ("deep_read", "test") and r["history_dir"]]
    outdir = os.path.join(REPO_ROOT, "analysis", "charts")
    for r in targets:
        commits = parse_patch(open(os.path.join(REPO_ROOT, r["history_dir"], "history.patch"), encoding="utf-8").read())
        dates, lengths, total = [], [], 0
        for c in commits:
            total += c.added - c.removed
            try:
                d = datetime.datetime.strptime(c.date[:19], "%Y-%m-%d %H:%M:%S")
            except ValueError:
                d = datetime.datetime.strptime(c.date[:10], "%Y-%m-%d")
            dates.append(d)
            lengths.append(total)
        if not dates:
            continue
        od = os.path.join(outdir, r["owner"])
        os.makedirs(od, exist_ok=True)
        fig, ax = plt.subplots(figsize=(8, 3), dpi=150)
        ax.step(dates, lengths, where="post", color="#1f77b4", linewidth=1.4)
        ax.set_title(f"{r['repo']} — {r['path']}", fontsize=9)
        ax.set_ylabel("Lines in rules file", fontsize=8)
        ax.tick_params(labelsize=7)
        ax.grid(alpha=0.25)
        fig.autofmt_xdate()
        fig.tight_layout()
        fig.savefig(os.path.join(od, r["file_id"] + ".png"))
        plt.close(fig)
    print(f"charts written for {len(targets)} files under analysis/charts/")


if __name__ == "__main__":
    main()
