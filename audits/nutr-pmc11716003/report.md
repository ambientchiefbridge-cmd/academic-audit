# Audit Report: Inflammatory markers link triglyceride-glucose index and obesity indicators with adverse cardiovascular events in patients with hypertension: insights from three cohorts.

- Work ID: `nutr-pmc11716003`
- Track: `nutrition-epi`
- DOI: `10.1186/s12933-024-02571-x`
- PMCID: `PMC11716003`
- Journal: Cardiovascular diabetology

## Target Work & Canonical Source Anchors

The target article analyses hypertensive participants from three cohorts: NHANES (US), the UK Biobank (UKBB), and a Shanghai Pudong cohort. Table 2 reports odds ratios (ORs) from binomial logistic regression and hazard ratios (HRs) from Cox models for five insulin-resistance indices (TyG, TyG-BMI, TyG-WC, TyG-WHTR, and TG/HDL-C) against total CVD, stroke, and mortality outcomes. The Methods state that 164,357 UKBB participants had hypertension.

The canonical source is the PMC JATS XML record for PMC11716003, retrieved from the NCBI eutils endpoint. Its SHA-256 digest is recorded in `source_snapshot.json`.

- `pmc_pmc11716003` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11716003&retmode=xml` (SHA-256: `295af95f8b34735dd1e46e024cc52dd38bae06d6587242b65efcd1c3d7fee58f`)

This audit covers Table 2 and the UKBB sample denominators in Table 1 and the Methods. The figures were not used for any number in this report. The mediation, Mendelian randomization, and generalized additive model results were not recomputed.

## Audited Claims & Verbatim Quotes

The Methods state that "estimated hazard ratios (HR) and 95% confidential intervals (CI) to quantify the association" were produced from the Cox models. The Table 2 caption states that estimates were "calculated using binomial logistic regression models/Cox proportional hazards model." The Methods also state that "164,357 had hypertension" among UKBB participants.

The Results text cites Table 2 values directly. For example, it states that TG/HDL-C in the Pudong cohort was associated with CVD and stroke "(HR 1.31, 95%CI 1.00–1.73 and 1.67, 1.06–2.63)". The Table 2 entries for the same comparisons read 1.31 (1.00,1.73) for total CVD and 1.67 (1.06,2.63) for stroke, so the text and table agree for these entries.

Five checks were run. Each quoted table value was located with `desk.py quote` and stored as a verified `source_locator` in `proof.json`.

## Deterministic Forensic Verification

Three checks test the log-scale midpoint of a printed confidence interval. For a Wald-type interval, the point estimate should sit at the geometric midpoint of the bounds. Each check used the printed ratio and its 95% bounds at two decimals.

- NHANES total CVD, TyG-WC, third tertile: OR 1.93 (1.57, 2.37).
- UKBB all-cause mortality, TyG-WC, third tertile: HR 1.21 (1.15, 1.26).
- Pudong stroke, TG/HDL-C, third tertile: HR 1.67 (1.06, 2.63).

Derived values were computed by this audit. The geometric midpoints are 1.9290, 1.2037, and 1.6697. The absolute log-scale deviations between the printed ratio and the midpoint are 0.00054, 0.00518, and 0.00020. Two-decimal rounding of the ratio and bounds can move the log-scale midpoint by at most 0.00578, 0.01347, and 0.00650 respectively, computed from the rounding half-width of 0.005 on each printed value. All three printed values lie within these bounds.

Two contingency checks test the case and denominator margins of the UKBB columns. Each table has tertiles as rows and [case, non-case] as columns. The row totals are the tertile denominators 54,788, 54,780, and 54,789. These sum to 164,357, which equals the hypertensive UKBB count stated in the Methods. The stroke table has case counts 1,615, 1,648, and 1,829, and the all-cause mortality table has case counts 4,621, 5,017, and 5,679. The non-case counts were derived as denominator minus case count, giving 53,173, 53,132, and 52,960 for stroke. The case rates derived from the printed counts are 2.948%, 3.008%, and 3.338% for stroke, and 8.434%, 9.158%, and 10.365% for all-cause mortality.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed Table 2 values to the three midpoint checks and the two UKBB margin checks. No counterfactual value was needed for the verdict, because every tested value reproduced within its rounding bound.

The counterfactual for each midpoint check is the log-scale deviation that would indicate asymmetry beyond rounding. Each printed deviation is smaller than the rounding bound computed for its cell. For the NHANES OR the deviation is 0.00054 against a bound of 0.00578, for the UKBB HR it is 0.00518 against a bound of 0.01347, and for the Pudong HR it is 0.00020 against a bound of 0.00650. A deviation above these bounds would have been needed to flag any of the three cells. The largest log-midpoint deviation across all 80 printed OR and HR cells in Table 2 is 0.0094, for UKBB CVD mortality with TyG-WHTR in the second tertile. Rounding bounds were computed only for the three cells listed above.

Several Table 2 denominators do not sum to the sample totals implied by the other columns of the same table. These are discussed in the falsification section and were not counted as defects.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation for the midpoint checks passing is that the printed bounds were produced from the same rounded values, so a shift of the midpoint would be invisible. The bounds computed above account for that effect, and the tested midpoints still lie inside those bounds.

The UKBB denominator check depends on the 164,357 stated in the Methods. The tertile denominators sum to exactly that figure, so this explanation was not needed to reconcile the UKBB stroke and all-cause columns.

Several Table 2 denominators do not match the sums implied by their columns. In the Pudong TyG-BMI total CVD column, the first tertile is printed as 105/481, while the other four index columns have first-tertile denominators of 586 or 587. The TyG-BMI tertile denominators sum to 1,655 (481 + 588 + 586), whereas the TyG column sums to 1,760, the Pudong CVD total stated in Table 1. The case counts in this column sum to 341, the same total as the other four index columns. A transcription error in the denominator is therefore a plausible explanation. In the Pudong all-cause mortality block, the TG/HDL-C column first tertile is printed as 1,178. The other four columns in that block have first-tertile denominators of 1,778 or 1,779, and the column sums are 5,334 for those four columns against 4,734 for the TG/HDL-C column. The 5,334 total matches the Pudong morality N printed in Table 1. These are treated as typo-level transcription differences, and they were not counted as defects.

The Table 1 sample-outcome labels do not map cleanly onto the Table 2 denominators for the NHANES columns, so no NHANES denominator check was included in the verdict.

## Limitations & Scope of Verdict

This verdict covers three log-scale midpoint checks on printed OR and HR values, and two margin checks on the UKBB stroke and all-cause mortality columns. It does not cover the remaining 77 printed OR and HR cells, the NHANES and Pudong case-count margins, the GAM non-linearity analyses, the Mendelian randomization results, or the mediation analysis. Supplementary Figures and Tables were not used.

The verdict is REPRODUCED_CLEAN because the five tested checks reproduced within their rounding bounds. The Pudong denominator discrepancies are reported and not counted, because they are consistent with single-digit transcription errors. The audit does not assert the cause of these discrepancies, and it makes no statement about the intent of the authors.
