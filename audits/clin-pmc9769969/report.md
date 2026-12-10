# Audit Report: Effect of empagliflozin on circulating proteomics in heart failure: mechanistic insights into the EMPEROR programme.

- Work ID: `clin-pmc9769969`
- Track: `clinical`
- DOI: `10.1093/eurheartj/ehac495`
- PMCID: `PMC9769969`
- Journal: European heart journal (2022)

## Target Work & Canonical Source Anchors

The target is a 2022 proteomics analysis of the EMPEROR-Reduced and EMPEROR-Preserved trials of empagliflozin in heart failure. The analysis uses 1,134 patients from a biobanking substudy, with circulating proteins measured on the Olink Explore 1536 platform at baseline, Week 12, and Week 52. The canonical source is the PMC JATS XML record PMC9769969, cached in the repository. The record lists the registrations NCT03057951 and NCT03057977. The precheck's retrospective-registration screen lists NCT03057951 with the first submission 14 days before the study start, which is below its 90-day threshold, so that entry was not counted. The main analysis table is Table 1, which lists 32 proteins with log2 fold changes, 95% confidence intervals, and false discovery rates before and after adjustment for the change in eGFR. Table 2 lists biological actions for the proteins. Supplementary Methods and Tables are referenced in the text but were not used in these checks.

## Audited Claims & Verbatim Quotes

The text states that "32 of 1283 proteins fulfilled our threshold for being differentially expressed" at Week 12, and that all were increased by at least 10 percent with a false discovery rate below 1 percent. The threshold is defined in the methods as an absolute log2 fold change above log2(1.1), which is 0.1375, together with a false discovery rate q-value below 1 percent. The post hoc sensitivity analysis, adjusting for the change in eGFR, is reported to give no new proteins, to leave five of the six smallest original changes below threshold, to keep the false discovery rate below 5 percent for the remaining 27 proteins, and to keep it below 2 percent for all but four. The text also states that after adjustment, 27 proteins were increased by about 10 percent or more. These are the claims tested here.

## Deterministic Forensic Verification

Three checks were run on Table 1 with the table-ratio verifier. Each check converts a printed log2 fold change and its interval to ratio scale and tests whether the point estimate sits at the log-scale midpoint of the interval within rounding. The IGFBP1 row (0.27, 0.14 to 0.40) and the TfR1 row (0.26, 0.19 to 0.32) are in the before-adjustment column. The RBP2 row (0.15, 0.05 to 0.24) is in the after-adjustment column. All three returned REPRODUCED_CLEAN with no anomalies.

Derived counts, computed from the printed Table 1 values rather than read from the text, were compared with the text. All 32 rows have an absolute log2 fold change above 0.1375, with a minimum of 0.14, and all 32 have a before-adjustment false discovery rate below 1 percent, with a maximum of 0.98. After adjustment, 27 rows have a log2 fold change at or above the threshold, and these are the proteins the text describes as increased by about 10 percent. The five that fall below threshold are CCL16, osteopontin, NPDC1, elafin, and Cystatin-M. Among the 27 remaining proteins, the maximum adjusted false discovery rate is 4.02 percent (RBP2), and four proteins have a rate of 2 percent or more (TMSB10 at 2.18, CCL27 at 2.16, PLA2 at 2.07, and RBP2 at 4.02). These match the text's statements. Across all 32 rows after adjustment, 17 have a false discovery rate below 1 percent, and the text does not state that the adjusted analysis keeps all 32 below 1 percent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the threshold logic. Each protein is kept or dropped by the two-part rule, applied separately to the before and after columns. The sensitivity analysis moves five proteins below threshold and leaves 27 above it. No counterfactual was needed to reproduce the text's counts.

For the three midpoint checks, the log2-scale midpoints are 0.270 for IGFBP1, 0.255 for TfR1, and 0.145 for RBP2. The printed points are 0.27, 0.26, and 0.15. The differences of 0.000, 0.005, and 0.005 are each within the 0.005 rounding half-step on each interval bound, so the midpoint check passes at the printed precision. Because the verifier works on ratio scale, its tolerance is applied to 2 raised to the log2 value, which is a close but not identical stand-in for the printed log2 rounding. This distinction is stated in each check's counterfactual summary.

Two statements in the text were not counted. The text says adjustment "did not meaningfully influence" the effect size for the proteins with the largest effects. In Table 1, IGFBP4 and AFABP4 move from 0.21 to 0.17 after adjustment, a change of about one fifth on the log2 scale, and their rates rise from 0.01 and 0.02 percent to 0.31 percent. The word "meaningfully" is not defined in the paper, so this is recorded for review rather than counted as a defect.

## Falsification Checks & Alternative Explanations

The alternative explanation for the post hoc statements is that the authors used a different threshold for "meaningful" change or a different false discovery rate calculation for the adjusted model. The table gives the adjusted rates directly, so that possibility does not change the recomputed counts. A second explanation for the IGFBP4 and AFABP4 shifts is that they reflect real covariate sensitivity, which the paper describes as modest. The three midpoint checks could pass for a trivially symmetric interval regardless of the underlying analysis, so they test only internal arithmetic. They do not test whether the model or its covariates are appropriate.

The before-adjustment statements are stated against an original model that already adjusts for baseline eGFR, and the paper distinguishes that from the change-in-eGFR sensitivity. This reading is consistent with the table headers. The raw p-value equivalence (a false discovery rate below 1 percent generally corresponding to a raw p-value below 0.0007) cannot be checked without the raw p-values, which are not printed, so that sentence was not verified.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 values, the threshold and sensitivity-analysis statements in the text, and three log-scale midpoint checks. It does not cover Table 2, the Week 52 results, the supplementary methods and tables, the raw proteomic data, or the trial-level data. The Week 52 decrease reported as the one protein at 52 weeks could not be checked because that table is not printed in the cached record. The analysis is secondary to the trials, and the verdict does not assess trial design, the choice of covariates, or the biological interpretation in Table 2. The unresolved point is the word "meaningfully" applied to the IGFBP4 and AFABP4 shifts, which the paper does not define. The REPRODUCED_CLEAN verdict is limited to the arithmetic that could be recomputed from the printed values.
