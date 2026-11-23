#!/usr/bin/env bash
# Prove the pipeline is deterministic: rebuild into a scratch copy and compare with what is committed.
#   scripts/check.sh                 rebuild readable/ from histories/ (anyone can run this)
#   scripts/check.sh /path/to/pilot  rebuild everything from the raw data and run the leak scan (maintainer)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/repo" && (cd "$ROOT" && tar --exclude=.git -cf - .) | (cd "$TMP/repo" && tar -xf -)
cd "$TMP/repo"
if [ "${1:-}" = "" ]; then
  rm -rf readable
  python scripts/build_readable.py >/dev/null
  diff -r "$ROOT/readable" readable && echo "OK: readable/ is reproducible from histories/"
else
  bash scripts/build_all.sh "$1" >/dev/null
  for p in manifest.csv manifest_stems.csv FUNNEL.md selection histories readable analysis/deep-dives; do
    diff -r -q "$ROOT/$p" "$p" >/dev/null || { echo "DIFFERS: $p"; exit 1; }
  done
  echo "OK: all generated files are reproducible from the raw data"
  python scripts/compare_draws.py --pilot "$1"
fi
