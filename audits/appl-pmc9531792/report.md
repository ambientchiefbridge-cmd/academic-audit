# Audit Report: Medicare eligibility and healthcare access, affordability, and financial strain for low- and higher-income adults in the United States: A regression discontinuity analysis.

- Work ID: `appl-pmc9531792`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1004083`
- PMCID: `PMC9531792`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc9531792` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9531792&retmode=xml` (SHA-256: `ad89c15c6a25d11f699bd504f2ddd920cf4a88846ae0e2b9d5bd0a6326083763`)

The target is a local randomization regression discontinuity study of Medicare eligibility and enrollment at age 65, using the 2019 National Health Interview Survey. It compares adults aged 64 and 66 years, separately for low-income adults (at or below 300% of the federal poverty level) and higher-income adults, on healthcare access, prescription medication use, and financial strain due to medical bills. The audit used the cached JATS full text and the printed Table 1 (baseline characteristics by age and income level, with National Health Interview Survey weights). Table 1 is the only table whose entries were used for checks. The regression results in the text and in Tables 2 to 5 were read for consistency but were not used in a desk check, because the extracted text does not give the standard errors or degrees of freedom needed for the regression kernel.

## Audited Claims & Verbatim Quotes

The printed weighted population sizes and overall percentages were quoted with `desk.py quote` and used as the source locators for the three checks.

- Table 1, weighted population: "Weighted Population Size 4 1,660,188 1,488,875 2,110,995 2,167,676 3,771,183 3,656,550"
- Table 1, Medicare: "Medicare 27.6 87.8 8.0 85.9 16.6 86.7"
- Table 1, hypertension: "Hypertension 67.5 60.3 0.151 47.7 44.4 0.066 56.4 50.9 0.111"
- Table 1 footnote: "National estimates based on survey weights for the 2019 NHIS."
- Text, Results: "low-income adults ages 64 years ( n = 1,660,118), compared to those age 66 years ( n = 1,488,875)"

Each printed number in this report is labelled as printed. Values labelled derived were computed in this audit from printed table entries or printed interval bounds. No value was read from a figure image.

## Deterministic Forensic Verification

Three checks were run and all three reproduced.

1. `chk-1-age64-weighted-population-denominator` (`supplement_conservation`). The printed age-64 weighted sizes 1,660,188 and 2,110,995 sum to 3,771,183 (derived), exactly the printed overall figure. The check reported no gap.
2. `chk-2-age64-medicare-weighted-mean` (`table_ratio_and_subgroup`, weighted mean mode). The population-weighted average of the printed 27.6 and 8.0 percentages is 16.629 (derived). Allowing each input its plus or minus 0.05 rounding gives a range of 16.579 to 16.679 (derived), which overlaps the printed 16.6 rounding interval [16.55, 16.65].
3. `chk-3-age64-hypertension-weighted-mean` (`table_ratio_and_subgroup`, weighted mean mode). The same weighting of the printed 67.5 and 47.7 percentages gives 56.417 (derived), with input-rounding range 56.367 to 56.467 (derived), overlapping the printed 56.4 interval [56.35, 56.45].

The weights used are the printed weighted population sizes for age 64, the same sizes whose sum reproduces the printed overall weighted population.

Derived consistency checks that were not counted as desk checks are reported for transparency. For the low-income delayed-care estimate, the text reports -8.5 percentage points with 95% CI -14.7 to -2.4 and P = 0.007. Under a normal approximation, the implied standard error is 3.138 (derived), the z statistic is -2.709 (derived), and the two-sided p-value is 0.0068 (derived), which rounds to the printed 0.007. The text also reports a Medicare-enrollment effect of -14.2% for the same outcome. A simple ratio of the reduced-form change to the first-stage change, -8.5 divided by 60.2, gives -14.12% (derived), with bounds 14.01% to 14.23% (derived) from rounding. The paper uses two-stage least squares, which is not the same as this ratio, so the ratio is reported only as an approximate read and was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The overall column is consistent with the population-weighted combination of the income-group columns for the two percentages tested. The derived Medicare average of 16.629 would fall outside the printed 16.6 rounding interval [16.55, 16.65] only if it rose by more than 0.021 points or fell by more than 0.079 points. The derived hypertension average of 56.417 would fall outside the printed 56.4 interval [56.35, 56.45] only if it rose by more than 0.033 points or fell by more than 0.067 points. An unweighted combination was not computed, because the printed table does not give unweighted subgroup counts.

Discrepancies that were seen but not counted:

- The Results text gives the low-income age-64 sample as n = 1,660,118. Table 1 gives 1,660,188. The Table 1 value is the one that makes the printed overall total of 3,771,183 hold (derived), and the text value would give 3,771,113 (derived). This appears to be a transcription difference in one digit pair and was not counted.
- The age-66 weighted sizes sum to 3,656,551 (derived), one unit above the printed overall figure of 3,656,550. An exact conservation test flags a one-unit gap. Weighted population sizes are typically produced by rounding individual weights, so a one-unit gap is within the expected rounding and was not treated as a finding. The age-66 Medicare and hypertension means were not tested because the same one-unit gap would enter the weighted mean check.

## Falsification Checks & Alternative Explanations

The principal alternative for the denominator check is that the age-64 weighted population sizes were rounded separately from the overall figure. That alternative is consistent with the exact match at age 64 and with the one-unit gap at age 66. The check reports no gap at age 64 and does not depend on that explanation.

For the weighted-mean checks, the alternative is that the overall percentages were computed with a different denominator, such as the unweighted analysed sample of 1,162 mentioned in the Table 1 footnote, or that the subgroup percentages were recomputed from unrounded inputs. The table footnote states that the percentages are national estimates based on survey weights. Under the weighting the table names, both checks reproduce within rounding, so the printed numbers do not require a different denominator to be explained.

The text also reports a Medicare-enrollment estimate that is a 2SLS result. A ratio-based reading does not reproduce it exactly, and the paper's estimator cannot be recomputed from the printed values. That limitation is why the 2SLS values are not part of the verdict.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed weighted population sizes and weighted percentages in the age-64 column of Table 1. It does not verify the survey microdata, the survey weights, the local randomization assumption, the regression specification, the 2SLS estimates, the robustness analyses, or the supplementary text. The unweighted analysed sample of 1,162 is printed only in the Table 1 footnote, and the paper's full sample of 31,997 individuals is printed in the Results text, so the two sample sizes were not reconciled beyond what is printed. The derived values depend on printed rounding, and the bounds are stated where they were used. The verdict is REPRODUCED_CLEAN on three checks and is limited to the scope above.
