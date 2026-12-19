# Audit Report: Dorsal Raphe Dual Serotonin-Glutamate Neurons Drive Reward by Establishing Excitatory Synapses on VTA Mesoaccumbens Dopamine Neurons.

- Work ID: `psyc-pmc6489450`
- Track: `psych-behavior`
- DOI: `10.1016/j.celrep.2019.01.014`
- PMCID: `PMC6489450`
- Journal: Cell reports

## Target Work & Canonical Source Anchors

- `pmc_pmc6489450` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6489450&retmode=xml` (SHA-256: `02ed662f866a4459a3fb632e8de06b3818fabe4e783add93dfcc8d64a5dba5ca`)

The target study is a mouse neuroanatomy and electrophysiology report on serotonin (SERT) and VGluT3 terminals in the ventral tegmental area (VTA). It includes immunolabeling counts from four mice (14,342 counted terminals), slice and in vivo experiments with printed n values (for example n = 9, n = 4 and n = 6), in vivo voltammetry, microdialysis, and conditioned place preference. The audit scope is limited to the statistics that the JATS full text prints in recomputable form. The source snapshot was retrieved from the PMC efetch endpoint and its hash is recorded above.

## Audited Claims & Verbatim Quotes

Three paired t statistics in the immunolabeling results were audited. Each is quoted from the JATS full text:

- "67.66% ± 1.43% were SERT-only and 32.34% ± 1.43% were dual SERT-VGluT3 terminals ( Figure 1B ; t (3) = 12.33, p = 0.0011)."
- "61.17% ± 2.59% were from SERT-VGluT3 terminals (t (3) = 4.313, p = 0.0230; 150 of 251 SERT-VGluT3 terminals)"
- "36.99% ± 3.72% from SERT-only terminals (36.99% ± 3.72%, t (3) = 3.498, p = 0.0395; 180 of 535 SERT-only terminals)"

The statistics section names the test family: "performed by paired t test, one-way ANOVA or two-way ANOVA when applicable." The Figure 1B legend names the paired t test explicitly. The comparison behind the second and third t values is not named in the text.

## Deterministic Forensic Verification

Three nhst rows were run and all three were sealed as REPRODUCED_CLEAN. Each row recomputes the two-tailed p value from the printed t statistic with three degrees of freedom. The recomputed values are 0.001149 for t = 12.33 (printed 0.0011), 0.022955 for t = 4.313 (printed 0.0230), and 0.039538 for t = 3.498 (printed 0.0395). All three agree with the printed p values at four decimal places. These p values are derived by the verifier from printed t values and are not read from a figure.

A further derivation was computed by hand for the first t value. The printed percentages 67.66% and 32.34% sum to 100 with identical SEM values of 1.43, which is consistent with complementary per-mouse proportions. Under that reading the paired difference has mean 35.32 and SEM 2.86, giving t = 12.35. Across the printed rounding bounds of the mean and SEM, t ranges from 12.30 to 12.40, which contains the printed 12.33. This derivation is computed from printed values and is not counted as a separate check.

The second and third t values also fit a one-sample comparison against 50 percent on the printed means and SEM values: (61.17 - 50) / 2.59 = 4.31 and (50 - 36.99) / 3.72 = 3.50. The paper does not state that null, so this reading is not counted. Other paired-statistic and percentage rows in the text were not recomputable because per-mouse values are not printed. The percentage 96.3% of TPH neurons coexpressing eYFP (n = 2,371) is consistent with 2,283 or 2,284 positive neurons; a percentage of this kind is not counted as substantive.

Rows run: 3. Rows sealed: 3. No row missed its rounding bound.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three verified statistics and their dependence on printed values only. For the first row, a shift of 0.01 percentage points in the printed mean moves the derived t by about 0.007, and a shift of 0.005 in the printed SEM moves it by about 0.04. The printed t of 12.33 sits inside the rounding interval of 12.30 to 12.40, so the first row passes without any printed value being altered. None of the three rows depends on a figure image.

## Falsification Checks & Alternative Explanations

The paper uses paired t tests in its methods statement, and the first row matches a complementary paired reading. For the second and third rows, the one-sample-against-50-percent reading also reproduces, so an alternative explanation is that the same test family was applied to a different null. The paper does not specify which, and no per-mouse data are printed, so neither reading is counted beyond the p recomputation from printed t and df.

No counted row was adjusted, excluded, or re-weighted by the verifier. The kernel flagged the three nhst rows as MINOR_NHST_DRIFT on its strict comparison of the printed p value; on the printed rounding of four decimal places, each printed p value matches its recomputed value, so these rows are sealed as clean and the drift flag is recorded here as a discrepancy only.

No discrepancy in these three rows changes a significance decision. All three printed p values are below 0.05 and the recomputed values are below 0.05 as well.

## Limitations & Scope of Verdict

The verdict covers three recomputable t statistics in one results paragraph and nothing else. Most of the paper is wet-lab work: patch-clamp recordings, electron microscopy, in vivo voltammetry, microdialysis, and behavioral tests. Those results are reported as means with SEM or as ANOVA F statistics with degrees of freedom and were not audited, because per-animal and per-cell values are not printed and the ANOVA rows are beyond the scope of this pass. The supplementary material was not read by the verifier.

The verdict is REPRODUCED_CLEAN on three substantive checks only. It does not assess the biological interpretation, the experimental design, the choice of controls, or the reproducibility of the viral and optogenetic methods. Neutral factual reporting is used throughout. Values are labeled as printed, derived, or computed; no figure image was read.
