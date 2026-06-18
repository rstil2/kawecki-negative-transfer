#!/usr/bin/env bash
# Reproduce all figures and tables for the Kawecki negative-transfer reanalysis.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
export MPLCONFIGDIR="${ROOT}/.matplotlib"
mkdir -p .matplotlib outputs/figures outputs/tables

echo "==> Concept figure"
python3 scripts/06_concept_figure.py

echo "==> Task A (Dryad)"
python3 scripts/01_exploratory_tradeoff.py
python3 scripts/03_weight_growth.py

echo "==> Task B and cross-task trade-off"
python3 scripts/04_starvation_tradeoff.py
python3 scripts/05_starvation_by_sex.py

echo "==> Toy ML simulation (P4)"
python3 scripts/03_multitask_simulation.py

echo "==> Bridge figures"
python3 scripts/02_bridge_figure.py

echo "Done. Figures: outputs/figures/  Tables: outputs/tables/"
