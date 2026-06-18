# Scripts

Run the full pipeline from the repository root:

```bash
bash scripts/run_all.sh
```

| Script | Output |
|--------|--------|
| `06_concept_figure.py` | `fig01_concept_shared_architecture.png` |
| `01_exploratory_tradeoff.py` | Task A figures + population mean tables |
| `03_weight_growth.py` | Weight/growth supplementary figure |
| `04_starvation_tradeoff.py` | Task B figures, joined cross-task CSVs, correlations |
| `05_starvation_by_sex.py` | Sex-stratified Task B and trade-off |
| `03_multitask_simulation.py` | P4 toy model figure + summary JSON |
| `02_bridge_figure.py` | Centroid bridge figures |

`00_extract_dryad_previews.py` — optional utility; not part of main pipeline.

All scripts resolve paths relative to the repository root (`parents[1]` from `scripts/`).
