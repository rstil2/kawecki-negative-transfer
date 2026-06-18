# Data

## Included in this repository

| Path | Description |
|------|-------------|
| `raw/Survival&DevelopmentTime.csv` | Task A: larval survival and development time (Dryad) |
| `raw/Survival_DevelopmentTime.csv` | Alternate filename for same Dryad export |
| `raw/Weight&GrowthRate.csv` | Larval weight and growth rate (Dryad) |
| `raw/starvation_phenotypes.csv` | Task B: exported from MBE supplementary (126 records) |
| `raw/msab061_supplementary/Kawecki_etal_MalnutritionGenomics_PhenotypingData.xlsx` | Task B source file |

Additional Dryad CSVs (`Amylase_activity.csv`, etc.) are included for completeness.

## External sources (cite, do not re-host)

| Source | DOI / accession | Used for |
|--------|-----------------|----------|
| Erkosar et al. 2018 Dryad | [10.5061/dryad.td3r1](https://doi.org/10.5061/dryad.td3r1) | Task A phenotypes |
| Kawecki et al. 2021 MBE supplementary | [10.1093/molbev/msab061](https://doi.org/10.1093/molbev/msab061) | Task B phenotypes, genomic overlap |
| NCBI BioProject | PRJNA515033 | Whole-genome sequence (not reanalyzed here) |

## Optional download

If `msab061_supplementary/` is missing, download supplementary data from the [MBE article page](https://doi.org/10.1093/molbev/msab061) and place:

```
data/raw/msab061_supplementary/Kawecki_etal_MalnutritionGenomics_PhenotypingData.xlsx
```

Scripts `04_starvation_tradeoff.py` and `05_starvation_by_sex.py` read this file. Alternatively, use the pre-exported `starvation_phenotypes.csv` (scripts 01–03 and the join logic in 04 regenerate it from the xlsx when present).

Dryad archive zip (`doi_10_5061_dryad_td3r1__v20180929.zip`) is excluded from git due to size; CSV extracts are committed.
