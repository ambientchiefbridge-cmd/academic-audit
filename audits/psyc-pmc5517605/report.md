# Audit Report: Enhanced Learning through Multimodal Training: Evidence from a Comprehensive Cognitive, Physical Fitness, and Neuroscience Intervention.

- Work ID: `psyc-pmc5517605`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-017-06237-5`
- PMCID: `PMC5517605`
- Journal: Scientific Reports

## Target Work & Canonical Source Anchors

This randomized trial enrolled 518 healthy young adults, of whom 318 completed a 16-week intervention across five arms: computer-based cognitive games (Games, n = 59), exercise plus games with sham stimulation (EG, n = 68), exercise plus games with active brain stimulation (ESG, n = 61), an active visual-search control (AC, n = 66), and a passive control (PC, n = 64). The audit used the PMC JATS full text cached for PMC5517605. No trial registry identifier is printed in the article, so no registry comparison was made. The article has one table (Table 1, ANCOVA results for four constructs and twelve transfer tasks) and two figures of training curves. The supplementary tables were not retrieved.

- `pmc_pmc5517605` (`jats_xml`): cached as `PMC5517605_fullText.xml` in the repository cache for this work id.

## Audited Claims & Verbatim Quotes

The Participants paragraph states the balance tests: "Subject attrition was not related to condition, χ 2 (4, n = 518) = 2.85, p = 0.58, nor were there group differences in gender ( χ 2 (4, n = 318) = 7.86, p = 0.10), age ( F (4, 313) = 1.87, p = 0.12), or education ( X 2 (4) = 1.88, p = 0.76)." The Assessments paragraph states "F (4,305) = 11.46, p < 0.001, η p 2 = 0.13" for the group-by-assessment interaction on VO2 max. The Results state that only Keep Track among the twelve transfer tasks reached significance (Table 1, p = 0.01).

The Conditions paragraph gives the sex counts by arm: Games 27 female and 32 male, EG 29 female and 39 male, ESG 40 female and 21 male, AC 32 female and 34 male, and PC 32 female and 32 male. These sum to 318 completers and match the arm sizes given in the Results (Games 59, EG 68, ESG 61, AC 66, PC 64).

## Deterministic Forensic Verification

Five substantive checks were sealed. Each recomputes a printed inferential statistic from a printed test statistic and printed degrees of freedom, or from printed group counts.

1. Gender by arm (contingency). The five-by-two table of printed sex counts gives a Pearson chi-square of 7.861 on 4 degrees of freedom, p = 0.0968, which rounds to the printed 7.86 and 0.10. This is the only check that uses counts rather than a printed statistic, and it reproduces exactly.
2. Attrition (chi-square). A chi-square of 2.85 on 4 degrees of freedom gives p = 0.5832, which rounds to the printed 0.58.
3. Education (chi-square). A chi-square of 1.88 on 4 degrees of freedom gives p = 0.7578, which rounds to the printed 0.76.
4. Age (F). F(4, 313) = 1.87 gives p = 0.1155. The printed 0.12 is consistent with this value at two decimal places (the rounding window for 0.12 begins at 0.115). The precheck flagged this row as minor drift because it compared against the exact value 0.12, but the difference is within the half-unit rounding tolerance and is not a finding.
5. VO2 max interaction (F). F(4,305) = 11.46 gives p = 1.1e-8, consistent with the printed p below 0.001. The stated partial eta squared, 11.46 x 4 / (11.46 x 4 + 305) = 0.131, rounds to the printed 0.13.

Rows run: 5 sealed checks from the balance and interaction statistics in the text, plus 16 rows of Table 1 (four constructs and twelve tasks) for which F and p were recomputed as an informal pass. The Table 1 rows use a residual degrees of freedom that is not printed. Every Table 1 p reproduces within the half-unit rounding window at a residual df near 312 (for example Keep Track F = 3.30 gives p = 0.0114, printed 0.01; IFR Pictures F = 1.15 gives p = 0.333 at df 312, and the rounding window for F = 1.145 to 1.155 includes p values that round to 0.34). These 16 rows are reported as inconclusive and not sealed.

Rows sealed: 5. Rows that reproduce within rounding but are not sealed: 16. Rows that fail: none.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the logic of the sealed checks. Each printed test statistic and its degrees of freedom are combined to recompute p, which is then compared with the printed value at the printed number of decimal places.

Printed values are the statistics, degrees of freedom and sex counts. Derived values are the recomputed p values and the partial eta squared check, computed by the kernel from the printed values. The sex counts were read from the Conditions paragraph, not from a figure.

Sensitivity. The Table 1 F tests do not print their residual degrees of freedom. The reconciliation assumed a residual df near 312, which is 318 minus 5 groups minus 1 covariate. Each F value is printed to two decimals, so the rounding window for each recomputed p is set by the F value at plus or minus 0.005. All 16 Table 1 rows reconcile within the rounding window for every residual df from 88 to 371, including the assumed 312. No row changes its significance decision (p below or above 0.05) for any df from 20 to 999 tested.

The counterfactual effect of the sealed balance checks on the training or transfer conclusions is not computed. The balance checks do not enter those analyses directly.

## Falsification Checks & Alternative Explanations

Benign alternative 1, residual df for Table 1. Residual df from 20 to 999 was tested for each Table 1 F value. All 16 rows reconcile within rounding for df 88 to 371, and no decision changes at any df tested.

Benign alternative 2, chi-square df. The attrition, education and gender tests use df 4 for five groups, which matches the printed df. The gender df is fixed by the five-by-two table, so no alternative df was applicable to that check.

Benign alternative 3, the rounding of the printed F. The age F was tested at its printed value and at the edges of its rounding window (1.865 and 1.875). The p values for these edges (0.1164 and 0.1146) bracket the printed 0.12, so the printed value is reproduced within rounding.

Falsification fields. The Methods do not describe the balance tests beyond the Participants paragraph. The statistical choice for the balance tests (chi-square for categorical balance and F for age) is stated in the text, so the methods quote used for each check is the sentence that prints the statistic.

Assumption. The Table 1 rows assume the same residual df across constructs and tasks, which the article does not state.

## Limitations & Scope of Verdict

The verdict covers only the recomputable balance and interaction statistics printed in the main text and the sex counts printed in the Conditions paragraph. It does not cover the training-curve results, the session-20 comparisons, the transfer ANCOVA results in Table 1 beyond the rounding check, the CFA fit indices, or the expectation-score analysis, because those depend on model output, supplementary tables or figure values that are not printed in the main text. The supplementary tables (Supplemental Tables 1 and 2) were not retrieved.

The gender check depends on the sex counts printed in the Conditions paragraph matching the counts used in the test. They do, and the recomputed chi-square matches the printed value, which supports that the counts are the ones analyzed.

The attrition test uses n = 518 and is reported as printed. Per-arm enrollment counts are not printed, so the attrition chi-square itself could not be recomputed from counts and was checked from its printed statistic and df only.

The verdict is REPRODUCED_CLEAN. No discrepancy was found that changes a printed decision. The precheck minor-drift flag on the age F is inside the rounding tolerance and is not counted.
