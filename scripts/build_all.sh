#!/usr/bin/env bash
# Rebuild everything from the private pilot folder (maintainer only).
#   scripts/build_all.sh /path/to/pilot
# Readers without the raw data can still rebuild readable/ from histories/:
#   python scripts/build_readable.py
set -euo pipefail
PILOT="${1:?usage: scripts/build_all.sh /path/to/pilot}"
cd "$(dirname "$0")/.."
python scripts/build_manifest.py --pilot "$PILOT"
rm -rf histories
python scripts/sanitize.py --pilot "$PILOT"
# prepare_deep_dives.py retired 2026-11-27: the first-pass readings were
# replaced by the uniform re-read (analysis/deep-dives/), which is an LLM
# artifact published directly, not regenerated from raw data.
rm -rf readable
python scripts/build_readable.py
python scripts/leak_scan.py --pilot "$PILOT"
