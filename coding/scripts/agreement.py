#!/usr/bin/env python3
"""Human vs machine agreement for HSE524 coding.

Matches rules by first-appearance commit + normalized text (never rule ID),
episodes by response commit. Computes per-field agreement and Cohen's kappa.
Usage: python3 agreement.py            (reads human worksheets from coding/human/)
"""
import csv
import glob
import json
import os
import re
import sys

ROOT = "/home/markl/.hermes/tmp/hse524/coding"
MACHINE = os.path.join(ROOT, "machine")
HUMAN = os.path.join(ROOT, "human")
OUT = "/home/markl/.hermes/tmp/hse524/results"


def norm_text(s):
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def fragments(text):
    parts = re.split(r"\n?\s*\.\.\.\s*\n?", text or "")
    return [p for p in (norm_text(x) for x in parts) if len(p) >= 20]


def norm_val(v, na=""):
    v = (v or "").strip()
    return na if not v else v


def yn(v):
    return {"YES": "Y", "NO": "N", "": ""}.get((v or "").strip().upper(), (v or "").strip().upper())


def machine_dir_for(file_key):
    parts = file_key.split("/")
    for cand in (parts[1], parts[0] + "-" + parts[1]):
        if os.path.isdir(os.path.join(MACHINE, cand)):
            return cand
    return None


def load_machine(d):
    disc = json.load(open(os.path.join(MACHINE, d, "discovery.json")))
    flags = {}
    for f in glob.glob(os.path.join(MACHINE, d, "pass1_batch*.jsonl")):
        for line in open(f):
            if line.strip():
                r = json.loads(line)
                flags[r["rule_id"]] = r
    rules = []
    for r in disc["rules"]:
        fl = flags.get(r["rule_id"], {})
        rules.append({
            "id": r["rule_id"],
            "hash": r["first_appearance"]["hash"],
            "text": r["text"],
            "norm": norm_text(r["text"]),
            "ec": yn(fl.get("empty_compliance")),
            "ecPart": norm_val(fl.get("ec_deciding_part")),
            "purpose": yn(fl.get("purpose_stated")),
            "ul": norm_val(fl.get("unchecked_loosening"), "NA"),
            "ulEvidence": norm_val(fl.get("ul_evidence_class"), "NA"),
        })
    eps = {}
    for e in disc.get("episodes", []):
        h = e["response"]["hash"]
        eps.setdefault(h, []).append({
            "fn": e.get("code1_function", ""),
            "holder": e.get("code1_holder", ""),
            "move": e.get("code2_repair_move", ""),
            "trigger": e.get("code3_trigger", ""),
            "driver": e.get("code4_driver", ""),
            "reason": e.get("code5_reason", ""),
        })
    outcomes = {}
    for o in disc.get("outcomes", []):
        outcomes[o["rule_id"]] = o
    return rules, eps, outcomes


def load_human(path):
    w = json.load(open(path))
    rules = []
    for r in w["rules"]:
        rules.append({
            "id": r["id"],
            "hash": r["commit"]["h"],
            "text": r["text"],
            "frags": fragments(r["text"]),
            "norm": norm_text(r["text"]),
            "ec": yn(r.get("ec")),
            "ecPart": norm_val(r.get("ecPart")),
            "purpose": yn(r.get("purpose")),
            "ul": norm_val(r.get("ul"), "NA"),
            "ulEvidence": norm_val(r.get("ulEvidence"), "NA"),
        })
    eps = {}
    for e in w.get("episodes", []):
        if not e.get("done"):
            continue
        h = e["commit"]["h"]
        eps.setdefault(h, []).append({
            "fn": e["c1"].get("fn", ""),
            "holder": e["c1"].get("holder", ""),
            "move": e["c2"].get("move", ""),
            "trigger": e["c3"].get("val", ""),
            "driver": e.get("c4", ""),
            "reason": e["c5"].get("val", ""),
        })
    outcomes = {}
    for o in w.get("outcomes", []):
        outcomes.setdefault(o["rule"], []).append(o)
    return w["fileKey"], rules, eps, outcomes


def match_rules(hrules, mrules):
    by_hash = {}
    for m in mrules:
        by_hash.setdefault(m["hash"], []).append(m)
    pairs, human_only, granularity = [], [], {}
    for h in hrules:
        cands = by_hash.get(h["hash"], [])
        matched = []
        for m in cands:
            if not h["frags"]:
                continue
            if all(f in m["norm"] for f in h["frags"]):
                matched.append(m)
            elif h["norm"] and (h["norm"] in m["norm"] or m["norm"] in h["norm"]):
                matched.append(m)
        if not matched:
            human_only.append(h)
        else:
            best = max(matched, key=lambda m: len(m["norm"]))
            pairs.append((h, best))
            if len(matched) > 1:
                granularity[h["id"]] = f"1:{len(matched)}"
    matched_m = {m["id"] for _, m in pairs}
    machine_only = [m for m in mrules if m["id"] not in matched_m]
    return pairs, human_only, machine_only, granularity


def kappa(pairs):
    if not pairs:
        return None
    cats = sorted({a for a, _ in pairs} | {b for _, b in pairs})
    n = len(pairs)
    po = sum(1 for a, b in pairs if a == b) / n
    pa = {c: sum(1 for a, _ in pairs if a == c) / n for c in cats}
    pb = {c: sum(1 for _, b in pairs if b == c) / n for c in cats}
    pe = sum(pa[c] * pb[c] for c in cats)
    if pe == 1:
        return None
    return (po - pe) / (1 - pe)


FIELDS = ["ec", "ecPart", "purpose", "ul", "ulEvidence"]
EFIELDS = ["fn", "holder", "move", "trigger", "driver", "reason"]


def main():
    os.makedirs(OUT, exist_ok=True)
    report = []
    dis_rows = []
    all_pairs = {f: [] for f in FIELDS}
    all_epairs = {f: [] for f in EFIELDS}
    totals = {"rules_human": 0, "rules_machine": 0, "matched": 0,
              "human_only": 0, "machine_only": 0, "episodes_human": 0, "episodes_machine": 0,
              "episodes_matched": 0}
    for path in sorted(glob.glob(os.path.join(HUMAN, "*.json"))):
        file_key, hrules, heps, hout = load_human(path)
        d = machine_dir_for(file_key)
        if not d:
            report.append(f"SKIP {file_key}: no machine dir")
            continue
        mrules, meps, mout = load_machine(d)
        pairs, human_only, machine_only, gran = match_rules(hrules, mrules)
        report.append(f"\n## {d} (human: {os.path.basename(path)})")
        report.append(f"Rules: human {len(hrules)}, machine {len(mrules)}, matched {len(pairs)}, "
                      f"human-only {len(human_only)}, machine-only {len(machine_only)}"
                      + (f", 1:N matches {gran}" if gran else ""))
        totals["rules_human"] += len(hrules)
        totals["rules_machine"] += len(mrules)
        totals["matched"] += len(pairs)
        totals["human_only"] += len(human_only)
        totals["machine_only"] += len(machine_only)
        for f in FIELDS:
            fp = [(h[f], m[f]) for h, m in pairs if h[f] and m[f]]
            all_pairs[f].extend((d, *p) for p in fp)
            if fp:
                agree = sum(1 for a, b in fp if a == b)
                k = kappa(fp)
                report.append(f"  {f}: n={len(fp)}, agree {agree}/{len(fp)} = {agree/len(fp):.2f}"
                              + (f", kappa {k:.2f}" if k is not None else ", kappa n/a"))
                for (h, m), (a, b) in zip(pairs, fp):
                    if a != b:
                        dis_rows.append([d, h["id"], m["id"], f, a, b,
                                         h["text"][:120].replace("\n", " ")])
        he_n = sum(len(v) for v in heps.values())
        me_n = sum(len(v) for v in meps.values())
        totals["episodes_human"] += he_n
        totals["episodes_machine"] += me_n
        matched_e = 0
        for h, hlist in heps.items():
            mlist = meps.get(h, [])
            for he, me in zip(hlist, mlist):
                matched_e += 1
                for f in EFIELDS:
                    if he[f] and me[f]:
                        all_epairs[f].append((d, he[f], me[f]))
                        if he[f] != me[f]:
                            dis_rows.append([d, f"E@{h[:7]}", "", f, he[f], me[f], ""])
        totals["episodes_matched"] += matched_e
        report.append(f"  Episodes: human {he_n}, machine {me_n}, matched {matched_e}")

    report.insert(0, "# Agreement summary\n")
    report.append("## Overall rule fields (all files)")
    for f in FIELDS:
        fp = [(a, b) for _, a, b in all_pairs[f]]
        if fp:
            agree = sum(1 for a, b in fp if a == b)
            k = kappa(fp)
            report.append(f"- **{f}**: n={len(fp)}, agreement {agree/len(fp):.3f}"
                          + (f", kappa {k:.3f}" if k is not None else ", kappa n/a (single-category)"))
    report.append("\n## Overall episode fields")
    for f in EFIELDS:
        fp = [(a, b) for _, a, b in all_epairs[f]]
        if fp:
            agree = sum(1 for a, b in fp if a == b)
            k = kappa(fp)
            report.append(f"- **{f}**: n={len(fp)}, agreement {agree/len(fp):.3f}"
                          + (f", kappa {k:.3f}" if k is not None else ", kappa n/a (single-category)"))
    report.append("\n## Totals\n```json\n" + json.dumps(totals, indent=1) + "\n```")

    with open(os.path.join(OUT, "agreement_report.md"), "w") as fh:
        fh.write("\n".join(report) + "\n")
    with open(os.path.join(OUT, "disagreements.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["file", "human_id", "machine_id", "field", "human", "machine", "text"])
        w.writerows(dis_rows)
    print("\n".join(report[:40]))
    print(f"\n... full report -> {OUT}/agreement_report.md; {len(dis_rows)} disagreements -> disagreements.csv")


if __name__ == "__main__":
    main()
