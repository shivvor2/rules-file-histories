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
python scripts/prepare_deep_dives.py --pilot "$PILOT"
rm -rf readable
python scripts/build_readable.py
python scripts/leak_scan.py --pilot "$PILOT"
