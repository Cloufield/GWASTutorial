#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 ../scripts/prepare_data.py t2d "$@"
python3 extract.py

# Correction 2026-12-21 Validate local inputs first and support --offline.
