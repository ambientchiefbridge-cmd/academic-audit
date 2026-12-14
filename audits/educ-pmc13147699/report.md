# Audit Report: Effects of physical exercise on the psychological resilience of college students: chain mediation effects of social support and self-control

- Work ID: `educ-pmc13147699`
- Track: `education-policy`
- DOI: `10.1186/s40359-026-04409-5`
- PMCID: `PMC13147699`
- Journal: BMC psychology

## Target Work & Canonical Source Anchors

The audited article is a 2026 BMC Psychology study of college students that tests whether physical exercise is associated with psychological resilience through social support and self-control, using a chain-mediation model. The abstract reports that "A total of 1,006 valid questionnaires were collected," and Table 1 is titled as a demographic table with N = 1006. The journal metadata gives a published date of 2026-03-01.

The canonical source is the PMC JATS XML record for PMC13147699, retrieved from the NCBI E-utilities efetch endpoint. Its SHA-256 is recorded in the scaffold anchor. The audit uses only the article text and the four tables in that XML. The two figure images counted by precheck were not read, and precheck reported no supplementary files (`supplements=0`). The Methods state that continuous predictors were standardized before the PROCESS analyses and that the bias-corrected bootstrap used 5,000 resamples. No raw data or bootstrap output was available, so the audit relies on the printed statistics.

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited: the subgroup counts and percentages in Table 1, the coefficients, standard errors, and t statistics in Table 3, and the mediation effects in Table 4 relative to the Table 3 coefficients.

Verbatim passages used in the audit, extracted with `desk.py quote`:

- Table 1 heading: "Participants' demographic information table (N = 1006)".
- Abstract: "A total of 1,006 valid questionnaires were collected."
- Table 3, psychological resilience block: "S-c 0.506 0.040 12.546 ***".
- Methods: "The bias-corrected Bootstrap method was employed with 5000 resamples to estimate the confidence intervals (95% CI) for".

## Deterministic Forensic Verification

Printed values are the values in the paper. Derived values were computed by the auditor from the printed values and are not printed in the paper.

Printed values, Table 1: the subgroup counts sum to N = 1006 in every variable (gender 464 + 542; grade 251 + 357 + 277 + 121; place 409 + 597; one-child 168 + 838). Each printed percentage reproduces from its count over 1006 at two decimals, for example 464 / 1006 = 46.12% and 277 / 1006 = 27.53%. All ten printed percentages reproduce.

Printed values, Table 3: for 14 of the 15 printed coefficient rows, the printed t lies within the rounding bounds of beta / SE. Three of these rows were sealed as `regression_consistency` checks, all in the psychological resilience model:

- Physical exercise: beta 0.065, SE 0.009, printed t 7.547. Derived bounds 6.790 to 7.706.
- Social support: beta 0.288, SE 0.019, printed t 14.847. Derived bounds 14.744 to 15.595.
- Self-control: beta 0.506, SE 0.040, printed t 12.546. Derived bounds 12.482 to 12.823.

Derived values, Table 2: each printed correlation with N = 1006 gives a two-tailed t between 8.08 (r = 0.247) and 20.6 (r = 0.545). These are consistent with the printed double-asterisk marking (P < 0.01). They were not sealed as checks.

Derived values, Table 4: the mediation products of the printed Table 3 coefficients are 0.117 x 0.288 = 0.0337 for the social support path (printed 0.034), 0.037 x 0.506 = 0.0187 for the self-control path (printed 0.019), and 0.117 x 0.138 x 0.506 = 0.0082 for the chain path (printed 0.008). Their sum is 0.0606, with a feasible range of 0.06004 to 0.06114 under the rounding bounds. The printed Indirect Total Effect of 0.060 is reachable only in the lower part of that range. Direct effect plus indirect total is 0.1256 (range 0.12454 to 0.12664), which is consistent with the printed Total Effect of 0.126. These reproductions were not sealed as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four printed Table 4 paths and the Table 3 coefficients that generate them. The direct path is 0.065. The indirect paths are the products described above.

The following discrepancies were observed but not counted as findings:

1. Table 3, one-child family, self-control model: the printed values are beta 1.191, SE 0.374, t 0.511. The printed beta / SE is 3.18 (rounding range 3.179 to 3.190), which does not match the printed t. The printed t is reproduced if beta is 0.191 (range 0.5087 to 0.5127), which points to a single-cell typo. This cell does not enter any Table 4 path, and it was left out of the checks.
2. Table 3 F statistics: the printed values 17.300, 27.705, and 119.337 reproduce from the printed R^2 values (0.080, 0.143, 0.456, with rounding bounds applied) when the numerator degrees of freedom equal the number of predictors plus one, with denominators of 1000, 999, and 998. Under the standard convention (numerator equal to the number of predictors), the F ranges are 21.61 to 21.91, 33.24 to 33.44, and 138.98 to 139.74. The paper does not state its degrees-of-freedom convention, so this is not counted.
3. Table 4 bootstrap interval for physical exercise to psychological resilience: the printed interval is 0.048 to 0.081 around beta 0.065 with BootSE 0.009. A normal approximation would give 0.047 to 0.083. Bootstrap intervals need not be symmetric, and the resamples are not available, so the interval cannot be recomputed and was not counted.

Counterfactual for the sealed checks: no alternative value is needed to reproduce the three sealed rows, since each printed t lies inside its rounding bounds. For the one-child cell, the printed t is reproduced only if beta is 0.191 rather than the printed 1.191.

## Falsification Checks & Alternative Explanations

The one-child discrepancy could be a transcription error in the beta cell or an unreported coefficient. The text does not discuss that row, so the first explanation is the more direct reading, but the audit cannot establish which one applies.

The F-statistic discrepancy has a benign explanation: the paper may count the intercept in the numerator degrees of freedom. This is a convention the paper does not state, so the audit records the mismatch without treating it as a finding.

The Indirect Total Effect is consistent with the printed paths, but only at the lower edge of the rounding window. A small difference in unrounded path values would account for this, and it was not counted.

The Methods state that predictors were standardized, so the printed betas are on a standardized scale and beta / SE is the appropriate ratio for the printed t. No whole-row duplication was observed in Tables 1 to 4, so no cloned-tuple finding is considered.

## Limitations & Scope of Verdict

The audit covers the printed values in the JATS XML abstract and tables only. Raw data, the PROCESS output, the bootstrap resamples, and the figure images were not examined, and no supplementary files were found. The bootstrap intervals and the mediation indirect effects were checked only for consistency with the printed coefficients and their rounding bounds.

The REPRODUCED_CLEAN verdict rests on three sealed `regression_consistency` checks, each a recomputation of t from the printed beta and SE. The discrepancies listed above are reported but do not change those checks. The verdict describes arithmetic consistency of the printed statistics. It does not assess the study design, the measures, or the substantive conclusions.
