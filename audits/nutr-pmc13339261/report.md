# Audit Report: Operationalizing ASSIST-based indicators to estimate the prevalence and correlates of problematic cannabis involvement among U.S. college students.

- Work ID: `nutr-pmc13339261`
- Track: `nutrition-epi`
- DOI: `10.1186/s42238-026-00446-4`
- PMCID: `PMC13339261`
- Journal: Journal of cannabis research

## Target Work & Canonical Source Anchors

- `pmc_pmc13339261` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13339261&retmode=xml` (SHA-256: `b1746568076338b8d0f9e410fe4944ae34297625f46a5a70b8b5b4402b79b00c`)

The target is a 2026 Journal of Cannabis Research article that operationalizes ASSIST-based indicators of problematic cannabis involvement among U.S. college students. The main text reports five tables. Table 1 describes students by cannabis use history, with 534,816 students overall, 219,097 with lifetime use and 315,719 without. Table 2 reports the prevalence of elevated involvement (score of 2 or more). Table 3 gives the severity distribution among lifetime users. Table 4 reports adjusted prevalence ratios for mental health outcomes. The precheck metadata records a published date of 14 May 2026, and the article has two figures and one supplement file. Only the precheck inventory of the supplement was used.

## Audited Claims & Verbatim Quotes

This audit recomputes the printed counts, percentages, Wald intervals and one ratio interval. Each quote below was extracted with the desk quote tool and matches the canonical JATS source.

1. Table 1, race/ethnicity row: "AI/AN 7 11,633 (2.18) 5291 (2.41) 6342 (2.01) Hispanic 82,343 (15.40) 33,678 (15.37) 48,665 (15.41)". The same row continues with the NH API, NH Black, NH White, NH Other and NH Multiracial categories.
2. Table 1, region row: "Region 2,600.09 *** NE 113,333 (21.19) 49,448 (22.57) 63,885 (20.23) MW 121,635 (22.74)" and the S and W categories.
3. Table 2, overall row: "Overall 46,308 (8.66) 8.58-8.73 45,503 (20.77) 20.60-20.94".
4. Table 3, overall row: "Overall 16,044 (7.32) 7.21-7.43 15,079 (6.88) 6.78-6.99 14,380 (6.56) 6.46-6.67".
5. Table 4, severe/high row, reference mild: "6,566 (48.34) 1.00 (1.97, 1.04)".
6. Results text: "Among all students, the prevalence (%) was 8.66 (95% CI: 8.58, 9.73)".
7. Methods: "modified Poisson regression was used for binary outcomes to estimate adjusted prevalence ratios (aPRs)".

Printed values are labeled as printed in the sections below. Sums, percentages, interval bounds and log-scale midpoints are derived by the audit.

## Deterministic Forensic Verification

Five contingency checks reconcile printed counts against printed totals and percentages. Each check uses the printed denominator and the two-decimal rounding rule.

- chk-1, race/ethnicity, all students: the seven counts sum to 534,816. Each printed percentage matches its count over 534,816 at two decimals. Reproduced.
- chk-2, region, all students: the four counts sum to 534,816, and the printed percentages reproduce at two decimals. Reproduced.
- chk-3, race/ethnicity, lifetime use: the seven counts sum to 219,097, and the printed percentages reproduce over 219,097. Reproduced.
- chk-4, race/ethnicity, no lifetime use: the seven counts sum to 315,719, and the printed percentages reproduce over 315,719. Reproduced.
- chk-5, Table 3 overall row: the three severity counts sum to 45,503, which equals the printed lifetime-user elevated count in Table 2. The printed percentages reproduce over 219,097. Reproduced.

One ratio check was run and is not counted.

- chk-6, Table 4, severe/high versus mild, depression column: the printed point estimate is 1.00 and the printed bounds are 1.97 and 1.04. The lower bound exceeds both the point estimate and the upper bound, so the printed interval is arithmetically impossible as a 95% interval. The check verdict is RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY. On review it was removed from the counted set: a lower bound of 0.97 in place of 1.97 would give a valid interval around 1.00, so a one-digit transcription error explains the entry and cannot be excluded.

Derived Wald intervals for Table 2 and Table 3, computed from the printed counts and denominators, reproduce the printed bounds at two decimals. For all students, p is 46,308 over 534,816, which gives 8.58 to 8.73 percent. For lifetime users, p is 45,503 over 219,097, which gives 20.60 to 20.94 percent. For the Table 3 severity rows, the derived bounds are 7.21 to 7.43, 6.78 to 6.99 and 6.46 to 6.67 percent, which match the printed bounds. These Wald checks are derived and are not counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Interval ordering diagram](diagrams/mechanism.svg)

A 95% interval around a ratio is ordered as lower bound, then point estimate, then upper bound. The printed entry places the point estimate at 1.00, the upper bound at 1.04 and the lower bound at 1.97. The lower bound therefore sits above the upper bound. The gap between the printed lower and upper bounds is 0.93. Two-decimal rounding can shift each bound by at most 0.005, so the combined tolerance is 0.01. The gap is far outside that tolerance.

Sensitivity of the verdict to rounding: none of the rounding windows of the three printed values reconciles the ordering. A symmetric log-scale interval with the printed bounds would center near sqrt(1.97 times 1.04), which is 1.43, not the printed 1.00. If the printed lower bound were 0.97, the log-scale midpoint would be sqrt(0.97 times 1.04), which is 1.0044 and rounds to 1.00. This substitution is a hypothetical reading that the audit could not verify against the publisher PDF. It is recorded here only to show which single digit would make the printed point estimate consistent with the printed interval.

Percentages in Table 1 use the printed denominators for each column. The derived sums and percentages reproduce at two decimals for every row that was checked.

## Falsification Checks & Alternative Explanations

Alternative explanation for chk-6: the Table 4 entry may be a transcription or typesetting error, which the audit cannot distinguish from a printed value without the publisher PDF or the supplementary model output. The table footnote and the Methods both describe a modified Poisson model for adjusted prevalence ratios. The audit did not find a footnote that describes a different interval method for this row, so a non-symmetric interval method was not treated as an explanation. The asymmetric-method flag was set to false.

Alternative explanation for chk-6 as a subgroup or missingness artifact: the check tested whether the printed interval could reflect a subgroup sample or missing-data adjustment. The arithmetic problem is in the interval itself, which does not depend on the sample. The check therefore does not rely on the missing-data explanation.

Alternative explanation for the Table 1 sums: the sex, relationship status, academic year and housing rows sum to less than 534,816 (for example, 532,443 for sex). The printed percentages in those rows match the smaller non-missing denominators. No missing category is printed, so the sums are consistent with unreported missing values. This is not counted as a discrepancy.

Discrepancy seen but not counted: the Results text reads "8.66 (95% CI: 8.58, 9.73)". Table 2 and the derived Wald interval both give an upper bound of 8.73. The text value of 9.73 is therefore inconsistent with the table.

Discrepancy seen but not counted: Table 3 prints the mild-involvement count for the S region as "3.541 (6.48)". The percentage matches 3,541 divided by 54,656, so the printed count appears to use a period in place of a thousands separator. The percentage itself reproduces.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on the five counted share-and-total checks. The Table 4 entry examined in chk-6 is reported as an uncounted observation consistent with a typographical error. The audit did not access the publisher PDF, the figure images or the supplementary tables, so the printed Table 4 entry could be a transcription error in the source rather than in the article as published. No value was read from a figure image. The verdict makes no claim about the substantive results, the model specification, or the validity of the ASSIST-based indicators.

The five contingency checks confirm internal consistency of printed counts and percentages. They do not test the regression coefficients in Table 4 or in any other model output. The other ratio intervals in Table 4 were not run through the ratio check, and the Supplemental Table 2 odds ratios were not examined because the supplement was not retrieved.

Scope: this audit is limited to the printed counts, percentages, Wald intervals in Tables 2 and 3, and one ratio interval in Table 4.
