# Audit Report: Statin therapy and risk of Alzheimer's and age-related neurodegenerative diseases.

- Work ID: `nutr-pmc7687291`
- Track: `nutrition-epi`
- DOI: `10.1002/trc2.12108`
- PMCID: `PMC7687291`
- Journal: Alzheimer's & dementia (New York, N. Y.)

## Target Work & Canonical Source Anchors

The target is a retrospective claims-based cohort study. It compares patients with a statin charge against propensity-score-matched patients without one, and reports incidence of Alzheimer's disease (AD), dementia, multiple sclerosis (MS), Parkinson's disease (PD), amyotrophic lateral sclerosis (ALS) and a combined neurodegenerative disease (NDD) outcome. The only canonical source anchored for this audit is the JATS XML full text of PubMed Central record PMC7687291, cached by the desk and identified by the SHA-256 anchor below.

- `pmc_pmc7687291` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7687291&retmode=xml` (SHA-256: `6b9d8c04b28d6191ecbb06ed66628557d0753e73f675ca99aa4f89e36db90a31`)

The JATS metadata gives a received date of 2020-07-17, an accepted date of 2020-10-09 and a published date of 2020-11-25. The precheck found one Crossref correction linked to the target DOI, `10.1002/trc2.70027`. That correction was not retrieved and was not compared against the printed values. The supplementary tables (Tables S1 to S3) are not in the cached source, so statements that depend on them are outside the scope of this verdict.

The results give a matched population of 144,214 statin-exposed and 144,301 non-exposed patients. The enrolled total is printed as 288,515 in the abstract and as 288,602 in the results text. Table 2 reports incidence percentages that correspond to a denominator of 132,990 in each group, not to the matched sizes. The audit treated the Table 2 denominator as the one consistent with the printed percentages and recorded the difference as an uncounted discrepancy below.

## Audited Claims & Verbatim Quotes

The audit recomputed five printed comparisons. Each quote below was extracted with `desk.py quote` from the cached JATS full text.

1. Alzheimer's disease incidence, with the statin and control counts and the reported relative risk: "1463 of 132,990 [1.10%] vs 3151 of 132,990 [2.37%]; relative risk [RR], 0.4643; 95% confidence interval [CI], 0.44-0.49; P < .001".
2. Dementia incidence: "4029 of 132,990 [3.03%] vs 7164 of 132,990 [5.39%]; relative risk [RR], 0.56; 95% CI, 0.54-0.58; P < .001".
3. The all-NDD combined comparison, as printed in Table 2: 4,790 statin-exposed and 8,508 control patients, with percentages 3.60% and 6.40%, relative risk 0.56 and 95% CI 0.54 to 0.58. The table title quoted was "TABLE 2 Relative risk of propensity score matched patients developing NDDs after receiving statins".
4. Fluvastatin, the single non-significant estimate: "Fluvastatin showed no significant change in the associated risk of developing NDD (RR, 0.91; 95% CI, 0.65-1.30; P = 0.71)".

The methods section states that patient demographic statistics and incidence statistics were analyzed with unpaired two-tailed t-tests or chi-square tests, as appropriate. The check's methods field carries the verbatim sentence, which reads "Patient demographic statistics (Table 1 ) and incidence statistics were analyzed using unpaired two-tailed t-tests or chi-square tests, as appropriate". The results text gives the statin group as "144,214 patients (mean [standard deviation (SD)] age, 67.22 [3.8] years) exposed to statin therapies, and 144,301".

## Deterministic Forensic Verification

Five deterministic checks were run through `desk.py seal`. Two are `contingency` checks on the Table 2 2x2 incidence tables, using the printed percentages with a denominator of 132,990 in each group and a printed p-value bound of P < .001. Three are `table_ratio_and_subgroup` log-ratio CI midpoint checks on the printed relative risks for AD (0.4643, CI 0.44 to 0.49), dementia (0.56, CI 0.54 to 0.58) and fluvastatin (0.91, CI 0.65 to 1.30).

Each comparison was also recomputed outside the kernel in Python. The values below are derived from the printed counts, and the printed percentages are reproduced at the 132,990 denominator. For AD, 1463/132,990 is 1.10% and 3151/132,990 is 2.37%. The risk ratio 1463/3151 is 0.4643, and the Wald 95% interval on the log scale is 0.437 to 0.494, which rounds to the printed 0.44 to 0.49. The chi-square statistic without continuity correction is about 628 on one degree of freedom, far below the threshold for P < .001. For dementia, 4029/132,990 is 3.03% and 7164/132,990 is 5.39%, with a ratio of 0.5624 and interval 0.542 to 0.584, which rounds to the printed values. For the combined NDD comparison, 4790 and 8508 give 3.60% and 6.40%, with a ratio of 0.5630.

For fluvastatin, the geometric midpoint of the printed interval 0.65 to 1.30 is 0.919. Allowing each printed bound to vary by half a unit in its second decimal, the midpoint lies between about 0.914 and 0.925. The printed point estimate 0.91 is a rounding of a value between 0.905 and 0.915. The two ranges overlap only between about 0.914 and 0.915, so this check is consistent but sits at the edge of the rounding range. The kernel returned `REPRODUCED_CLEAN` for this row as well.

The number needed to treat values in Table 2 (78.79 for AD, 42.42 for dementia, 35.77 for the combined group, 230.9 for PD, 1371 for MS and 3410 for ALS) each match the reciprocal of the printed-count risk difference at the 132,990 denominator (derived). The ALS statin percentage printed as 0.02% corresponds to 33/132,990, which is 0.0248% (derived) and rounds to 0.02% at two decimals.

Two discrepancies were found and are not counted as computational defects in this verdict. First, the matched group sizes in Table 1 (age, sex, ethnicity and region categories each sum to 144,214 and 144,301, checked by hand) do not match the denominators implied by the Table 2 percentages, which are 132,990 for each group. Second, the seven per-statin group sizes printed in the results (lovastatin 14,185, atorvastatin 53,554, pravastatin 40,225, simvastatin 71,140, rosuvastatin 20,675, fluvastatin 493, pitavastatin 887, and ezetimibe/simvastatin 4,200) sum to 205,359 (derived). That sum exceeds the 144,214 statin-exposed patients. The text does not say whether a patient can appear in more than one statin group, so the sum cannot be reconciled from the printed text alone.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the chain from the canonical source through the kernel checks to the verdict. It contains no numerical values beyond its labels.

The counterfactual question is which denominator reproduces the printed percentages, and which one matches the stated group sizes. Using the printed counts with the matched sizes of 144,214 and 144,301 in place of 132,990 gives AD percentages of 1.01% and 2.18% (derived), against the printed 1.10% and 2.37%. Under that alternative the AD ratio is 0.4646 with interval 0.437 to 0.494 (derived), so the ratio is essentially unchanged. The absolute difference would move from 1.27 to 1.17 percentage points (derived), and the number needed to treat would move from 78.8 to 85.5 (derived). For dementia the same alternative gives 2.79% and 4.96% (derived), a ratio of 0.5627 (derived), and a number needed to treat of 46.1 instead of the printed 42.4 (derived).

The printed percentages are reproduced only by the 132,990 denominator. The relative risks are insensitive to the choice between the two denominators at the printed precision. The absolute risks and numbers needed to treat do depend on the choice, and the paper does not explain the difference. No alternative value was needed to reproduce any printed relative risk.

The rounding bounds of the printed AD percentages were also examined. Rounding 1.10% and 2.37% to their half-unit intervals and dividing gives a ratio between about 0.461 and 0.467 (derived), which contains the printed 0.4643. The printed ratio is therefore consistent with the rounded percentages as well as with the exact counts.

## Falsification Checks & Alternative Explanations

The falsification fields required by the catalog were completed for each check. Each `contingency` and `table_ratio_and_subgroup` check carries a methods quote from the statistical analysis section. Because every check returned `REPRODUCED_CLEAN`, no decision-level falsification fields such as tailedness or threshold checks were needed.

Two alternative readings of the denominator difference were considered. One is a transcription error in Table 2 percentages. The printed counts and the printed percentages agree with each other at the 132,990 denominator for every row checked, which argues against a single transcription error in the percentage column. The other is that the matched sizes in Table 1 and the results describe a different analysis population from the one used for Table 2. The text does not state this, so the audit records the difference without choosing between the two readings.

The overlap of AD and dementia diagnosis codes, which the limitations section mentions, does not change the recomputed ratios, because each outcome is counted separately. It does mean the AD and dementia comparisons are not independent events. The per-statin group sizes that sum past the statin-exposed total have a possible reading in which one patient contributes to more than one statin group. The paper does not state this, so it is recorded as a reporting gap.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the JATS full text and the five recomputed comparisons above. It does not assess the claims-based design, the propensity-score covariates, the matching procedure, the index-date rule that assigns the control group an index date six months after the first claim, or the pathway analysis. The supplementary Tables S1 to S3 were not available in the cached source, so the per-statin adherence rates, the statin code lists and the ICD code lists could not be checked.

The methods section describes 1,959,483 patients with non-melanoma skin cancer as the subset from which the study population was selected. The audit could not reconcile that description with the stated inclusion criteria from the printed text, and it is recorded as an unresolved description issue. The fluvastatin check is consistent but sits at the edge of its rounding range.

The verdict is REPRODUCED_CLEAN for the five recomputed comparisons. It is not a statement about the correctness of the study design or the causal reading of the reported associations. The denominator difference, the per-statin group-size sum and the population description are reported as uncounted discrepancies for the reader.
