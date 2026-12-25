# Audit Report: Early childhood stress is associated with blunted development of ventral tegmental area functional connectivity.

- Work ID: `appl-pmc7785957`
- Track: `applied-econ`
- DOI: `10.1016/j.dcn.2020.100909`
- PMCID: `PMC7785957`
- Journal: Developmental cognitive neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc7785957` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7785957&retmode=xml` (SHA-256: `68841842326ff763f940e7305a45b70ed9ba20f29d4c603dd8ad802985adc8f3`)

The paper reports resting-state fMRI seed connectivity in 88 children aged 4 to 9. Its stress measures are socioeconomic status (SES, a composite of parental education and family income) and the number of Adverse Childhood Experiences (ACEs). The statistical tests that can be recomputed from printed values are the t statistics with printed degrees of freedom in Table 1 and Sections 3.1 and 3.5, the 95 % confidence intervals in Section 3.5, and the printed counts and percentages for the ACE groups. Whole-brain cluster results are reported as peak z values and cluster sizes; they are shown as images and are not recomputed here. The supplementary figures (S1 to S4) were not retrieved.

## Audited Claims & Verbatim Quotes

Twenty deterministic checks were sealed: 18 pass and 2 discrepancies. Eighteen are two-tailed t tests (17 pass, 1 discrepancy) and two are contingency checks on the ACE group percentages (1 pass, 1 discrepancy). The text prints the degrees of freedom for each t statistic, so each p value was recomputed at that df. The verbatim sources are in the sealed `source_locator` records.

Quotes used:

- Table 1 caption: "SES was compared between families who endorsed each item and those who did not."
- Section 3.1: "family drug abuse ( t (86) = -3.35, p = .002)".
- Section 3.5: "exposure to 0 ACEs (n = 34), 1 ACE (n = 25), or 2 or more ACEs (n = 29)".
- Section 2.2: "38.6 % reported that their child experienced 0 ACEs, 28.4 % reported 1 ACE, and 33.9 % reported 2+ ACEs."
- Section 3.5: "( t (74) = -1.95, p = .055, 95 % CI [-0.06, 0.0006])".

## Deterministic Forensic Verification

Values were recomputed with a two-tailed t distribution at the printed df. Printed values are the t statistics, df, p values and percentages. Derived values are the recomputed p values and the implied percentages. The sample size of 88 is printed in the Figure 1 caption.

Passing rows (17 t tests, 1 contingency row):

- Table 1 and Section 3.1, df 86: t = -4.69 and -8.08, both printed p < .001 (recomputed p below .001).
- Section 3.1, df 83: t = -2.63 (printed p = .01; recomputed 0.0102), 4.74 and 4.75 (printed p < .001), 1.43 (printed p = .16; recomputed 0.156), and -1.77 (printed p = .08; recomputed 0.080).
- Section 3.5, df 77: t = 4.56 (printed p < .001) and -1.52 (printed p = .13; recomputed 0.133).
- Section 2.6, df 84: t = -0.11 (printed p = .91; recomputed 0.913) and -1.06 (printed p = .29; recomputed 0.292).
- Section 3.5, df 74: t = 3.45 (printed p = .001; recomputed 0.00093), 2.19 (printed p = .03; recomputed 0.0317), -1.95 (printed p = .055; recomputed 0.0550), 0.84 (printed p = .40; recomputed 0.404), -0.35 (printed p = .73; recomputed 0.727), and -2.33 (printed p = .02; recomputed 0.0225).
- The 0-ACE and 1-ACE counts (34 and 25 of 88) reproduce the printed percentages 38.6 and 28.4 at one decimal.
- The CI for the 2+ ACE slope, [-0.06, 0.0006], implies a t of about -1.95 at df 74 (printed t = -1.95). The CI is treated as containment only and is not a sealed check.

Discrepancies (sealed as FINDING_CONFIRMED):

1. Table 1 and Section 3.1, family drug abuse: t(86) = -3.35 is printed with p = .002. The recomputed two-tailed p is 0.0012, which prints as .001. The printed value lies outside the rounding interval [.0015, .0025). The t value itself is printed to two decimals, so its rounding interval is [3.345, 3.355], and the recomputed p stays between 0.00118 and 0.00122 across that interval. Changing the df by one (85 or 87) does not reproduce .002. No adjusted p is stated, and the table notes mark only the unadjusted levels (*p < .05). The significance decision (p < .05) is unchanged. Severity: tier 2 (table arithmetic), does not affect the headline.
2. Section 2.2, percentage of children with 2+ ACEs: 33.9 % is printed. The count is 29 (Section 3.5), and 29 of 88 is 33.0 %. No integer count out of 88 rounds to 33.9 %. A one-digit change (33.0 to 33.9) would close the sum: the three printed percentages add to 100.9 %, and 38.6 + 28.4 + 33.0 = 100.0 %. This is a descriptive figure that does not enter the age-by-ACE models.

Rows not sealed, with reasons:

- Table 1, lived with a person who has a mental illness (t = -1.71, printed p = .10): no df is printed for this row and the test is not named. At df 86 the recomputed p is 0.091, which prints as .09. The printed value is reproduced only at a df between about 18 and 40, which the paper does not state. The row is recorded as untested, not as a finding.
- Table 1, witnessed interpersonal violence (t = -0.39, printed p = .70): no df printed; recomputed p at df 86 is 0.698, consistent with .70. Not sealed for the same reason.
- Table 1, physical neglect (t = 1.02, printed p = .34) and emotional abuse (t = -1.12, printed p = .33): no df printed. At df 86 the recomputed values are 0.311 and 0.266. The printed values would be reproduced at a smaller, unstated df. Not sealed.
- Spearman correlations (Sections 2.6 and 3.1): the p-value method is not stated, and the sample size is not printed for each correlation. Under a t approximation at n = 88, rs = -0.31, -0.23, -0.32 and 0.26 reproduce (recomputed p .0033, .031, .0024, .0144). rs = -0.17 (printed p = .12) gives 0.113 and rs = -0.12 (printed p = .23) gives 0.265. Those two do not reproduce at n = 88, but the n is not stated, so they are not sealed.
- Table 1 endorsement percentages (31, 24, 24, 23, 20, 9, 5, 1, 1, 0 %): counts are not printed, so the percentages cannot test a count. Each matches some integer count out of 88.
- The 1-ACE composition percentages (32, 24, 20, 12, 4, 4, 4 %) are multiples of 4 with denominator 25. Counts are not printed, so the percentages cannot test a count.
- Count reconciliations (137 scanned minus 49 listed exclusions equals 88; 51 + 37 equals 88; 46 + 42 equals 88) reproduce exactly. They are count-only sums and are not sealed as checks.
- Whole-brain cluster statistics (peak z, cluster volume) are image-based and have no recomputable test.

Totals: 20 checks sealed, 18 pass, 2 discrepancies. Every other row is listed in the examination inventory with its status and reason.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question is which printed value would have reproduced each discrepant result. For the family drug abuse row, a printed p of .001 (rather than .002) would match the recomputed value of 0.0012 at df 86. For the 2+ ACE percentage, 33.0 % (rather than 33.9 %) would match 29 of 88. Each change is a single digit. Neither alters a reported decision: the drug abuse comparison is significant at p < .05 under either value, and the 2+ ACE percentage is descriptive.

Sensitivity to rounding: the t values are printed to two decimals, so each recomputed p carries a rounding interval. For the family drug abuse row that interval is 0.00118 to 0.00122. The passing rows were run under the same rounding rules and are listed as sealed checks. The percentage checks use a half-unit of 0.05 percentage points at one decimal; 33.9 is 0.9 points from the 33.0 value implied by the count.

## Falsification Checks & Alternative Explanations

- Alternative df. For the family drug abuse row, df 85 and 87 were recomputed. Both give p near 0.0012, so no nearby df reproduces .002.
- Alternative correction. Table 1 has 10 rows and no multiplicity adjustment is stated. A Bonferroni adjustment would raise the recomputed p to about 0.012, which does not reproduce .002. The printed p is therefore not an adjusted value.
- Alternative tailedness. A one-tailed p would be about 0.0006, which does not reproduce .002.
- Alternative denominator for the ACE percentage. The paper prints n = 88 (Figure 1 caption), n = 34, 25 and 29 for the three groups, and says missing ACE data excluded 8 participants before the sample was set. No integer count out of 88 or out of the other printed group sizes produces 33.9 % at one decimal.
- Mental illness row. The printed p of .10 is reproduced only at df values that the paper does not state. Under the stated df of 86 it would print as .09. This is recorded as untested because the test is not named and df is not printed for the row.

## Limitations & Scope of Verdict

The verdict covers the printed t statistics, degrees of freedom, p values, confidence intervals, percentages and counts in the cached full text. It does not cover whole-brain results, supplementary figures, or the underlying scan data, which were not retrieved. Table 1 does not name its test or print df for most rows, so those rows are untested rather than passing. The Spearman correlations do not state their p-value method or sample size. Two discrepancies are sealed. Both are small, both leave the reported decisions unchanged, and neither is used as an input to the headline age-by-SES or age-by-ACE models. This verdict is limited to the deterministic checks listed above.
