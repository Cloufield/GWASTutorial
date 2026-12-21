#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
"${PREP_PYTHON:-python3}" ../scripts/prepare_data.py lipids "$@"

# Correction 2026-12-21 Validate local inputs first and support --offline.
