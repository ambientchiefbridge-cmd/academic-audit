# Audit Report: Do it yourself: discerning the effects of self-directed activity on conceptual learning

- Work ID: `educ-pmc12480893`
- Track: `education-policy`
- DOI: `10.1038/s41539-025-00364-9`
- PMCID: `PMC12480893`
- Journal: NPJ science of learning

## Target Work & Canonical Source Anchors

- `pmc_pmc12480893` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12480893&retmode=xml` (SHA-256: `089884f3c075799e9115d8078de439407919aa758266b367b513bae85a66d612`)

The target is an open-access (CC BY 4.0) report of a preregistered prediction-feedback study with 95 children aged 5 to 7 years (46 girls, 49 boys; mean age 6.04 years). Children were tested in a science museum and randomly assigned to an active condition (n = 49, generating their own predictions) or a yoked condition (n = 46, observing predictions matched to a Bayesian learner). The learning phase has 34 trials, and outcomes were measured with a pretest, a posttest and a paper-pencil transfer test. The audit used only the full-text JATS XML cached for this paper. No value in this report was read off a figure image, and no supplementary file was downloaded.

## Audited Claims & Verbatim Quotes

Five printed test results were counted. Each is quoted verbatim from the JATS text through `desk.py quote`:

- Perceived autonomy, active versus yoked: "t (93) = 2.70, p = 0.008".
- Posttest difference, active versus yoked: "t(93) = 2.21, one-tailed p = 0.015".
- Pretest condition difference: "t(93) = 0.96, p = 0.337".
- Pretest to posttest change, repeated measures: "F (1, 93) = 179.77, p < 0.001".
- Condition by time interaction: "F (1, 93) = 0.70, p = 0.405".

The methods sentences that name each test are quoted in the falsification fields of `proof.json`. The posttest line names the one-tailed reporting convention in the Preregistration subsection, which states that one-tailed p-values are reported and clearly indicated throughout.

## Deterministic Forensic Verification

Rows run: five nhst recomputations of printed statistics, with the p-value recomputed from the printed statistic and degrees of freedom using the t and F distributions. Rows counted and sealed: five of five, each with verdict REPRODUCED_CLEAN. All five printed p-values match the recomputed p-values at the printed precision. The recomputed values were 0.0082 (chk-1), 0.0148 (chk-2, one-tailed), 0.3395 (chk-3), below 0.001 (chk-4), and 0.4049 (chk-5).

Printed, derived, and read values are kept apart. The test statistics, degrees of freedom, p-values and means and standard deviations are printed. The p-values, one-tailed halves, pooled-standard-deviation t and d values, and the count arithmetic below are derived by the audit. No value was read off a figure.

Rows examined but not counted, all listed as discrepancies or near-threshold rows:

- F(1, 93) = 5.32, p = 0.023 (condition main effect). The precheck flagged this row as MINOR_NHST_DRIFT. The recomputed p is 0.02330, which lies inside the rounding interval of the printed F (0.02324 to 0.02337), and 0.023 is the printed p at three decimals. The flag comes from a comparison against that interval and does not change any significance decision, so the row is not counted.
- t(93) = 1.96, one-tailed p = 0.027 (receptive transfer). The recomputed one-tailed p at t = 1.96 is 0.0265, which prints as 0.026. Printed 0.027 is reached only if the unrounded t is at or below about 1.9599, which lies inside the printed rounding interval of 1.955 to 1.965. The row sits at a threshold and is not counted.
- chi-square(2) = 3.70, one-tailed p = 0.079 (explicit conceptual task). The two-sided chi-square p is 0.157, and the printed value equals half of it. A one-tailed chi-square test is not a standard construction, so the test is not counted and the tails are not verified.
- t(44) = -0.48, p = 0.632, and t(44) = 0.47, p = 0.638 (perfect versus slight-mismatch children). Both printed p-values lie inside the rounding intervals of their statistics. The text does not name the test, so the rows are not counted. The df of 44 is consistent with 20 plus 26 children from the 46 yoked children, but the 26 figure is not printed.
- F(2, 93) = 0.35, p = 0.703 (transfer task by condition). The printed p is consistent with F(2, 93) and also with F(2, 186). A repeated-measures error term across three tasks would usually have 186 denominator df, but the text does not state the model, so the row is not counted.
- Correlations with df 93 (r = 0.23, p = 0.028; r = 0.26, p = 0.012; r = 0.12, p = 0.264; r = 0.18, p = 0.090). Each printed p lies inside the range implied by the printed r at two decimals, for n = 95. Correlations were not run as kernel checks and are not counted.
- Effect sizes d = 0.20, 0.45, 0.36, 0.40, 0.24, 0.56 and 0.20. Each was recomputed as a pooled-standard-deviation d from the printed means and standard deviations with a half-unit (0.005) rounding allowance on each input. All printed d values fall inside the recomputed range (for example, posttest d = 0.45 against a range of 0.416 to 0.533, and transfer d = 0.36 against a range of 0.333 to 0.450). None is counted.
- Productive transfer, t(93) = 1.15. A pooled-standard-deviation t from the printed means and standard deviations is 1.17, with a rounding range of 1.151 to 1.189. The printed 1.15 lies at the bottom edge of that range. Not counted.
- Regression coefficients b = -0.09, p = 0.055 (posttest) and b = -1.48, p = 0.100 (transfer). No standard error is printed, so these p-values cannot be recomputed and the rows are not counted.

Count rows checked by arithmetic (not kernel checks): 46 girls and 49 boys sum to 95, and 46 divided by 95 gives 48.42 per cent, which matches the printed value. The printed 51.57 per cent for boys is 49 divided by 95 truncated, since the exact value is 51.58 per cent; this is a printed-truncation pattern and is not a finding. The six yoked profile counts (4, 8, 18, 5, 11, 0) sum to 46, the yoked n. Exclusions of 15, 27 and 1 from 138 tested give 95, and 49 plus 46 gives 95. The 27 pretest exclusions split as 15 active and 12 yoked. The printed 43 per cent for 20 of 46 perfect matches is 43.48 truncated and is not counted. The 94.6 per cent matching accuracy and its range cannot be recomputed from the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verdict is REPRODUCED_CLEAN, so no counterfactual summary is required. Sensitivity was checked at the three rows that sit near a rounding boundary. For F(1, 93) = 5.32, the printed p of 0.023 holds across the full printed F rounding interval. For t(93) = 1.96 with one-tailed p = 0.027, the printed p holds only if the unrounded t is at or below 1.9599. For productive transfer, the printed t of 1.15 holds only at the lower edge of the range implied by the printed means and standard deviations. None of these rows changes a significance decision at alpha 0.05, and none is counted as a finding.

## Falsification Checks & Alternative Explanations

The five counted rows were tested against the ways a printed p-value can differ from its recomputed value. Each printed p-value matches at its printed precision using the printed degrees of freedom, so no alternative df, tail, or correction was needed to reproduce any of them. Where a second reading is available, it is listed in the discrepancy rows above and is not counted. The one-tailed convention for the posttest row is stated in the paper, so the one-tailed recomputation is the paper's own test. The F(2, 93) row and the chi-square row were left uncounted because the model or the test is not fully specified, not because they fail a rounding bound.

## Limitations & Scope of Verdict

The verdict is limited to the five printed test statistics counted above and to the printed descriptive values used for rounding checks. It does not assess the validity of the Bayesian yoking procedure, the preregistration, the modelling of the learning trajectories, or the pupillometry and executive-function data, which the paper does not report. The raw data and analysis scripts on the cited OSF repository were not downloaded, so no recomputation from raw trial data was performed. Several rows depend on printed rounded values and cannot be resolved below the printed precision. Regression coefficients without standard errors were not testable.
