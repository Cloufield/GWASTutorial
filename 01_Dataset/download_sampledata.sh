#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 ../scripts/prepare_data.py sample "$@"

# Correction
# 2026-12-21 A38 Quoted the URL and stopped on failed downloads.

# Correction 2026-12-21 Validate local inputs first and support --offline.
