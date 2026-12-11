# Audit Report: Pregnancy loss and risk of incident CVD within 5 years: Findings from the Women's Health Initiative

- Work ID: `nutr-pmc9989010`
- Track: `nutrition-epi`
- DOI: `10.3389/fcvm.2023.1108286`
- PMCID: `PMC9989010`
- Journal: Frontiers in cardiovascular medicine

## Target Work & Canonical Source Anchors

The audited article is an observational analysis of pregnancy loss history and incident cardiovascular disease (CVD) within 5 years of baseline in the Women's Health Initiative Observational Study (WHI OS). The article was published 21 February 2023. The Methods report that 73,805 of 93,676 OS participants (78.8%) met the inclusion criteria (printed values). Age strata are 50-59, 60-69 and 70-79 at baseline. Outcomes are total CVD, coronary heart disease (CHD), heart failure and stroke. A Cox model is used for CVD onset before age 60 in the 50-59 subset.

Canonical source anchor: `pmc_pmc9989010` (`jats_xml`), `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9989010&retmode=xml` (SHA-256: `909e053675c60de266e1b4a3a0319749e4c02777bb5c6845d15d79e081a2a85c`). Precheck recorded 3 tables, 1 figure (the participant flow diagram, not used for any numeric check), and 3 supplement PDFs (Table_1 to Table_3) hosted on S3 that were not parsed. The reference-level citation lookup returned HTTP 400, so no citation result is reported here.

## Audited Claims & Verbatim Quotes

Five printed effect estimates were audited. Each quote below is copied from the `source_locator` returned by `desk.py quote`.

- Claim 1 (abstract): "(OR 1.99; 95% CI, 1.16-3.43)", stillbirth and total CVD in women aged 50-59.
- Claim 2 (abstract): "(OR 3.12; 95% CI, 1.33-7.29)", stillbirth and CHD in women aged 50-59.
- Claim 3 (Table 2, history of stillbirth row): "1.81 (1.31, 2.50)", stillbirth and CHD, all ages.
- Claim 4 (Table 3, stillbirth 50-59 row): "2.45 (0.96, 6.22)", stillbirth and heart failure, ages 50-59. The Results text states that this estimate was "marginally insignificant after adjustment for confounders ( p = 0.06)".
- Claim 5 (abstract): "(HR 2.93, 95% CI, 0.96-6.64)", Cox hazard ratio for heart failure before age 60 among women aged 50-59 with stillbirth. The Methods state that "Cox regression analyses were used to assess incident CVD".

Table 1 also prints the cohort counts used as denominators. The Table 1 header reads "No history of pregnancy loss N = 44,840" and "Any history of pregnancy loss (miscarriage or stillbirth) N = 24,965". The age-group row reads "50-59 16,794 (34.4)" under the no-loss column.

## Deterministic Forensic Verification

All five checks used the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode. The kernel compares the printed ratio with the geometric mean of the printed confidence bounds, and flags an anomaly only when the mismatch exceeds its tolerance and the implied asymmetry is at least z = 0.35. For Claim 4 it also derives an implied Wald p-value from the interval and compares that with the printed p.

Printed values are the ratio, the CI bounds, and p = 0.06. Derived values are the log-scale midpoint (the geometric mean of the printed bounds), the asymmetry z, the implied Wald p, and the rounding-bound ranges, computed from each printed value taken plus or minus half of its last printed digit.

- Check 1 (Claim 1): the log-scale midpoint is 1.995 (rounding-bound range 1.9889 to 2.0004). The printed OR 1.99 lies inside this range. Verdict: REPRODUCED_CLEAN.
- Check 2 (Claim 2): the midpoint is 3.114 (range 3.1069 to 3.1207). The printed OR 3.12 lies inside this range. Verdict: REPRODUCED_CLEAN.
- Check 3 (Claim 3): the midpoint is 1.810 (range 1.8044 to 1.8150). The printed OR 1.81 lies inside this range. Verdict: REPRODUCED_CLEAN.
- Check 4 (Claim 4): the implied Wald p-value is 0.0601 (rounding-bound range 0.0587 to 0.0616). The printed p = 0.06 lies inside this range, and the interval includes 1, which is consistent with a non-significant estimate. Verdict: REPRODUCED_CLEAN.
- Check 5 (Claim 5): the midpoint is 2.525 (range 2.5172 to 2.5323). The printed HR 2.93 sits above the midpoint with asymmetry z = 0.30, below the kernel threshold of 0.35, so no anomaly was recorded. The Cox interval method is not stated in the article, so this check depends on the kernel threshold. Verdict: REPRODUCED_CLEAN.

Table 1 sums were also computed, but they are not counted as checks. The no-loss and any-loss columns sum to 44,840 + 24,965 = 69,805, while the Methods state 73,805 analysed participants. The gap is 4,000. The age-group cells in the no-loss column sum to 16,794 + 21,392 + 10,654 = 48,840. The printed percentage 34.4 for the 50-59 cell matches a denominator of 48,840 (16,794 / 48,840 = 34.39%), and does not match 44,840 (16,794 / 44,840 = 37.45%). The recurrent-loss columns (65,009 + 8,796) and the stillbirth columns (70,751 + 3,054) each sum exactly to 73,805. The discrepancy is therefore confined to the printed N of the no-loss column in the any-loss split.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual tested is whether the printed Table 1 denominator is consistent with the printed percentages. If the no-loss N were 44,840, the 50-59 percentage would be 37.45%. The printed value is 34.4%, which is reproduced by 48,840 (34.39%). The same row structure gives 30.73% for the any-loss 50-59 cell (7,671 / 24,965), matching the printed 30.7. A 4,000-person shortfall in the no-loss column is therefore the value that would have to be corrected to reconcile the table with its own percentages and with the Methods total. The audit does not assert which printed number is the typographical error.

Sensitivity to rounding was assessed for each check by taking the printed ratio and bounds at plus or minus half of the last printed digit. Under those bounds every printed ratio remains inside its implied range (checks 1 to 3 and 5), and the implied Wald p-value of check 4 stays between 0.0587 and 0.0616. For the Table 2 total-CVD row (1.47, 1.22 to 1.75, not counted as a check), the geometric mean of the rounding-bound CI endpoints ranges from 1.4561 to 1.4662. The printed 1.47 is compatible with that range only at its upper edge, between 1.465 and 1.4662. The kernel did not flag this row because the mismatch of 0.009 is below its tolerance of 0.044, but the printed point estimate and CI are consistent only at the edge of rounding.

## Falsification Checks & Alternative Explanations

The falsification field for each REPRODUCED_CLEAN check is the methods sentence that describes the model that produced it. For checks 1 to 4 this is "Multivariable logistic regression models were adjusted for socioeconomic factors". For check 3 the table footnote is used: "Adjusted for age (meta-analysis of 1-year age intervals)", which states that the Table 2 values are pooled across single-year age intervals. For check 5 the Cox sentence is used.

Alternative explanations considered. First, a reported OR that is not symmetric on the log scale can arise from profile-likelihood or exact intervals, which is why the kernel treats asymmetry with a tolerance rather than as a defect. Check 5 falls below the threshold, but the Cox method is not stated, so the asymmetry cannot be attributed to a specific method. Second, the Table 2 estimates are described as meta-analytic pools across single-year age intervals. The pooling estimator and its variance formula are not described in the text that was read, so the Table 2 intervals cannot be reproduced from the printed information. Third, the Table 1 N discrepancy could arise from a typographical error in one cell or from a different analysed subset in one column. The printed percentages favour the first explanation, but the audit does not determine which applies.

Two falsification tests that could have produced a defect verdict were run and did not. The first tested whether any printed interval excludes 1 while the reported p-value is at or above alpha, which the kernel's contradiction rule evaluates. No contradiction was found. The second tested whether the printed ratio lies outside its rounding-bound CI midpoint range, which no check exceeded at the kernel's tolerance.

## Limitations & Scope of Verdict

The verdict covers five printed ratio-and-interval pairs and one reported p-value. It does not establish that the underlying logistic or Cox models are correct, and it does not re-estimate them, because cell-level outcome counts per exposure and age stratum are not printed. The supplement tables (Table_1.pdf to Table_3.pdf) hosted on S3 were not parsed, so any values that appear only there were not audited. Figure 1 is a participant flow diagram and no numbers were read from it. The reference-level citation lookup returned HTTP 400, so reference integrity was not assessed. The Table 1 N discrepancy and the narrow edge agreement of the Table 2 total-CVD row are reported above and were not counted toward the verdict. The article also contains typographic inconsistencies that were noted but not counted: the Methods list the age strata as "50-59, 69-69, and 70-79", and several Table 1 counts are printed with decimal points instead of thousands separators (for example 1.954 and 10.942). The verdict is limited to internal arithmetic consistency of the printed numbers.
