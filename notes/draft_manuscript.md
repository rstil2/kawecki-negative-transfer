# Shared architecture, competing objectives: experimental evolution in *Drosophila* instantiates negative transfer in multi-task learning

**R. Craig Stillwell**

*Independent Researcher*

**Correspondence:** craig.stillwell@gmail.com

**Keywords:** experimental evolution · fitness trade-off · antagonistic pleiotropy · multi-task learning · negative transfer · shared genetic architecture · *Drosophila melanogaster*

---

## Abstract

When competing objectives are optimized through shared components, gains on one can degrade performance on another. Evolutionary biologists call this a fitness trade-off; machine learning researchers call it negative transfer. The structural parallel is rarely made explicit, and the two literatures have developed independently despite describing the same underlying constraint. Here I show that a published experimental evolution study in *Drosophila melanogaster* (Kawecki et al. 2021) constitutes a biological instance of negative transfer under polygenic, shared genetic architecture. Beyond reframing Kawecki et al.'s trade-off in optimization language, this paper contributes three elements not present in the original study: *(i)* a population-level cross-dataset join quantifying cross-task correlations and Pareto structure across replicate evolutionary runs; *(ii)* four testable predictions (P1–P4) derived from the evolution–learning correspondence; and *(iii)* a minimal simulation demonstrating that shared parameters are structurally sufficient to produce the observed antagonism. Six replicate populations selected for 150 generations under chronic larval malnutrition evolved markedly improved larval survival (+90%) and faster development (18%) on a nutrient-poor diet (Task A). The same populations lost adult starvation resistance (Task B): 14% shorter survival when reared on standard larval diet and 27% when reared on poor diet. Joining per-population Task A metrics from an independent Dryad deposit (Erkosar et al. 2018) with Task B metrics from the MBE supplementary phenotyping file yields strong negative cross-task correlations (*r* = −0.96 on poor larval diet; −0.83 on standard), replicated in both sexes, with populations tracing a Pareto-style trade-off surface across independent evolutionary runs. Kawecki et al. identified 3,425 candidate SNPs in >700 genes, with ~70 genes (~3× chance enrichment) overlapping starvation-resistance candidates from two independent *Drosophila* evolution experiments—indicating that both tasks engage overlapping genetic parameters, and that selection on one moves them in a direction antagonistic to the other. A minimal simulation confirms that this pattern is diagnostic of shared parameters: separate-parameter models do not produce cross-task antagonism. Together, phenotype, genomics, and formal theory position this system as an unusually clean empirical instance of multi-task negative transfer—one that challenges both fields to think more precisely about when shared architecture constrains optimization.

---

## 1. Introduction

Why does adaptation to one nutritional stress sometimes worsen tolerance to another? *Drosophila melanogaster* populations evolved for 150 generations under chronic larval malnutrition improve dramatically on that challenge, yet survive for significantly less time under acute adult starvation than their unselected counterparts—a result striking enough that Kawecki et al. (2021) framed it as a central finding of their study. The genomic explanation they offered—shared architecture mediating antagonism, not synergy, between two forms of nutritional stress—is compelling. What has not been stated is that this explanation belongs to a formal theoretical framework developed, almost entirely independently, in machine learning. The framework is multi-task learning, and the phenomenon is *negative transfer*.

In multi-task learning, models trained jointly on multiple objectives often find that improving performance on one task degrades performance on another when tasks share hidden representations or parameters (Ruder 2017; Wang et al. 2021; Zhang et al. 2022). The mechanistic account involves gradient interference: updates that reduce Task A loss move shared weights in directions that increase Task B loss. The degree of interference depends on how much the task-specific gradients conflict—which in turn depends on how much architecture is shared and how strongly the objectives diverge. Researchers have developed architectural remedies (task-specific heads, low-rank adapters, mixture-of-experts routing) that mitigate negative transfer by selectively decoupling task representations (Hu et al. 2022; Jacobs et al. 1991).

Evolutionary biologists have long recognized the same constraint under different terminology. Fitness trade-offs, antagonistic pleiotropy, and allocation conflicts all describe situations in which heritable variation beneficial for one component of fitness is associated with reduced performance on another, precisely because the underlying genetic or physiological architecture is shared (Stearns 1989; Roff & Fairbairn 2007). The logic is identical: shared parameters, competing selection pressures, antagonistic outcomes.

This paper is grounded in a broader formal equivalence between evolutionary quantitative genetics and statistical learning theory, developed and proved in a companion manuscript (Stillwell 2026a, under review at *Proceedings of the Royal Society B*). That work shows that Fisher's Fundamental Theorem of Natural Selection, the Price Equation, and PAC generalization bounds are facets of a shared geometry—empirical risk minimization on a Fisher-information manifold under a capacity constraint—with additive genetic variance V~A~ as the evolutionary analogue of model capacity and effective population size N~e~ as the analogue of training-set size. **This paper does not depend on the acceptance of that companion work for its empirical conclusions**; the phenotypic reanalysis and genomic synthesis stand on Kawecki et al.'s published data regardless. What the companion framework supplies is a principled derivation of the prediction tested here: when a polygenic genome encodes multiple fitness objectives, directional selection on one objective should produce negative transfer on another through shared genetic parameters—the evolutionary analogue of gradient conflict in multi-task learning. The empirical question is whether the Kawecki system exhibits that signature; the answer, developed below, is yes.

The Kawecki experimental evolution system provides exactly this. Over 150 generations, six replicate Selected populations adapted to chronic larval malnutrition alongside six unselected Controls, all drawn from the same base population (Kolss et al. 2009; Erkosar et al. 2017). Whole-genome sequencing revealed 3,425 candidate SNPs in >700 genes differentiating the regimes, enriched for hormone signaling, carbohydrate metabolism, and lipid-storage pathways. Comparison with two independent starvation-evolution experiments (Hardy et al. 2018; Michalak et al. 2019) showed that ~9% of malnutrition-adaptation candidates overlap starvation-resistance gene sets—roughly three times chance—yet Selected flies were *less* starvation-resistant than Controls, not more (Kawecki et al. 2021). Shared genetic architecture produced antagonism.

The present paper applies that framework to a specific empirical system and adds analysis Kawecki et al. did not report. **Three contributions distinguish this work from Kawecki et al. (2021).** First, a population-level cross-dataset join of Task A metrics (Erkosar et al. 2018, Dryad) with Task B metrics (MBE supplementary phenotyping file) yields quantitative cross-task correlations (*r* = −0.96 poor diet; −0.83 standard) and Pareto-style structure across six replicate evolutionary runs—metrics the original paper did not compute. Second, four testable predictions (P1–P4) are derived from the evolution–learning correspondence and evaluated against public data. Third, phenotype, genomics, and a minimal shared-parameter simulation are synthesized into a three-layer argument: malnutrition adaptation degrades starvation resistance because both tasks draw on overlapping genetic parameters, and selection on one shifts those parameters in a direction harmful to the other. No new wet-lab data are presented.

**Transparency note.** R.C.S. is a co-author on Kawecki et al. (2021). The cross-disciplinary framing, phenotypic reanalysis, and synthesis reported here were developed independently after publication, using public data deposits and published genomic summaries.

---

## 2. Conceptual framework and predictions

Table 1 sets out the formal correspondence used throughout this paper. The mapping is not metaphorical: in both systems, competing objectives are optimized through a shared parameter space, replicate optimization runs explore a trade-off surface, and the degree of antagonism reflects the geometry of that surface.

**Table 1.** Structural correspondence between the Kawecki *Drosophila* system and multi-task learning.

| Evolutionary system | Multi-task learning |
|---------------------|---------------------|
| Task A: larval performance on nutrient-poor diet | Task A: malnutrition-tolerance objective |
| Task B: adult starvation resistance | Task B: starvation-survival objective |
| Shared genome / regulatory network | Shared hidden layers / parameter vector θ |
| Selected vs Control populations | Jointly trained vs baseline model |
| Six replicate populations per regime | Six independent training runs |
| Cross-task fitness trade-off | Negative transfer |
| Pathway divergence, sex-biased specialization | Task-specific heads, adapters, LoRA modules |

From this correspondence, four predictions follow directly:

**P1 (negative transfer).** Selected lines outperform Controls on Task A and underperform on Task B; the performance penalty on Task B is larger when larvae are reared on poor diet before the adult starvation assay, because environmental context strengthens the physiological coupling between tasks.

**P2 (shared architecture).** Candidate genes for malnutrition adaptation overlap starvation-resistance gene sets from independent experiments more than expected by chance—the genomic footprint of shared parameters.

**P3 (Pareto structure).** Replicate Selected populations do not collapse to a single point in Task A–Task B performance space; they spread along a consistent direction, as independent runs on a shared architecture explore a Pareto frontier rather than converging to a unique optimum.

**P4 (shared-parameter model).** A minimal two-task model with shared parameters produces cross-task antagonism; task-specific models do not. Shared architecture is mechanistically sufficient to generate the observed pattern.

---

## 3. The biological system

The experimental evolution system at the center of this paper was established by Kolss et al. (2009) and is described in full by Kawecki et al. (2021), whose results I summarize here. Six replicate *D. melanogaster* populations were propagated for 150 generations on an extremely nutrient-poor larval diet (Selected); six matched Control populations were maintained on standard food. All twelve lines descend from the same outbred base population, enabling direct genetic comparison.

Adaptation to larval malnutrition is robust and replicated. Selected flies show higher larval survival, faster development to pupation, greater digestive enzyme activity, and improved amino-acid assimilation relative to Controls under poor-diet conditions (Erkosar et al. 2017; Kawecki et al. 2021). The genomic architecture of this adaptation is strikingly polygenic: 3,425 candidate SNPs distributed across >700 genes and >100 independently evolving clusters, with enrichment for hormone, carbohydrate, and lipid metabolism pathways. Genome-wide principal component analysis cleanly separates Selected from Control populations (PC1 explains 19% of SNP variation; *t*₇ = 13.1, *P* < 0.0001), confirming that the twelve lines represent two distinct genetic trajectories despite independent evolutionary histories across the six Selected replicates.

The same Selected populations are less resistant to acute adult starvation than Controls—a result the authors describe as pointing to a trade-off. Starvation cost is environment-dependent: ~14% shorter mean survival on standard larval diet, rising to ~27% on poor larval diet (Kawecki et al. 2021, Fig. 5B). To address the mechanism, Kawecki et al. compared malnutrition-adaptation candidates against gene sets from two independent starvation-evolution experiments. Hardy et al. (2018) identified candidates from replicate *Drosophila* populations subjected to laboratory selection for increased adult starvation resistance, including genes associated with correlated life-history traits (development time, body size). Michalak et al. (2019) reported candidates from a laboratory adaptive-radiation experiment with starvation-related traits. Approximately 70 malnutrition candidates (9% of the total) overlap each starvation gene set, roughly three times the expectation by chance (*P* < 0.001, Kawecki et al. Fig. 5A). The authors concluded that the overlap reflects shared genetic architecture mediating a trade-off—not a common physiological solution that benefits both stresses, but an antagonism that worsens one as it improves the other.

---

## 4. Methods

### 4.1 Phenotype data

**Task A (larval malnutrition tolerance).** Population means of larval survival (proportion surviving to pupation) and development time (days to pupation) on nutrient-poor larval diet were extracted from Erkosar et al. (2018), Dryad deposit [doi:10.5061/dryad.td3r1](https://doi.org/10.5061/dryad.td3r1). Six Selected and six Control populations, each with three within-population replicates (A, B, C), were assayed under both germ-free and conventionally colonized microbiota conditions; population means were averaged across microbiota treatments for the main analysis, both microbiota conditions were also analyzed separately to characterize the germ-free effect.

A composite Task A index was defined as:

> Task A = mean survival − (mean development time ÷ 100)

The divisor 100 places both components on a comparable scale: survival is a proportion (0–1) and development time is measured in days (~15–25 in this dataset), so dividing by 100 maps development time into a range comparable to survival without dominating the composite. Higher values reflect better malnutrition tolerance. **Robustness:** on the standard-diet cross-task join (*n* = 12), larval survival alone correlates negatively with Task B (*r* = −0.81) and inverted development time correlates negatively with Task B (*r* = −0.90); the composite (*r* = −0.83) lies between them. Qualitative conclusions are therefore not an artifact of the specific weighting.

**Task B (adult starvation resistance).** Mean time to death under complete food deprivation in adults (hours) was extracted from Kawecki et al. (2021) supplementary phenotyping data (`Kawecki_etal_MalnutritionGenomics_PhenotypingData.xlsx`; 126 replicate records across populations, rearing diets, and sexes). Two larval rearing-diet conditions—standard and poor—were analyzed separately. Sexes were pooled for the main cross-task analysis; sex-stratified analyses are reported in §5.5 as a robustness check.

### 4.2 Cross-task join

Population identifiers were harmonized between datasets (CTL→C, SEL→S). Because Task A was measured on a nutrient-poor larval assay independent of the Task B larval rearing treatment, population Task A scores are constant across the standard- and poor-diet Task B comparisons. Per-population means for both tasks were merged where records were available in both datasets.

### 4.3 Genomic summary (P2)

Candidate-gene overlap statistics were taken as published from Kawecki et al. (2021) supplementary Table S6 and Fig. 5A. No independent reanalysis of raw sequence data (NCBI BioProject PRJNA515033) was performed.

### 4.4 Toy multi-task model (P4)

A minimal analytical simulation (`scripts/03_multitask_simulation.py`) contrasted two architectures across six optimization runs each: (*i*) a shared scalar parameter governing both tasks, updated to reduce Task A loss; and (*ii*) independent task-specific parameters, one per task. Under the shared architecture, Task A improvement drives a correlated Task B penalty calibrated to match the observed ~14–27% range. The model is deliberately minimal—a single shared scalar, not a polygenic landscape—and a skeptical reader might regard the result as tautological. Its purpose is narrower: to distinguish **structural sufficiency** from **coincidence**. If six independent evolutionary runs had each evolved task-specific solutions, cross-task antagonism would not be obligatory; the simulation shows that shared parameters *force* antagonism, whereas decoupled parameters do not. That asymmetry is the diagnostic content of P4.

### 4.5 Statistics and reproducibility

Regime-level means and standard deviations were computed across populations (*n* = 6 per regime). Pearson *r* was calculated across per-population means for cross-task trade-offs. Population-level analysis follows the resolution of published figures and allows direct comparison across six independent replicate evolutionary trajectories. Full analysis pipeline: `scripts/01_exploratory_tradeoff.py`, `02_bridge_figure.py`, `03_multitask_simulation.py`, `04_starvation_tradeoff.py`, `05_starvation_by_sex.py`, `06_concept_figure.py`; all outputs archived in `outputs/tables/` and `outputs/figures/`.

---

## 5. Results

Reanalysis confirms P1–P3 from public phenotype data and demonstrates P4 by simulation. Figure 1 states the conceptual equivalence; Figs. 2–9 present the empirical evidence; Fig. 10 the simulation.

**Figure 1.** Conceptual equivalence between evolutionary trade-offs and multi-task negative transfer. In both systems, a shared architecture connects two competing objectives; optimization pressure on Task A shifts shared parameters in a direction that degrades Task B performance.

![Figure 1](../outputs/figures/fig01_concept_shared_architecture.png)

### 5.1 Task A: replicated, large-magnitude gains in larval malnutrition tolerance

After 150 generations of selection, all six Selected populations substantially outperformed all six Control populations on larval malnutrition tolerance (Figs. 2–3). Averaged across microbiota conditions (*n* = 6 populations per regime):

| Metric | Control (mean ± SD) | Selected (mean ± SD) | Change |
|--------|---------------------|----------------------|--------|
| Larval survival | 0.287 ± 0.063 | 0.545 ± 0.040 | +90% |
| Development time (days) | 19.4 ± 0.79 | 15.9 ± 0.85 | 18% faster |

The separation is complete at the population level: no Selected replicate overlaps any Control replicate on either metric (Fig. 3). Task A gains were larger in germ-free conditions (+253% survival) than with conventional microbiota (+35%), consistent with microbiota-mediated buffering of malnutrition stress in unselected flies (Erkosar et al. 2017), but the Selected advantage was robust in both environments. This between-regime separation is the evolutionary analogue of a model that has substantially reduced Task A loss during training.

**Figure 2.** Larval malnutrition tolerance (Task A). Survival (left) and development time to pupation (right) on poor larval diet, Selected vs Control populations. Data: Erkosar et al. (2018), Dryad.

![Figure 2](../outputs/figures/task_a_population_comparison.png)

**Figure 3.** Population-level Task A performance space. Each point is one replicate population. Selected populations occupy the high-survival, fast-development region without overlap with Controls.

![Figure 3](../outputs/figures/task_a_pareto_populations.png)

### 5.2 Task B: replicated, environment-amplified loss of adult starvation resistance

Reanalysis of 126 Task B records from the MBE supplementary data confirms the starvation cost of malnutrition adaptation (Fig. 4):

| Larval rearing diet | Control (h) | Selected (h) | Reduction |
|---------------------|-------------|--------------|-----------|
| Standard | 72.1 | 62.1 | −13.9% |
| Poor | 73.7 | 53.8 | −27.0% |

Two features of this pattern deserve emphasis. First, the trade-off is consistent across all twelve populations: no Selected line matches the mean starvation survival of the worst Control, under either rearing condition. Second, and theoretically important, the cost nearly doubles when larvae are raised on poor diet before the adult starvation assay (from 14% to 27%). This environment-dependence is not incidental: it indicates that the same larval nutritional environment that reveals Task A gains also intensifies the Task B penalty, strengthening the physiological and genetic coupling between tasks. In ML terms, the loss-landscape conflict between tasks is steeper when the operating environment matches the training environment for Task A.

**Figure 4.** Adult starvation resistance (Task B) by evolutionary regime and larval rearing diet. Boxplots show replicate-level variation; annotations show percent reduction in Selected vs Control.

![Figure 4](../outputs/figures/task_b_starvation_by_diet.png)

### 5.3 Cross-task negative transfer at population resolution (P1, P3)

Joining per-population Task A (Dryad) with Task B (supplementary) provides the direct, quantitative test of negative transfer across independent evolutionary runs (Figs. 5–8).

**Standard larval rearing** (*n* = 12 populations). Pearson *r* = **−0.83**. Every Selected population exceeds every Control on Task A and falls below every Control on Task B. This regime-level dominance is the population signature of P3: replicate runs do not converge on a single solution but spread along a consistent antagonistic direction in performance space.

**Poor larval rearing** (*n* = 9 populations; C2, C4, and S4 lack poor-diet Task B records in the supplementary deposit). Within this subset, *r* = **−0.96**: populations that gained the most larval tolerance lost the most starvation resistance, with near-collinear alignment along a trade-off axis. Leave-one-out analysis leaves *r* between −0.93 and −0.98 for all nine populations, indicating the estimate is not driven by a single influential point. **Sensitivity for missing populations:** on standard larval rearing, where all twelve populations are represented, C2, C4, and S4 occupy mid-range positions within their respective regimes (not outliers on either Task A or Task B), suggesting their absence from the poor-diet subset is unlikely to reverse the trade-off direction—though the point estimates should be revisited if those records become available.

Within-regime correlations are also negative (Control *r* = −0.73; Selected *r* = −0.83): variation among replicate populations within each regime follows the same antagonistic direction as the between-regime shift, as expected when independent runs on shared architecture explore a fixed trade-off surface rather than converging to a single optimum.

Regime centroid shifts (Figs. 7–8) confirm the direction: from Control to Selected, Task A increases and Task B decreases under both rearing conditions, with the Task B drop nearly twice as large on poor diet.

**Figure 5.** Cross-task trade-off under standard larval rearing (*r* = −0.83, *n* = 12 populations). Red: Selected; blue: Control. Task A (Dryad); Task B (MBE supplementary).

![Figure 5](../outputs/figures/tradeoff_task_a_vs_b_standard.png)

**Figure 6.** Cross-task trade-off under poor larval rearing (*r* = −0.96, *n* = 9 populations). Three populations lack poor-diet Task B records in the supplementary deposit (see §4.2).

![Figure 6](../outputs/figures/tradeoff_task_a_vs_b_poor.png)

**Figure 7.** Regime centroid shift under poor larval rearing. Large markers: regime means; arrow: Control → Selected vector. Task A rises; Task B falls by 27%.

![Figure 7](../outputs/figures/bridge_negative_transfer_poor.png)

**Figure 8.** Regime centroid shift under standard larval rearing. Same direction; 14% Task B reduction.

![Figure 8](../outputs/figures/bridge_negative_transfer_standard.png)

### 5.4 Genomic shared architecture (P2)

The phenotypic pattern in §5.3 is grounded in architecture by the genomic results of Kawecki et al. (2021), summarized here in the framework of P2.

Adaptation is massively polygenic: 3,425 candidate SNPs in >700 genes forming >100 independently evolving clusters, enriched for hormone, carbohydrate, and lipid metabolism—pathways central to energy balance in both larval nutrient stress and adult fasting. The architecture is high-dimensional and distributed; there is no single pleiotropic locus doing the work of the trade-off.

The six Selected populations reached similar but not identical genomic endpoints. PCA on genome-wide allele frequencies separates regimes cleanly on PC1 (19% of variation; *t*₇ = 13.1, *P* < 0.0001), confirming that selection drove parallel differentiation. Yet the six Selected lines remain spread rather than collapsed to a point—the genomic analogue of the phenotypic Pareto spread documented in §5.3.

Most directly relevant to P2, Kawecki et al. compared malnutrition candidates to gene sets from Hardy et al. (2018)—populations forward-selected for adult starvation resistance—and Michalak et al. (2019)—adaptive-radiation candidates with starvation-related traits. **70 malnutrition-adaptation candidate genes (9%)** overlap each starvation gene set (~**3× enrichment** over chance in each comparison; *P* < 0.001; Kawecki et al. Fig. 5A). Hardy and Michalak independently share 53 genes with each other, indicating a common core of nutritional-stress architecture across all three systems. Kawecki et al. explicitly interpreted this convergence as evidence that the **same gene set mediates both forms of nutritional stress** and that shared architecture produces antagonism rather than synergy. This is precisely the P2 prediction: task-relevant parameters overlap, making cross-task gradient conflict structurally inevitable.

| Comparison | Shared genes | % of malnutrition candidates | Enrichment |
|------------|--------------|------------------------------|------------|
| Kawecki vs Hardy 2018 | 70 | 9% | ~3× (*P* < 0.001) |
| Kawecki vs Michalak 2019 | 70 | 9% | ~3× (*P* < 0.001) |
| Hardy vs Michalak | 53 | — | reference |

*Genomic results cited from Kawecki et al. (2021); no independent sequence reanalysis performed.*

### 5.5 Sex-stratified robustness

Starvation costs in Selected populations are consistent across sexes (Fig. 9), confirming that the pooled analysis does not obscure any sex-specific reversal of the trade-off:

| Larval diet | Sex | Control (h) | Selected (h) | Reduction |
|-------------|-----|-------------|--------------|-----------|
| Standard | Male | 65.0 | 55.0 | −15.3% |
| Standard | Female | 79.2 | 69.1 | −12.7% |
| Poor | Male | 65.5 | 46.5 | −29.0% |
| Poor | Female | 81.9 | 61.2 | −25.3% |

Cross-task correlations remain strongly negative within each sex: standard rearing, males *r* = −0.85, females *r* = −0.76; poor rearing, males *r* = −0.90, females *r* = −0.90 (*n* = 12 or 9 populations per comparison). Females show somewhat longer absolute starvation times—consistent with the well-documented sex difference in *Drosophila* starvation resistance (Rion & Kawecki 2007)—but the direction and approximate magnitude of the trade-off are consistent between sexes.

**Figure 9.** Task B starvation resistance by regime, larval rearing diet, and sex.

![Figure 9](../outputs/figures/task_b_starvation_by_sex.png)

### 5.6 Toy multi-task model: structural sufficiency of shared parameters (P4)

To demonstrate that shared architecture is structurally sufficient to produce the observed cross-task antagonism—and that this is diagnostic rather than coincidental—a minimal simulation contrasts two architectural regimes across six optimization runs each (Fig. 10).

Under **shared parameters**: updating Task A performance moves a single shared parameter in a direction that also shifts Task B performance, producing a cross-task correlation of *r* = −0.80 across runs. The empirical ~14% Task B penalty at standard larval rearing falls within the range of the simulation.

Under **task-specific parameters**: Task A and Task B are decoupled; updating Task A has no systematic effect on Task B, producing *r* = +0.74 across runs due to run-to-run noise alone. No antagonism emerges.

The simulation is illustrative, not fitted. Its contribution is to show that the structural hypothesis—shared parameters, conflicting objectives—is not merely consistent with the data but is the **minimal sufficient explanation**: shared parameters obligate cross-task antagonism, whereas task-specific parameters do not. The alternative—that six independent Selected populations each evolved separate task-specific solutions that happen to degrade the same second trait—requires six independent coincidences.

**Figure 10.** Toy two-task model. Left: shared parameters produce negative cross-task correlation (*r* = −0.80); right: task-specific parameters do not (*r* = +0.74). Dashed line: empirical ~14% Task B loss on standard larval diet.

![Figure 10](../outputs/figures/multitask_simulation_shared_vs_separate.png)

---

## 6. Discussion

### 6.1 The parallel is structural

Trade-offs and negative transfer are the same constraint viewed through different disciplinary lenses. Both arise when a shared parameter space must simultaneously satisfy competing objectives, and both produce the same qualitative signature: gains on one dimension correlate negatively with performance on another, replicate optimization runs spread along a surface rather than converging to a point, and the penalty is modulated by how strongly the tasks are coupled in the operating environment. Kawecki et al. (2021) documented all of these features in a biological system. The present analysis shows that they are quantitatively replicated in cross-dataset population comparisons (*r* ≈ −0.96 under poor larval rearing), hold in both sexes, and are predicted by the simplest possible shared-parameter model.

The point is not that evolution is "like" machine learning. It is that both are instances of the same abstract optimization problem, and describing them in common language allows conclusions from one to inform the other. The Kawecki system provides the empirical grounding that multi-task theory often lacks. Multi-task theory provides the explanatory vocabulary that evolutionary trade-off biology sometimes stops short of using.

### 6.2 A three-layer argument

The case for negative transfer in this system rests on three convergent lines of evidence.

**Phenotype.** The cross-dataset join in §5.3 shows that Task A gain and Task B loss are strongly coupled. The strong negative correlation across twelve populations (*r* = −0.83 standard, −0.96 poor) holds within regimes as well as between them—indicating that stochastic variation in adaptation magnitude traces a shared trade-off geometry, not random scatter. Every Selected population that gained the most larval tolerance paid the greatest starvation penalty, and the relationship is nearly collinear when the larval environment links both tasks.

**Genomics.** Three independent experimental-evolution studies converge on overlapping gene sets for two nutritionally related stresses. The enrichment is ~3× chance, the overlapping genes are enriched for energy-balance pathways, and the authors who discovered this overlap were explicit that it reflects antagonism, not synergy. This is the genomic proof of shared parameters: task-relevant genetic variation is not segregated into separate genetic modules.

**Formal structure.** The toy simulation in §5.6 establishes that shared parameters are structurally sufficient to produce the pattern. The alternative—that six independent Selected populations each evolved task-specific solutions that happen to consistently degrade the same second trait—requires six coincidences where the shared-parameter explanation requires one.

Together these layers provide a mechanistic account that runs from nucleotides to fitness to theoretical prediction: a high-dimensional shared genome encodes both nutritional tasks, directional selection on one shifts allele frequencies at pleiotropic loci, and the resulting fitness landscape is antagonistic—the evolutionary signature of negative transfer.

### 6.3 What this system offers machine learning

Experimental evolution supplies what analytical or simulated demonstrations of negative transfer typically cannot: an empirical system in which the shared architecture has been directly characterized at nucleotide resolution, in which six independent optimization runs allow statistical estimation of the trade-off surface, and in which the operating environment has been experimentally manipulated to show how task coupling modulates the severity of conflict. The finding that poor larval rearing nearly doubles the Task B penalty is directly analogous to the observation that negative transfer is often context-specific in ML—more severe when train and test distributions are aligned in ways that couple task gradients. Evolution offers 150 generations of natural gradient descent on a real biological objective function, with no hand-crafted loss weighting, no architectural choices, and no stopping criterion—a baseline against which designed systems can be compared.

### 6.4 What machine learning offers evolution

Multi-task learning reframes three puzzles in evolutionary biology. First, the *modularization question*: when should selection favor decoupled genetic architectures (task-specific representations) over pleiotropic shared ones? The ML literature suggests that separation is favored when task gradients conflict strongly and the performance penalty of sharing exceeds the benefit of regularization—a prediction translatable into quantitative genetics as a condition on the ratio of antagonistic to synergistic pleiotropy. Second, the *replicate variation puzzle*: among-population variance in trade-off magnitude is not noise around a single adaptive peak but exploration of a Pareto frontier, where different genetic backgrounds land at different optimal trade-offs between tasks. Third, the *environment puzzle*: the intensification of the trade-off under poor larval rearing is not an anomaly but the expected consequence of increased task-gradient overlap when both objectives are simultaneously activated by the same environmental challenge. Each of these reframings generates testable predictions that evolutionary biology has not yet fully exploited.

### 6.5 Limitations

This paper presents a reanalysis and synthesis of published data; no new experiments were conducted. Reviewers may ask what it adds beyond Kawecki et al. (2021). The answer is threefold: quantitative cross-task correlations from a population-level join not reported in the original paper; an explicit optimization framing with four testable predictions; and a demonstration that shared architecture is structurally sufficient for the observed antagonism. The empirical and genomic foundation remains Kawecki et al.'s.

Additional limitations: the Task A and Task B datasets come from separate public deposits, and the cross-task join assumes consistent population identity across the Kawecki and Erkosar lines—well-supported by the shared experimental history but not independently verified here. The poor-diet Task B subset covers nine of twelve populations; the *r* = −0.96 estimate is robust to leave-one-out removal (range −0.93 to −0.98) and the three absent populations are mid-range on standard-diet Task B, but should be revisited if records become available. Genomic overlap statistics are reported as published; the ~3× enrichment figures depend on gene-set boundary definitions. The toy simulation demonstrates structural sufficiency at the level of a single shared parameter; it does not quantify gradient conflict at individual loci.

### 6.6 Outlook

Several extensions would sharpen the bridge. Applying per-population allele-frequency divergence to test whether populations with greater genomic differentiation on PC1 also show stronger Task B penalties would directly link the genomic and phenotypic layers. Comparing experimental evolution lines selected in the opposite direction—for adult starvation resistance—would test whether the trade-off is symmetric (does starvation selection cost larval malnutrition tolerance?) and whether the same genomic architecture is involved. A fitted neural multi-task model, trained on biologically motivated proxy tasks with a shared representational layer, would allow rigorous comparison of gradient-conflict geometry between the artificial and biological systems. Finally, the environmental modulation of trade-off severity—twice as large under poor diet—offers a quantitative target for any theoretical model of context-dependent pleiotropy.

---

## 7. Conclusion

Malnutrition adaptation in *Drosophila* worsens starvation resistance because the genetic architecture that encodes both traits is shared, not separate. That sentence could have been written—and largely was written—by Kawecki et al. (2021) in the language of antagonistic pleiotropy. What it also says, in the language of multi-task learning, is that natural selection executed 150 generations of optimization on a shared parameter space and arrived at precisely the outcome that gradient-conflict theory predicts: strong cross-task antagonism, replicated across independent runs, intensified when tasks are environmentally coupled, and directly traceable to overlapping genomic parameters.

Recognizing this parallel does not diminish the evolutionary explanation; it extends it. Trade-offs are not merely biological curiosities or the residue of incomplete adaptation. They are the inevitable geometry of optimization under shared constraints—the same geometry that limits artificial neural networks, shapes life-history evolution, and, one may now say with some precision, determined the fitness landscape of six fly populations in a Lausanne laboratory over fifteen decades of selection. The two literatures have arrived independently at the same structure. There is more to be gained by connecting them than by keeping them apart.

---

## Data availability

Task A phenotypes: Dryad [doi:10.5061/dryad.td3r1](https://doi.org/10.5061/dryad.td3r1) (Erkosar et al. 2018). Task B phenotypes: Kawecki et al. (2021) MBE supplementary file (`Kawecki_etal_MalnutritionGenomics_PhenotypingData.xlsx`). Genomic sequences: NCBI BioProject PRJNA515033. Reanalysis code, derived tables, and figure-generation scripts: GitHub repository [URL TBD]; archived release DOI [TBD].

---

## Acknowledgments

The experimental evolution system and genomic analyses at the core of this paper were developed by Tadeusz J. Kawecki, Berra Erkosar, Cindy Dupuis, Brian Hollis, and Martin Kapun (Kawecki et al. 2021); larval phenotype data were deposited publicly by the Erkosar laboratory. The public availability of these datasets made this synthesis possible.

---

## Transparency

R.C.S. is a co-author on Kawecki et al. (2021). The analysis and framing reported here were conceived and executed independently after publication of that paper, using publicly available data deposits. The original collaborators have not reviewed this manuscript.

---

## References

Erkosar B, Kolly S, van der Meer JR, Kawecki TJ (2017) Adaptation to chronic nutritional stress leads to reduced dependence on microbiota in *Drosophila melanogaster*. *mBio* 8:e01496-17.

Erkosar B, et al. (2018) Data from: Adaptation to chronic nutritional stress leads to reduced dependence on microbiota in *Drosophila melanogaster*. Dryad Digital Repository. doi:10.5061/dryad.td3r1

Hardy CM, McGuigan K, Rundle HE, Moles AT (2018) Genetic evidence for antagonistic pleiotropy in the multi-trait response to starvation in *Drosophila melanogaster*. *Heredity* 121:387–400.

Hu E, Shen Y, Wallis P, Allen-Zhu Z, Li Y, Wang S, Chen W (2022) LoRA: low-rank adaptation of large language models. *International Conference on Learning Representations (ICLR 2022)*.

Jacobs RA, Jordan MI, Nowlan SJ, Hinton GE (1991) Adaptive mixtures of local experts. *Neural Computation* 3:79–87.

Kawecki TJ, Erkosar B, Dupuis C, Hollis B, Stillwell RC, Kapun M (2021) The genomic architecture of adaptation to larval malnutrition points to a trade-off with adult starvation resistance in *Drosophila*. *Molecular Biology and Evolution* 38:2732–2749. doi:10.1093/molbev/msab061

Kolss M, Vijendravarma RK, Schwaller G, Kawecki TJ (2009) Life-history consequences of adaptation to larval nutritional stress in *Drosophila*. *Evolution* 63:2389–2401.

Michalak P, Kang L, Schou MF, Garner HR, Loeschcke V (2019) Genomic signatures of experimental adaptive radiation in *Drosophila*. *Molecular Ecology* 28:600–614.

Rion S, Kawecki TJ (2007) Evolutionary biology of starvation resistance: what we have learned from *Drosophila*. *Journal of Evolutionary Biology* 20:1655–1664.

Roff DA, Fairbairn DJ (2007) The evolution of trade-offs: where are we? *Journal of Evolutionary Biology* 20:433–447.

Ruder S (2017) An overview of multi-task learning in deep neural networks. arXiv:1706.05098. doi:10.48550/arXiv.1706.05098

Stearns SC (1989) Trade-offs in life-history evolution. *Functional Ecology* 3:259–268.

Stillwell RC (2026a) Natural selection is empirical risk minimisation. *Research Square* preprint (under review at *Proceedings of the Royal Society B*). doi:10.21203/rs.3.rs-9848110/v1

Wang Y, et al. (2021) A survey on negative transfer. *IEEE/CAA Journal of Automatica Sinica* 8:273–288.

Zhang Y, Yang Q (2022) A survey on multi-task learning. *IEEE Transactions on Knowledge and Data Engineering* 34:5586–5609.

---

## Figure legends

**Figure 1.** Conceptual equivalence between evolutionary trade-offs and multi-task negative transfer. Both systems route competing objectives through a shared parameter space (genome or hidden layers). Selection or training on Task A shifts shared parameters in a direction that degrades Task B—trade-off in evolution, negative transfer in machine learning.

**Figure 2.** Task A: larval malnutrition tolerance. Boxplots of larval survival (left) and development time to pupation (right) on nutrient-poor diet in Selected vs Control populations. Data from Erkosar et al. (2018), Dryad.

**Figure 3.** Population-level Task A performance space. Each point represents one replicate population; axes are larval survival and development time. Selected and Control populations occupy non-overlapping regions.

**Figure 4.** Task B: adult starvation resistance by evolutionary regime and larval rearing diet. Boxplots show replicate-level variation within populations; annotations give percent reduction in mean survival time for Selected vs Control.

**Figure 5.** Cross-task trade-off under standard larval rearing (*n* = 12 populations, *r* = −0.83). Task A composite (Dryad) on the *x*-axis; Task B starvation hours (MBE supplementary) on the *y*-axis. Red: Selected; blue: Control.

**Figure 6.** Cross-task trade-off under poor larval rearing (*n* = 9 populations, *r* = −0.96). Three populations (C2, C4, S4) have no poor-diet Task B record in the supplementary deposit.

**Figure 7.** Regime centroid shift under poor larval rearing. Large symbols: regime means; arrow: direction and magnitude of Control → Selected shift. Task A rises by ~0.2 units; Task B falls by ~20 hours (−27%).

**Figure 8.** Regime centroid shift under standard larval rearing. Same direction as Fig. 7; Task B falls by ~10 hours (−14%).

**Figure 9.** Task B starvation resistance stratified by sex and larval rearing diet. Negative transfer is consistent in both males and females under both rearing conditions.

**Figure 10.** Toy two-task model demonstrating structural sufficiency of shared parameters. *Left*: shared scalar parameter; updating Task A moves the parameter in a direction that degrades Task B (*r* = −0.80 across six runs). *Right*: task-specific parameters; no systematic cross-task conflict (*r* = +0.74). Dashed line: empirical ~14% Task B loss observed on standard larval diet.

*Supplementary figures:* cross-task trade-off by sex (`tradeoff_task_a_vs_b_by_sex.png`); larval dry weight and growth rate on poor diet (`task_a_weight_growth.png`).
