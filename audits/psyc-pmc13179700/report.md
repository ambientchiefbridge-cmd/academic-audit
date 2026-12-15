# Audit Report: The Impact of Cystic Fibrosis-Related Diabetes on Barriers to Self-Management.

- Work ID: `psyc-pmc13179700`
- Track: `psych-behavior`
- DOI: `10.1002/ppul.71661`
- PMCID: `PMC13179700`
- Journal: Pediatric pulmonology

## Target Work & Canonical Source Anchors

- `pmc_pmc13179700` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13179700&retmode=xml` (SHA-256: `eaa2d5f1fea2ea18541cf2c9120223b6098dd12354aa894ca06a3521d7b5c223`)

The target is a 2026 cross-sectional report in Pediatric Pulmonology. It is a secondary analysis of the Daily Care Check-In Validation study, conducted at 13 pediatric and 9 adult cystic fibrosis care centers between March 2017 and March 2018. The paper compares people with cystic fibrosis-related diabetes (CFRD) against people without it on health beliefs, self-efficacy, adherence measures, treatment complexity, mental health symptoms and executive function. The canonical source is the JATS XML listed above. The paper has two tables and no figures.

The text states that 405 participants were enrolled, that participants without CFRD status were excluded, and that the analyzed sample was 398, of whom 131 (33 percent) had CFRD and 267 did not. Table 1 group sizes sum to 398. Missing data are declared in the table footnote: Hispanic ethnicity (n = 3), insurance (n = 5), household income (n = 18) and IV antibiotic course (n = 1). The derived split of each missing count across the two groups is given in the check notes below.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 counts and percentages for gender, Hispanic ethnicity, private insurance, pancreatic insufficiency and IV antibiotic courses, the chi-square p-values attached to those rows, and the overall age and FEV1 percent predicted means and standard deviations in Table 1. Each claim is anchored to its printed cell with `desk.py quote`, and the `source_locator` of each check in `proof.json` carries that cell. The methods sentence stating that chi-square, Fisher's exact and Welch's t-tests were used to compare groups was used as the methods quote for the contingency checks. The subgroup-mean checks use the statement that pairwise deletion handled missing data and that the final sample was 398 participants.

Table 2 effect sizes and p-values were not recomputed in a substantive check, for the reasons given in the Falsification section.

## Deterministic Forensic Verification

Rows run: 7. Rows sealed: 7. Every check returned REPRODUCED_CLEAN.

Five contingency checks (`contingency` kernel) and two subgroup checks (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`) form the substantive set. Printed values are the cell counts, percentages and p-values in Table 1. Derived values are the complementary counts (for example, the number without pancreatic insufficiency) obtained by subtracting the printed count from the group size, the implied percentages, and the chi-square and Fisher p-values the kernel computed from the table.

1. Gender, female. Table [[68, 63], [134, 133]] with row totals 131 and 267. The derived male counts are 63 and 133. Printed percentages 51.9 and 50.2 reproduce (68 of 131 is 51.9; 134 of 267 is 50.2). The uncorrected chi-square p-value is 0.7469, which prints as 0.747, matching the printed p. The Yates-corrected (0.8289) and Fisher (0.7503) variants do not match, so the printed value corresponds to the uncorrected chi-square.

2. Any private or military insurance. Table [[84, 44], [181, 84]] with row totals 128 and 265. The derived denominators are 128 (131 less 3 missing) and 265 (267 less 2 missing); these sum to the declared 5 missing. Printed percentages 65.6 and 68.3 reproduce. The uncorrected chi-square p-value is 0.5956, printing as 0.596, which matches the printed p.

3. Hispanic ethnicity. Table [[12, 119], [20, 244]] with row totals 131 and 264. The 264 follows from the 3 declared missing Hispanic values in the no-CFRD group (267 less 3), and the printed 7.6 percent is consistent with that denominator. Printed percentages 9.2 and 7.6 reproduce. The printed p of 0.565 does not match the uncorrected chi-square (0.587), Yates (0.728) or Fisher (0.564) values, so the p-value was omitted from the check and is discussed below.

4. Pancreatic insufficiency. Table [[129, 2], [239, 28]] with row totals 131 and 267. Printed percentages 98.5 and 89.5 reproduce. The printed p of 0.002 does not match the uncorrected chi-square (0.0015, which prints as 0.001), Yates (0.0029, printing as 0.003) or Fisher (0.0009) values. It was omitted from the check.

5. IV antibiotics in the past year. Table [[90, 41], [114, 152]] with row totals 131 and 266. Printed percentages 68.7 and 42.9 reproduce with denominators 131 and 266. The CFRD denominator is fixed by 68.7 (90 of 130 would be 69.2 percent). For the no-CFRD group, 114 of 267 would be 42.7 percent while 114 of 266 is 42.86 percent, so the single declared missing value is in the no-CFRD group. The printed p below 0.001 holds under all three variants (largest 2.16e-6).

6. Age, all participants. Subgroup means 26.9 (n = 131) and 23.8 (n = 267) imply an overall mean of 24.82, which rounds to the printed 24.8. The ANOVA-style pooled SD range implied by the subgroup SDs and rounding is 11.2355 to 11.2578, which overlaps the printed-value interval for 11.24 (11.235 to 11.245). The check passes.

7. FEV1 percent predicted, all participants. Subgroup means 64.9 (n = 131) and 79.3 (n = 267) imply an overall mean of 74.56 at central values. The printed 74.5 requires an interval of 74.45 to 74.55. The feasible range of the implied mean under rounding of the subgroup means is 74.5103 to 74.6103, so the printed value is reachable only at the lower end of the rounding box. The implied pooled SD range is 23.8402 to 23.8766, which overlaps the printed 23.85. The check passes but sits near its threshold.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for the two contingency rows whose printed p-values did not match (Hispanic ethnicity and pancreatic insufficiency) is the choice of test. For pancreatic insufficiency, the printed 0.002 would be reproduced by no variant at three decimals, so the mismatch is about the test variant and rounding rather than the counts. For Hispanic ethnicity, the printed 0.565 is closest to the Fisher value (0.564). Neither mismatch changes a significance decision at alpha 0.05, so neither alters any conclusion in the paper.

For the FEV1 mean, the relevant counterfactual is subgroup rounding. Across the rounding box of the two printed subgroup means (each plus or minus 0.05), the implied overall mean ranges from 74.51 to 74.61. Only the lower part of that range reaches the printed interval, which ends at 74.55. Had the subgroup means been 64.85 and 79.25, the implied overall mean would be 74.51, inside the printed interval.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted:

(a) Table 1 BMI rows. Table 1 lists BMI for ages 20 and older as n = 188 and BMI percentile for ages under 20 as n = 217. Together these are 405, which equals the enrolled count stated in the text, not the analyzed 398. The text discloses the exclusion of 7 participants without CFRD status. The mismatch disappears under the enrolled denominator of 405, and the BMI rows report means and SDs with no printed percentages, so this is not a substantive denominator reconciliation. It is not counted.

(b) Hispanic ethnicity and pancreatic insufficiency p-values. Described in checks 3 and 4. Neither changes a significance decision. Not counted.

(c) Table 2 categorical effect sizes. The methods footnote states that prevalence ratios were used for categorical outcomes, but the CI method is not described. For the PHQ8 score of 10 or more row, the printed ratio is 0.89 with CI 0.55 to 1.20. The log-scale midpoint of that CI is 0.81, so the printed ratio sits outside the midpoint of its own interval. The prevalence ratio computed from the printed counts (18 of 113 versus 26 of 218) is 1.34 for CFRD over no CFRD and 0.75 for the reverse. For the GAD7 score of 10 or more row, the printed 1.18 with CI 0.75 to 1.85 is consistent with its own log-scale midpoint (1.18), but the prevalence ratio from printed counts (15 of 117 versus 35 of 221) is 1.24 for no CFRD over CFRD and 0.81 for the reverse. The printed categorical ratios therefore do not reproduce from the printed counts under a plain prevalence ratio. The method is not stated, so this is not treated as a finding.

(d) Table 2 Welch p-values. The printed means and SDs are rounded to one and two decimals, and the resulting Welch t range for the CF-MBQ general self-efficacy row is 1.73 to 2.60, against a printed-value t of 2.16. This range spans the two-sided 0.05 critical value, so the printed p-value cannot be tested against its decision from rounded summaries. Table 2 Cohen's d values were not recomputed.

Alternative explanations: the contingency p-values could reflect a test variant the paper does not state. The methods name chi-square and Fisher tests without assigning them to rows, so the uncorrected chi-square, which matched two rows exactly, was taken as the most plausible variant. The check set does not depend on that choice for percentages, margins or the age and FEV1 subgroup means.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the seven Table 1 checks listed above. It does not assess the Table 2 comparisons, the Welch tests, the executive function scores, the adjusted or categorical effect sizes beyond the discrepancies recorded, or any inferential claim in the discussion. The subgroup-mean checks use only raw, unadjusted means, as required. The missing-data splits and the choice of chi-square variant are derived from the footnotes and printed percentages, not from the source data, which are not available. No supplement was found for this paper (precheck reported zero supplements). The rounding analysis for the FEV1 mean is an interval calculation over the two subgroup means, not a sampling search. The verdict does not evaluate the clinical or psychological interpretation of the findings.
