#!/usr/bin/env python3
"""Assemble machine worksheets (mock format) from discovery.json + pass1 batches.

Usage: python3 assemble_worksheet.py <machine_dir> <file_key>
Reads <machine_dir>/<file_key>/discovery.json and pass1_batch*.jsonl,
writes <machine_dir>/worksheets/<file_key>.md (quarantined).
"""
import glob
import json
import os
import sys


def load_flags(file_dir):
    flags = {}
    for path in sorted(glob.glob(os.path.join(file_dir, "pass1_batch*.jsonl"))):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if line:
                rec = json.loads(line)
                flags[rec["rule_id"]] = rec
    return flags


def ec_cell(rec):
    if not rec:
        return "UN coded"
    ec = rec.get("empty_compliance", "?")
    part = rec.get("ec_deciding_part", "")
    return f"{ec} ({part})" if part else ec


def ul_cell(rec):
    if not rec:
        return "UN coded"
    ul = rec.get("unchecked_loosening", "?")
    ev = rec.get("ul_evidence_class", "")
    return f"{ul} ({ev})" if ev and ev != "NA" else ul


def main():
    machine_dir, key = sys.argv[1], sys.argv[2]
    file_dir = os.path.join(machine_dir, key)
    d = json.load(open(os.path.join(file_dir, "discovery.json")))
    flags = load_flags(file_dir)
    out = []
    out.append(f"# Machine worksheet — {d.get('source_id', key)}")
    out.append("Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes\n")
    out.append("## Pass 1 — Rules: flags and purpose (chronological, first appearance)\n")
    out.append("| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |")
    out.append("|---|---|---|---|---|---|")
    for r in d["rules"]:
        rid = r["rule_id"]
        rec = flags.get(rid)
        commit = f"{r['first_appearance']['hash'][:7]} ({r['first_appearance'].get('date', '')})"
        text = '"' + r["text"].replace("\n", " ") + '"'
        purpose = rec.get("purpose_stated", "?") if rec else "UN coded"
        out.append(f"| {rid} | {commit} | {text} | {ec_cell(rec)} | {purpose} | {ul_cell(rec)} |")
    out.append("\n## Pass 2 — Repair episodes (five codes)\n")
    out.append("| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |")
    out.append("|---|---|---|---|---|---|---|---|")
    for e in d.get("episodes", []):
        c1 = f"{e.get('code1_function', '?')}: {e.get('code1_holder', '?')}"
        if e.get("code1_transition"):
            c1 += f" ({e['code1_transition']})"
        c2 = e.get("code2_repair_move", "?")
        if e.get("code2_qualifiers"):
            c2 += " (" + ", ".join(e["code2_qualifiers"]) + ")"
        c3 = e.get("code3_trigger", "?")
        if e.get("code3_source"):
            c3 += f" ({e['code3_source']})"
        resp = f"{e['response']['hash'][:7]} ({e['response'].get('date', '')})"
        quals = ", ".join(e.get("episode_qualifiers", [])) or "—"
        label = f"{e['episode_id']}: {e.get('trigger', {}).get('stated', '')[:60]}"
        out.append(f"| {label} | {resp} | {c1} | {c2} | {c3} | {e.get('code4_driver', '?')} | {e.get('code5_reason', '?')} | {quals} |")
    out.append("\n## Pass 3 — Outcomes (full history)\n")
    out.append("| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |")
    out.append("|---|---|---|---|---|")
    for o in d.get("outcomes", []):
        commit = f"{o['commit']['hash'][:7]} ({o['commit'].get('date', '')})" if o.get("commit") else "—"
        out.append(f"| {o['rule_id']} | {o['type']} | {commit} | {o.get('commits_to_event', '—')} | {o.get('days_to_event', '—')} |")
    os.makedirs(os.path.join(machine_dir, "worksheets"), exist_ok=True)
    path = os.path.join(machine_dir, "worksheets", key + ".md")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")
    print(f"{path}: {len(d['rules'])} rules, {len(d.get('episodes', []))} episodes, {len(d.get('outcomes', []))} outcomes, {len(flags)} flag records")


if __name__ == "__main__":
    main()
