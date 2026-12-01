#!/usr/bin/env python3
"""Script-assisted discovery pre-filter: extract added instruction-lines with commit metadata.

Usage: python3 extract_candidates.py <history_dir> <out_json>
Emits a JSON list of commits (oldest first), each with hash, date, subject,
and the added lines that look like agent instructions (imperative/bullet form).
"""
import json
import os
import re
import sys

IMPERATIVE = re.compile(
    r"^(?:[-*+]\s+|\d+\.\s+)?(?:"
    r"do|don't|do not|never|always|must|should|use|run|add|keep|avoid|stop|check|ask|"
    r"write|read|update|create|make|ensure|verify|test|build|fix|remove|delete|include|"
    r"exclude|document|comment|name|stage|commit|push|inspect|prefer|require|follow|"
    r"report|state|mention|record|set|place|limit|allow|consider|review|confirm|"
    r"validate|track|preserve|maintain|continue|implement|apply|choose|define|describe|"
    r"explain|provide|suggest|handle|address|resolve|prevent|protect|block|accept|"
    r"approve|assign|invoke|call|execute|install|configure|enable|disable|change|modify|"
    r"edit|revise|refactor|rename|move|copy|merge|split|link|reference|cite|summarize|"
    r"translate|format|wrap|sort|group|tag|mark|flag|focus|target|serve|support|help|"
    r"guide|learn|analyze|evaluate|calculate|count|compare|separate|customize|adapt|"
    r"optimize|improve|strengthen|tighten|loosen|reduce|increase|maximize|minimize|"
    r"eliminate|clean|reset|restore|revert|retry|repeat|correct|repair|patch|debug|"
    r"trace|monitor|observe|audit|examine|investigate|explore|search|find|detect|"
    r"identify|note|see|look|scan|study|understand|interpret|infer|conclude|think|"
    r"judge|rate|rank|arrange|organize|structure|design|plan|outline|draft|map|"
    r"represent|indicate|specify|detail|enumerate|list|index|register|log|report|"
    r"clarify|declare|assert|claim|justify|certify|prove|demonstrate|show|establish|"
    r"refer|direct|lead|send|transfer|pass|deliver|present|offer|supply|equip|"
    r"prepare|coordinate|manage|govern|control|instruct|teach|coach|educate|practice|"
    r"qualify|empower|permit"
    r")\b",
    re.IGNORECASE,
)


def main():
    history_dir, out_json = sys.argv[1], sys.argv[2]
    text = open(os.path.join(history_dir, "history.patch"), encoding="utf-8", errors="replace").read()
    commits = []
    for block in re.split(r"(?m)^(?=commit [0-9a-f]{40})", text):
        m = re.match(r"commit ([0-9a-f]{40})\nAuthor: (.*?)\nDate:   ([^\n]+)\n\n((?:    .*\n|\n)*)", block)
        if not m:
            continue
        sha, author, date, msg = m.group(1), m.group(2), m.group(3), m.group(4)
        subject = " ".join(msg.split())
        added = []
        for line in block.splitlines():
            if line.startswith("+") and not line.startswith("+++"):
                content = line[1:].strip()
                if len(content) > 12 and IMPERATIVE.match(content):
                    added.append(content)
        if added:
            commits.append({"hash": sha, "date": date.strip(), "author": author.strip(), "subject": subject, "added": added})
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(commits, fh, indent=1, ensure_ascii=False)
    total = sum(len(c["added"]) for c in commits)
    print(f"{out_json}: {len(commits)} commits with {total} candidate instruction lines")


if __name__ == "__main__":
    main()
