#!/usr/bin/env bash
# guangeti local gate (W2 TST-01/TST-14): run the structured tests and the repo's
# own documentation checks.  Must exit non-zero on any failure.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

python3 -m unittest discover -s tests -v
python3 scripts/97_check_terms.py
python3 audit/tools/check_doc_numbers.py

echo "GATE OK"
