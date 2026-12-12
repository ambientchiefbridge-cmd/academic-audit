# Audit Report: Genomic correlates of clinical outcome in advanced prostate cancer

- Work ID: `psyc-pmc6561293`
- Track: `psych-behavior`
- DOI: `10.1073/pnas.1902651116`
- PMCID: `PMC6561293`
- Journal: Proceedings of the National Academy of Sciences

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML full text for PMC6561293 (`pmc_pmc6561293`), recorded in `source_snapshot.json`. The paper reports a cohort of 429 patients with metastatic castration-resistant prostate cancer (mCRPC), from whom 444 tumors underwent whole-exome sequencing and 332 tumors from 323 patients underwent RNA sequencing. These counts are printed in the Results section. The association analyses use n = 128 patients who started a first-line androgen receptor signaling inhibitor (ARSI) and, for time on treatment, n = 108 of those patients. These sample sizes are printed in the Table 1 header and the Methods section.

The work metadata lists five NCT identifiers (NCT02525068, NCT02854436, NCT02952534, NCT02987543, NCT03310541). The corresponding registry JSON files are anchors in `source_snapshot.json` but were not used for any check in this audit.

## Audited Claims & Verbatim Quotes

The audit covers the three multivariable relative risks printed in Table 2, the table that reports the association of RB1 alteration with overall survival and with time on treatment after the first-line ARSI. The printed values are: RB1 positive versus negative for overall survival, 3.31 (95% CI 1.64, 6.67); RB1 positive versus negative for time on treatment, 6.56 (95% CI 2.94, 14.62); and RB1 negative with AR positive versus RB1 negative with AR negative for time on treatment, 1.86 (95% CI 1.18, 2.95). The text states that relative risks are reported from a Cox proportional hazards model. The quoted methods sentence is "with relative risk reported based on the Cox proportional hazards model", extracted with `desk.py quote`. Each Table 2 quote below was obtained through `desk.py quote` and is stored in the corresponding check in `proof.json`.

The text also states that the concordance probability estimates for RB1 were 0.82 and 0.77 for survival and time on treatment. Table 1 prints 0.818 and 0.768 for the same comparisons, which round to 0.82 and 0.77 at two decimals. This agreement is a rounding comparison of printed values and was not counted as a check.

## Deterministic Forensic Verification

Three checks of kind `table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, were run with the repository kernel. Each check takes the printed ratio, the lower and upper bound, two decimals, ratio kind RR, and a 95 percent level. The kernel tests whether the ratio lies at the geometric midpoint of its interval within rounding, and whether the interval contains the point estimate. No P value was printed alongside these rows, so no P value comparison was performed.

Check 1 (RB1 positive, overall survival): printed 3.31 (1.64, 6.67). The kernel returned REPRODUCED_CLEAN with no anomalies. The implied log-scale midpoint is 3.307, and the asymmetry statistic is 0.0022.

Check 2 (RB1 positive, time on treatment): printed 6.56 (2.94, 14.62). The kernel returned REPRODUCED_CLEAN with no anomalies. The implied log-scale midpoint is 6.556, and the asymmetry statistic is 0.0014.

Check 3 (RB1 negative with AR positive, time on treatment): printed 1.86 (1.18, 2.95). The kernel returned REPRODUCED_CLEAN with no anomalies. The implied log-scale midpoint is 1.866, and the asymmetry statistic is 0.0132.

Values derived by this audit, outside the kernel output, are listed here. For each row, the log-scale standard error was taken as the interval half-width divided by 1.96. The Wald z statistic is log(RR) divided by that standard error, and the two-sided P value is the normal tail probability at that z. For RB1 positive overall survival the standard error is 0.3579, z is 3.344, and P is 0.0008. For RB1 positive time on treatment the standard error is 0.4092, z is 4.597, and P is 4.29e-06. For RB1 negative with AR positive the standard error is 0.2338, z is 2.655, and P is 0.0079. These P values are derived from the printed intervals and are not printed values in the paper.

Rounding bounds were computed by moving each printed interval bound by plus or minus 0.005. Under that movement, the geometric midpoint for overall survival lies between 3.3011 and 3.3137. The printed ratio 3.31 has a rounding interval of 3.305 to 3.315, and the overlap is 3.3050 to 3.3137, which is non-empty. For time on treatment in RB1 positive, the geometric midpoint lies between 6.5494 and 6.5628, the rounding interval of 6.56 is 6.555 to 6.565, and the overlap is 6.5550 to 6.5628. For RB1 negative with AR positive, the geometric midpoint lies between 1.8602 and 1.8713, the rounding interval of 1.86 is 1.855 to 1.865, and the overlap is 1.8602 to 1.8650. Each overlap is non-empty, so each printed row is consistent with its interval within printed rounding.

Table 1 contains further printed P values and concordance estimates, and the text reports a P value of 0.62 for an AR-V7 cutpoint. These values have no printed test statistic or interval from which the kernel could recompute them, so they were not checked. The text also reports 41 of 366 evaluable cases with neuroendocrine or small-cell features as 11.2 percent. The derived ratio is 41 divided by 366, which equals 11.20 percent, consistent with the printed percentage. This is a single arithmetic comparison and was not counted as a verified check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three Table 2 intervals on a log scale, with the printed point estimate and the geometric midpoint recomputed by this audit. The sensitivity question asked here is which printed point estimate would have been consistent with the printed interval under rounding. For each row, the printed point estimate can take any value in the rounding interval of its printed two-decimal value, provided that value also lies in the range of geometric midpoints reachable by moving the printed interval bounds. For overall survival, any point estimate from 3.305 to 3.3137 is consistent. For time on treatment in RB1 positive, any point estimate from 6.555 to 6.5628 is consistent. For RB1 negative with AR positive, any point estimate from 1.8602 to 1.8650 is consistent. The printed two-decimal values are consistent with these ranges because their rounding intervals overlap them. For 1.86, the rounding interval of 1.855 to 1.865 overlaps the range 1.8602 to 1.8650.

No counterfactual change to the printed values was needed to reach the clean verdict, so no counterfactual summary was recorded. The sensitivity bounds above are the full range of values that remain consistent with the printed intervals, and they are derived from the printed numbers only.

## Falsification Checks & Alternative Explanations

Each check carries the methods quote required for the REPRODUCED_CLEAN verdict, namely "with relative risk reported based on the Cox proportional hazards model". The quote confirms that the printed ratios are relative risks from a Cox model. A Wald-type interval from a Cox model is symmetric on the log scale, and the kernel's symmetry test applies to that form. An alternative explanation is that the intervals were produced by a profile-likelihood or bootstrap method, which would not be symmetric on the log scale. The paper does not disclose an asymmetric method, and the kernel found the log-scale midpoints consistent with the printed points, so the symmetric reading is not contradicted by the printed values.

A second alternative is that the RR column mixes hazard ratios with another estimate. The text labels all three values as relative risks and does not state a different estimand, so this audit reports them under the printed label. A third alternative is that the published intervals were rounded from values with more decimal places. The rounding overlaps above show that this is consistent with the printed values, and this audit did not need to assume any unprinted digits beyond the two decimals shown.

## Limitations & Scope of Verdict

This verdict covers only the internal arithmetic of the three Table 2 rows that print both a ratio and a 95 percent interval. It does not cover the univariate Table 1 P values, the concordance estimates beyond the text comparison above, the Kaplan-Meier curves, or the figures. The underlying individual-level records were not available, so no outcome was recomputed from raw records, and the univariate P values could not be checked because no test statistic or interval was printed for them. The supplementary tables and the ClinicalTrials.gov records were not used for any check. The P values stated as derived above come from normal approximations to the printed intervals and are not the authors' P values.

The REPRODUCED_CLEAN verdict means that the three checked rows were internally consistent within printed rounding. It does not establish that the analysis is correct, that the cohort is representative, or that the associations are causal. No allegation about the authors or the study conduct is made or implied by this report.
