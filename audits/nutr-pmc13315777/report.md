# Audit Report: Plasma proteomic profiles of lung volume-based phenotypes in tobacco-exposed individuals without spirometric chronic obstructive pulmonary disease

- Work ID: `nutr-pmc13315777`
- Track: `nutrition-epi`
- DOI: `10.1093/annalsats/aaoag051`
- PMCID: `PMC13315777`
- Journal: Annals of the American Thoracic Society (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc13315777` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13315777&retmode=xml` (cached full text used for all quotes and values)

The article analyses SomaScan v4.0 plasma proteomes from 1959 tobacco-exposed participants with preserved spirometry in the COPDGene cohort, comparing lung-volume-based phenotypes ([TLC]high, [FRC/TLC]high, both, and a low-risk reference). Its only printed table is Table 1, a baseline characteristics table with cell means, standard deviations and counts across five columns: the four mutually exclusive groups and the total. The Methods state that the categories are mutually exclusive, so the four group columns partition the total. The audit uses Table 1 only. Proteomic differential-expression counts and machine-learning AUCs are described in the text and are not recomputable from the printed material.

## Audited Claims & Verbatim Quotes

The Methods define the partition used for the table: "Mutually exclusive categories were then created: (1) high TLC but not high FRC/TLC ([TLC] high ), (2) high FRC/TLC but not high TLC ([FRC/TLC]" and the adjustment sentence "Lung volume measures were adjusted for age, sex, height, and weight." The printed group sizes are 564, 89, 564 and 742, with a total of 1959.

Three Table 1 rows were checked against their printed all-participant means. Age is printed as 63.5 (8.3). Pack-years are printed as 37.5 (20.7). Total lung capacity is printed as 5.33 (1.26) litres. The quotes for each row are stored in the proof bundle as verified JATS table locators.

The abstract reports 17% (133 out of 761) of pre-COPD participants developing spirometric COPD against 8% (37 out of 471) of low-risk participants. The counts 133 and 761 and the percentages were recomputed: 133 divided by 761 is 17.5 percent, and 37 divided by 471 is 7.9 percent. The Table 1 progression counts (56, 14, 63 and 37) sum to 170, and the pre-COPD subtotal (56 + 14 + 63 = 133) matches the text.

## Deterministic Forensic Verification

The kernel check is the table_ratio_and_subgroup mode subgroup_weighted_mean_conservation. Each row supplies the four group sizes and group means from Table 1 and the printed all-participant mean. The kernel computes the subgroup-weighted mean and tests whether it lies within the combined rounding bounds of the printed values.

Printed values are the group sizes, group means and all-participant means. Derived values are the weighted means, which the kernel computed from the printed group sizes and means.

Results for the three clean checks:

| Row | Group means | Derived weighted mean | Printed all-participant mean | Kernel verdict |
|---|---|---|---|---|
| Age, years | 62.8, 63.3, 63.0, 64.4 | 63.49 | 63.5 | REPRODUCED_CLEAN |
| Pack-years | 38.6, 44.6, 36.7, 36.5 | 37.53 | 37.5 | REPRODUCED_CLEAN |
| TLC, litres | 4.57, 6.27, 6.37, 5.01 | 5.33 | 5.33 | REPRODUCED_CLEAN |

The group sizes sum to 1959 (564 + 89 + 564 + 742), which equals the printed total. The derived weighted means above used those sizes.

The height row returned RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY when the printed values were entered as they appear. The printed value for the [TLC]high group is 179.8 cm. Replacing only that cell with 169.8 cm gives a weighted mean of 168.96 cm, which rounds to the printed 169.0 cm. The height row is therefore a single-cell discrepancy and is not counted as a finding.

The counts also reconcile exactly: the female counts sum to 1033 (305 + 44 + 283 + 401), matching the printed total, and the current-smoker counts sum to 743 (283 + 50 + 164 + 246), matching the printed total. These are exact integer sums rather than rounded statistics, so they are not counted as checks.

Discrepancies seen but not counted:

1. Height, [TLC]high group (single cell). The printed 179.8 cm is inconsistent with the other cells and the printed total. Replacing it with 169.8 cm reproduces the total within rounding. This is a single-cell typo and is excluded under the rounding and typo rule.
2. Adjusted odds ratios for the two progression outcomes. The abstract gives aOR 2.90 (95% CI 1.62 to 5.18, P < .001) for progression to GOLD stage 2 or higher and aOR 3.29 (95% CI 1.41 to 7.69, P = .005) for PRISm. The results body gives the reverse pairing, aOR 3.29 for GOLD stage 2 or higher and aOR 2.90 for PRISm. Both pairings give the same significance decisions. No kernel in this repository checks an odds ratio against printed data here, so the swap is recorded and not counted.
3. Differentially expressed proteins between [TLC]high and low-risk groups. The abstract reports 165 upregulated and 145 downregulated proteins (310 in total). The results section reports 146 upregulated and 106 downregulated (252 in total) for the same comparison. No kernel covers protein counts, so the mismatch is recorded and not counted.
4. Machine-learning AUC. The results report an AUC of 0.83 (95% CI 0.80 to 0.85) for the primary model. The limitations report model AUCs "ranging from 0.61 to 0.82". The limitations range may describe other models, so the difference is not counted.
5. Table 1 progression percentages use the total at visit 2 as denominator. For example, 56 of 564 is 9.9 percent, which matches the printed value, while 56 of 322 visit-3 participants would be 17.4 percent. The printed denominators are the visit-2 totals, so no mismatch is counted; the denominator is noted for readers.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The weighted mean is an average of the four group means, each weighted by its group size. Because group sizes are large and mostly similar (564, 89, 564 and 742), a single cell error moves the weighted mean by its size share. For the height row, the one-cell change from 179.8 to 169.8 cm moves the weighted mean from 171.83 cm to 168.96 cm, a change of 2.87 cm. That change is the whole discrepancy. No counterfactual is needed for the clean checks, since their derived means already lie within the rounding bounds of the printed all-participant values.

The kernel runs used the printed total of 1959 as total_n. The group sizes sum to that same 1959, so the choice of total does not change the weighted mean.

## Falsification Checks & Alternative Explanations

Alternative 1: the all-participant column is a different population from the four group columns. The Methods state that the four groups are mutually exclusive and cover the analysed cohort, and their sizes sum to 1959. Under that reading the weighted means must match the total, and the three clean rows do.

Alternative 2: the printed means are adjusted rather than raw means. The Methods say covariate adjustment applies to lung volume measures and to the outcome models, but the Table 1 rows are descriptive means with standard deviations. The audit takes them as raw descriptive values. If they were adjusted, the subgroup weighted mean would not be expected to reproduce the total; the three clean rows do reproduce it, which is consistent with raw values.

Alternative 3: the height outlier is genuine. The [TLC]high group has a height mean 11 cm above the other groups while its sex composition (283 of 564 female) is similar to the others (305 of 564 for the [FRC/TLC]high group). A mean height of 179.8 cm would require a much larger male share or a different population. The paper gives no explanation, and the single-cell change reproduces the total exactly, so a transcription error is the more likely explanation. The audit does not establish which value is printed in error.

Alternative 4: the abstract and results body swap refers to two different analyses. Both passages name the same two outcomes with the same confidence intervals and P-values, so the pairing is the same analysis reported twice with the labels reversed. The audit does not establish which pairing is correct.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It rests on three subgroup-weighted-mean checks on Table 1, each reproducing its printed all-participant mean within rounding, and on the Methods sentence that establishes the four groups as mutually exclusive. The verdict is limited to internal arithmetic consistency of the one printed table. The audit does not recompute the proteomic analysis, the differential expression tests, the machine-learning models, or the pathway enrichment, because none of those results are printed in recomputable form.

The height discrepancy and the odds-ratio swap are both recorded as not counted. Neither changes the verdict under the bundle rules. The audit does not conclude that either printed value is wrong, and it does not identify the source of the height cell.
