# Audit Report: Single-level cervical disc arthroplasty versus anterior cervical discectomy and fusion, matched cohorts with 1 to 10 year follow-up.

- Work ID: `appl-pmc13458776`
- Track: `applied-econ`
- Title: "Single-level cervical disc arthroplasty is associated with higher early subsequent surgery rates and similar adjacent segment disease rates compared with anterior cervical discectomy and fusion."
- PMCID: `PMC13458776`

## Target Work & Canonical Source Anchors

This audit covers the four printed outcome tables of the paper: Table 1 (one-year medical complications), Table 2 (two-year outcomes), Table 3 (five-year outcomes) and Table 4 (ten-year outcomes). The comparison is single-level cervical disc arthroplasty (CDA) against anterior cervical discectomy and fusion (ACDF) in a TriNetX federated database, with 3,138 propensity-matched patients per arm (printed in every table header). The canonical source is the PMC JATS full text, whose SHA-256 is recorded in the anchor list above. The paper's supplementary Tables S1 to S4 were not in the cached source and were not used.

Each printed number below is labelled as printed (stated in the paper), derived (computed by the audit from printed counts and the fixed denominator of 3,138), or kernel-computed (returned by the forensic kernel on the printed values). No values were read from figure images; the paper has no figures used in this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the event percentages with their event counts, the risk ratios (RR) with 95% confidence intervals, the risk differences (RD) with 95% confidence intervals, and the printed P values in each of the four tables. The table header states the arm sizes, for example "CDA (n=3,138) ACDF (n=3,138)". The Results text restates several of these values, for example the two-year sentence "Subsequent cervical spine surgery occurred significantly more frequently following CDA" and the five-year statement "CDA was associated with lower rates of infection (1.0% vs. 1.8%, RR 0.554)".

The Methods state the test rule: "Categorical outcomes were reported as event rates and compared using risk ratios with corresponding 95% confidence intervals." They also state a two-sided P value threshold of 0.05. The Methods do not name the test used for the P values or the method used for the confidence intervals.

Text-only values with no table row were not audited as table claims. The ten-year Results paragraph reports PE/DVT at 1.8% against 2.5% with RR 0.7, a confidence interval of 0.499 to 0.981 and P = 0.037, but Table 4 contains no PE/DVT row.

## Deterministic Forensic Verification

Sealed checks. Twenty-six outcome rows (Table 1: 10 rows; Table 2: 6 rows; Table 3: 5 rows; Table 4: 5 rows) each carry a printed RR, a printed 95% CI and a printed P value. Each row was sealed as one `table_ratio_and_subgroup` check in log-ratio midpoint mode, with the printed P value included so that the kernel also tests the CI and P decision. All 26 checks returned REPRODUCED_CLEAN. These are the only checks counted in the verdict. The kernel binding for the upper CI bound was not written for these checks: the desk normalises en-dash ranges to hyphens in every verbatim quote, and the binding rule reads a hyphen before a number as a minus sign, so the upper bound cannot be bound to its token. The upper bound is present in each verbatim quote, the rule does not require a binding for this check type, and the ratio, lower bound and P are bound.

Workings outside the kernel. The audit recomputed the same 26 rows from the printed event counts, because the kernel cannot bind the non-event counts (they are not printed). Results, all computed by script:
- Event percentages: 52 two-arm cells, each event count divided by 3,138 and rounded to one decimal, reproduce the printed percentage (kernel-free, derived).
- Risk ratios and 95% confidence intervals by the log (Katz) method: all 26 rows reproduce the printed RR and both printed bounds at the printed decimals.
- Risk differences with Wald 95% confidence intervals: all 26 rows reproduce the printed RD and both bounds at three decimals.
- Two-sided P values, Pearson chi-square without continuity correction: all 26 rows reproduce the printed P at its printed precision, including the ">0.99" row (P = 1.00) and the three "<0.001" rows.

Three pseudoarthrosis cells (2.2% [70], 2.6% [82], 2.9% [90]) are single-arm counts with no comparator, so no RR or P exists for them. Each percentage reproduces as count divided by 3,138 to one decimal (derived).

Discrepancies not counted. (1) The ten-year PE/DVT claim in the Results text has no table row and could not be checked against printed counts; it is recorded as unavailable. (2) The Methods describe censored cumulative time-to-event estimates ("patients without further recorded encounters were censored"), and also state that the 3,138 patients per arm were "continuously observed through the full 10-year interval." Every printed percentage equals event count divided by 3,138, which implies a fixed denominator at each time point. These two statements cannot both be tested against the printed values; the treatment of censoring behind the printed percentages is not stated, so it was not tested. (3) Some text sentences combine two statistics with one P value (for example the five-year sentence "1.2% vs. 1.7%, P=0.11" refers to cervical spondylolisthesis, which has a P of 0.11 in Table 3). This is a wording point; the table values are consistent.

Near-threshold rows. The one-year ED visit percentage for CDA, 397 of 3,138, computes to 12.6514 percent and prints as 12.7, which sits 0.0014 point above the 12.65 rounding edge. The one-year stroke RD lower bound computes to -0.007497, about 0.000003 from the -0.0075 rounding edge; it prints as -0.007 and reproduces. Two further RD bounds lie within 0.00002 of an edge: the Table 4 subsequent-surgery upper bound (0.012517, printed 0.013) and the Table 4 nerve-injury upper bound (-0.007487, printed -0.007). All of these reproduce at the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram is the recomputation path. Printed event counts and the fixed arm size of 3,138 give the event percentages, the risk ratios with log-scale confidence intervals and the risk differences with Wald intervals. The printed P values follow from the same two-by-two counts. Each sealed check then tests whether the printed RR sits at the log-scale midpoint of its printed interval and whether the printed P agrees with the interval.

Sensitivity to the test. The printed P values match the uncorrected Pearson chi-square in every row. The same counts give a Fisher exact P that does not match in several rows. For the two-year subsequent-surgery row, the uncorrected chi-square P is 0.00285 (prints as 0.003, matching the paper), while Fisher's exact P is 0.00386 (would print as 0.004). For the one-year stroke row, the uncorrected chi-square P is 0.14736 (prints 0.15), while Fisher's exact P is 0.19170. The paper therefore appears to use the uncorrected chi-square, which is not named in the Methods.

Sensitivity to the denominator. Replacing 3,138 with a censoring-adjusted denominator would change each percentage. The printed percentages reproduce only with 3,138, so the paper's reported percentages are consistent with a fixed denominator, not with a censored estimator. This is the basis for the discrepancy (2) above.

Counterfactual for the text-only ten-year PE/DVT claim. The text value of RR 0.7 cannot be placed against any printed count because Table 4 has no PE/DVT row. The claim is therefore left unverified rather than reconstructed.

## Falsification Checks & Alternative Explanations

Alternative tests. The uncorrected chi-square reproduces all 21 printed P values that are stated as exact numbers; the three less-than-0.001 rows and the greater-than-0.99 row are checked as bounds. Fisher's exact test agrees at printed precision in only three of those 21 rows. For example, the two-year subsequent-surgery Fisher value is 0.00386 against a printed 0.003. A log-RR Wald test also differs from the printed P in some rows. No alternative test was accepted to rescue a mismatch, because none was needed.

Alternative intervals. The printed RR intervals match the Katz log method in every row. The printed RD intervals match the Wald method in every row. No row required a different interval method.

Alternative denominators. Event percentages reproduce only with the fixed arm size of 3,138. A censored or time-to-event denominator was not reproduced, and no printed value supports one. This is recorded as the methods-versus-table tension above, not as a sealed finding.

Subsequent surgery definition. The paper defines subsequent cervical spine surgery broadly, including index-level revisions and non-adjacent levels. The printed counts are internally consistent with each other and with the percentages. Whether the coded procedures match that broad definition cannot be tested here, because the code sets are in supplementary Table S2, which was not in the cached source.

Adjacent segment disease. The adjacent-segment rows are the paper's second primary outcome. Their RR intervals include 1 in all three tables where they appear, consistent with the printed P values above 0.05. Across all 26 rows, the printed interval excludes 1 exactly when the printed P is below 0.05.

## Limitations & Scope of Verdict

The verdict covers the 26 printed outcome rows of Tables 1 to 4, with the printed RR, 95% CI and P, and the printed percentages and RD intervals reproduced from event counts. It does not test the coding of outcomes, the propensity model, the matching quality, or the baseline comparison in Table S4, because those inputs are not printed in the paper or are in unavailable supplements.

The paper is an administrative-database study of coded diagnoses and procedures. Its own limitations section states the risk of coding misclassification, residual confounding, and the broad definition of subsequent surgery. This audit makes no claim about whether those coded events reflect clinical failure.

The ten-year PE/DVT result stated in the text has no table row and is outside the verdict. The Methods tension between censoring and the fixed 3,138 denominator is outside the verdict and is recorded for the reader.

The verdict describes the numerical consistency of the printed values. It is not an assessment of the surgical comparison, of individual patient outcomes, or of the paper's clinical recommendations.
