# Audit Report: Association of fish intake and smoking with risk of rheumatoid arthritis and age of onset: a prospective cohort study.

- Work ID: `nutr-pmc6320647`
- Track: `nutrition-epi`
- DOI: `10.1186/s12891-018-2381-3`
- PMCID: `PMC6320647`
- Journal: BMC musculoskeletal disorders

## Target Work & Canonical Source Anchors

- `pmc_pmc6320647` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6320647&retmode=xml` (SHA-256: `e5f697503f04c1104c2cedf0cfa4487e1d5ebfc0126f762d2f2d697b8eced0aa`)

The target is a 2019 cohort analysis in BMC Musculoskeletal Disorders that pools the Nurses' Health Study (NHS, 76,540 women) and the Nurses' Health Study II (NHSII, 89,473 women), for 166,013 participants in total. The paper reports 1080 incident rheumatoid arthritis (RA) cases, split by age at diagnosis into 491 cases diagnosed at or before 55 years and 589 cases diagnosed after 55 years. The primary exposure is cumulative average total fish intake in five categories, with a dichotomized version (none to less than 1 serving per month versus at least 1 per month) and quartiles of marine omega-3 fatty acids as secondary exposures. The canonical source is the PMC JATS XML record, which contains five tables and one figure. The figure was not used for any number in this audit. Every value audited below was printed in a table.

## Audited Claims & Verbatim Quotes

The audit tested printed percentages against their printed group sizes, printed chi-square p-values against rebuilt contingency tables, and one printed hazard ratio confidence interval and p-value against each other. The verified source excerpts are:

- Table 2, seropositive row: "Seropositive a , % 66.0 59.1 0.020" (rows for diagnosis at or before 55 years and after 55 years).
- Table 2, ACR criteria row: "Number of 1987 ACR criteria, % 0.016" with categories 4, 5 and 6-7.
- Table 2, radiographic changes row: "Radiographic changes, % 24.6 28.7 0.13".
- Table 4, seronegative RA among 55 years or younger, age-adjusted model: "0.54 (0.31-0.92)".
- Methods: "We compared the distribution of 1987 ACR criteria using the chi-square test." and "We used Cox proportional hazards models to obtain hazard ratios (HR) and 95% confidence intervals (CI)".

The methods section does not name the test used for the binary rows of Table 2. The audit therefore treats the uncorrected Pearson chi-square as the candidate test for those rows and reports which alternatives were tested.

## Deterministic Forensic Verification

Four checks are recorded in `proof.json`. Each uses printed values only.

First, the seropositive row (check `chk-t2-seropositive-2x2`). Each printed percentage together with its group size admits exactly one integer count: 66.0 percent of 491 gives 324, and 59.1 percent of 589 gives 348. These counts are derived, not printed. The complementary seronegative counts are 167 (491 minus 324) and 241 (589 minus 348). Across the two strata, the seropositive counts sum to 672 and the seronegative counts (167 and 241) sum to 408, matching the 672 and 408 cases stated in the text. The uncorrected Pearson chi-square gives p = 0.0198, which rounds to the printed 0.020. The Yates-corrected value (0.0234) and the Fisher-type value (0.0232) would round to 0.023, so the printed p matches only the uncorrected test.

Second, the ACR criteria distribution (check `chk-t2-acr-criteria-3x2`). Each of the six printed percentages admits one integer count: 222, 211 and 58 of 491, and 315, 205 and 69 of 589. Each column of counts sums to its group size, and no other joint combination of counts is admissible under the printed rounding. The uncorrected Pearson chi-square on the 2 by 3 table gives p = 0.0156, which rounds to the printed 0.016.

Third, the radiographic changes row (check `chk-t2-radiographic-2x2`). The printed 24.6 percent and 28.7 percent admit the counts 121 of 491 and 169 of 589. The uncorrected Pearson p is 0.1349, which rounds to the printed 0.13. The Yates-corrected p (0.1538) does not match.

Fourth, the hazard ratio interval for seronegative RA at 55 years or younger (check `chk-t4-le55-seronegative-ci`). The printed interval 0.31 to 0.92 is centred on 0.534 on the log scale, which is consistent with the printed 0.54 within rounding. A Wald p-value computed from the printed point estimate and interval is 0.026. Across the admissible rounding windows of the hazard ratio and both interval limits, the Wald p-value ranges from 0.0215 to 0.0320, which contains the printed 0.024. The point-estimate value is therefore not reported as a mismatch.

Beyond the four recorded checks, further derived checks were run and agreed with the printed values. The 14 p-values printed in Table 4 each fall inside the Wald range derived from their rounding windows. The hazard ratio intervals in Tables 3 to 5 are all consistent with log-scale midpoint symmetry under rounding. The case counts in Table 3 sum to 1080, the Table 4 low and high columns reproduce the same 1080 cases, and the NHS and NHSII participant percentages in Table 1 reproduce at one decimal for all ten categories.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that produces each reported value can be traced in the diagram. A printed percentage and its printed denominator fix a small integer count, a contingency table is then built from those counts, and a chi-square p-value is computed from it. A printed hazard ratio interval fixes a standard error on the log scale, and a Wald p-value follows from the ratio of the log hazard ratio to that standard error.

The sensitivity to the choice of test is the main counterfactual. For the seropositive row, changing the test from uncorrected Pearson to Yates-corrected would move the p-value from 0.020 to 0.023. For the radiographic row, the same change would move it from 0.13 to 0.15. The printed values are therefore specific to the uncorrected chi-square, which is an assumption about the unnamed test and not a verified statement from the methods.

For the seronegative interval, the point-estimate Wald p is 0.026, and a printed value of 0.024 would require a z statistic near 2.26 rather than 2.22. The rounding windows absorb that gap, so the counterfactual is an alternative method (for example a likelihood-ratio or score test from the original model) rather than an arithmetic error. The audit did not recompute those alternative tests because the individual-level data are not public.

All counts used here are derived, not printed. All percentages, p-values, hazard ratios and interval limits are printed. No value was read from the figure image.

## Falsification Checks & Alternative Explanations

Each recorded check carries a `methods_quote` field. The quote for the chi-square rows is the sentence naming the chi-square test for the ACR criteria distribution, and the quote for the interval row is the sentence describing Cox models with hazard ratios and 95 percent confidence intervals.

Alternative explanations were considered. The first is a different test for the binary rows. This is consistent with the printed values only for the uncorrected Pearson test, so the test identity remains an assumption that is stated in the verdict. The second is a different denominator. Table 1 carries the note "Missing values are not shown," but no equivalent note appeared in the extracted Table 2 content. For the rows that were checked, the printed percentages reproduce exactly with the group sizes of 491 and 589, so no missing-data denominator was needed to reproduce them.

A third alternative is that one printed percentage is off in its row. The '3 or more joint areas' row was examined for this, and its 55 years or younger value of 95.8 percent cannot be produced by any integer count out of 491. The nearest achievable values are 470 of 491 (95.72 percent) and 471 of 491 (95.93 percent). The printed value lies about 0.03 percentage points outside its rounding interval, which is below the 0.2 point threshold, so it is recorded as a discrepancy and left out of the checks.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the printed methods sentences only. The individual-level NHS and NHSII data are not public, so the Cox model p-values, the trend p-values in Tables 3 and 5, and the Wilcoxon comparison of median time to diagnosis were not recomputed. The audit did not test the hazard ratio p-values beyond their Wald range.

Discrepancies that were observed but not counted are listed here. The person-year totals differ by one or two between the sum of Table 3 (3,863,911), the sum of the Table 4 columns (3,863,910), and the figure given in the text (3,863,909); these differences are below any meaningful rounding tolerance and are not treated as findings. The text reports subgroup p-for-trend values for seropositive and seronegative RA among women aged 55 years or younger (0.33 and 0.99) and for seropositive and seronegative RA among those aged 55 years or younger in the omega-3 analysis (0.19 for each) that do not appear in any printed table, so they cannot be recomputed. The 95.8 percent value discussed above is the only printed percentage that fails to reproduce.

The overall reading is that the printed counts, percentages, chi-square p-values and interval-based p-values are mutually consistent at the precision the paper reports, for the parts of the analysis that can be recomputed from printed values.
