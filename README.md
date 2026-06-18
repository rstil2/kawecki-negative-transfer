# Kawecki negative-transfer reanalysis

Reanalysis and synthesis code for:

> **Shared architecture, competing objectives: experimental evolution in *Drosophila* instantiates negative transfer in multi-task learning**

R. Craig Stillwell · Independent Researcher · craig.stillwell@gmail.com

This repository reproduces the population-level join of **Task A** (larval malnutrition tolerance; Erkosar et al. 2018 Dryad) with **Task B** (adult starvation resistance; Kawecki et al. 2021 MBE supplementary), cross-task correlations, sex-stratified robustness checks, and a toy shared-parameter simulation (P4).

**Companion theory:** [Stillwell 2026a — Natural selection is empirical risk minimisation](https://doi.org/10.21203/rs.3.rs-9848110/v1) (Research Square; under review at *Proc. R. Soc. B*).

**Empirical foundation:** [Kawecki et al. 2021, *MBE*](https://doi.org/10.1093/molbev/msab061).

---

## Key results (reproduced by this pipeline)

| Metric | Value |
|--------|-------|
| Task A: larval survival (Selected vs Control) | +90% |
| Task B: starvation reduction (standard / poor larval diet) | −13.9% / −27.0% |
| Cross-task *r* (standard larval rearing, *n* = 12) | −0.83 |
| Cross-task *r* (poor larval rearing, *n* = 9) | −0.96 |
| Sex-stratified *r* (poor diet, male / female) | −0.90 / −0.90 |

---

## Quick start

```bash
git clone https://github.com/rstil2/kawecki-negative-transfer.git
cd kawecki-negative-transfer
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
bash scripts/run_all.sh
```

Outputs appear in `outputs/figures/` and `outputs/tables/`.

### Run scripts individually

```bash
python3 scripts/06_concept_figure.py      # Fig. 1 concept diagram
python3 scripts/01_exploratory_tradeoff.py # Task A
python3 scripts/03_weight_growth.py        # Supplementary weight/growth
python3 scripts/04_starvation_tradeoff.py  # Task B + cross-task join
python3 scripts/05_starvation_by_sex.py     # Sex-stratified robustness
python3 scripts/03_multitask_simulation.py # P4 toy model
python3 scripts/02_bridge_figure.py        # Centroid bridge figures
```

---

## Repository layout

```
├── scripts/           Analysis pipeline
├── data/raw/          Input phenotypes (see data/README.md)
├── outputs/figures/   Generated figures
├── outputs/tables/    CSV and JSON summaries
├── notes/             Manuscript draft (markdown)
├── requirements.txt
├── LICENSE            MIT
└── CITATION.cff
```

---

## Data provenance

All phenotype data are from published deposits. See [`data/README.md`](data/README.md) for file descriptions and download instructions if supplementary files are missing.

| Task | Source |
|------|--------|
| A (larval malnutrition) | [Dryad 10.5061/dryad.td3r1](https://doi.org/10.5061/dryad.td3r1) |
| B (adult starvation) | Kawecki et al. 2021 MBE supplementary |
| Genomics (cited, not reanalyzed) | NCBI PRJNA515033 |

---

## Manuscript

Draft: [`notes/draft_manuscript.md`](notes/draft_manuscript.md)

---

## Citation

If you use this code or derived tables, please cite:

- Stillwell RC (2026). *Shared architecture, competing objectives…* Code: [github.com/rstil2/kawecki-negative-transfer](https://github.com/rstil2/kawecki-negative-transfer) (preprint DOI pending)
- Stillwell RC (2026a). Natural selection is empirical risk minimisation. doi:[10.21203/rs.3.rs-9848110/v1](https://doi.org/10.21203/rs.3.rs-9848110/v1)
- Kawecki TJ et al. (2021). doi:[10.1093/molbev/msab061](https://doi.org/10.1093/molbev/msab061)

---

## License

Code: MIT (`LICENSE`). Phenotype data remain under their original Dryad and MBE supplementary terms; cite original sources.
