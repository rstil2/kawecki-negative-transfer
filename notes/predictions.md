# Testable predictions — evolution ↔ ML bridge

## P1 — Negative transfer (phenotypic)

**Prediction:** Selected (malnutrition-adapted) lines show higher larval performance on poor diet but lower adult starvation resistance than Controls; the trade-off is stronger when flies are raised on poor diet.

**ML analogue:** Multi-task model with shared layers improves Task A while degrading Task B.

**Data:** MBE 2021 supplementary starvation phenotypes (6 Selected + 6 Control × 2 rearing diets × 2 sexes).

**Support:** ✅ Replicate-level reanalysis (2026-06-18): Selected −13.9% (standard) / −27.0% (poor) starvation vs Control; population-level *r* = −0.83 (standard) / **−0.96** (poor).

**Falsify:** Selected lines equal or better on both tasks.

---

## P2 — Shared architecture (genomic)

**Prediction:** Candidate genes for larval malnutrition overlap Hardy (2018) and Michalak (2019) starvation genes more than chance (~3×).

**ML analogue:** Same parameters/features used for both tasks.

**Data:** Published overlap counts (Fig. 5A); supplementary table S6.

**Support:** Overlap enrichment holds in reanalysis.

**Falsify:** No enrichment after correcting for genome-wide gene count.

---

## P3 — Pareto frontier across replicates

**Prediction:** Replicate Selected populations do not all sit on the same trade-off curve; spread reflects stochastic evolution, but direction is consistent (up on larval, down on starvation).

**ML analogue:** Different training runs on shared architecture land at different Pareto-optimal points.

**Data:** Per-population means from supplementary file.

**Support:** ✅ All Selected populations exceed all Controls on Task A composite; all Selected fall below all Controls on Task B (both rearing diets). Poor-diet *r* = −0.96 across nine populations.

---

## P4 — Modular vs shared model (future simulation)

**Prediction:** A simulated two-task model with shared hidden units reproduces negative transfer; separate-task models do not.

**ML analogue:** Ablation study — shared vs separate heads.

**Data:** Fit to published effect sizes (e.g. ~14% and ~27% reduction in starvation time).

**Support:** Shared model matches observed trade-off magnitude without hand-tuning.

---

## Analysis order

1. P1 + P3 — exploratory plots from supplementary data
2. P2 — tabulate gene overlap from supplements
3. P4 — simple simulation (scripts/)
4. Full paper outline once P1–P3 look solid
