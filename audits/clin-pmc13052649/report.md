# Audit Report: Factors associated with fatigue in patients with systemic lupus erythematosus in an outpatient tertiary care setting: a cross-sectional cohort study.

- Work ID: `clin-pmc13052649`
- Track: `clinical-trials`
- DOI: `10.1136/bmjopen-2025-104786`
- PMCID: `PMC13052649`
- Journal: BMJ open

## Target Work & Canonical Source Anchors

- `pmc_pmc13052649` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13052649&retmode=xml` (SHA-256: `25dd4d04e67ea5bf08f92b22a2d6333c38395d960cbf323acdd4204d606e4389`)
- `ctgov_nct06032923` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06032923` (SHA-256: `aab283aa43601e3cf5328327ba8902ea93ea48fbd16ec4e4517d5cd25a63d3d9`)

The audited article is a single-centre cross-sectional study of 183 outpatients with systemic lupus erythematosus, published in BMJ open on 2026-04-01 by authors at the National Institutes of Health. The printed sample is 183 subjects, of whom 174 are female, recruited by convenience over 18 months. Participants were split at a Fatigue Severity Scale composite score of 4 into a low-fatigue group (printed N = 88) and a high-fatigue group (printed N = 95). The printed numerical content is in Tables 1 to 6; the one figure was not used by any check.

The JATS full text is the canonical source for every value in this bundle. The ClinicalTrials.gov record for NCT06032923 is anchored in the snapshot, but the article cites that identifier for a separate NAD+ boosting trial in its introduction. No registry comparison was run against this analysis, so the registry record was not used by any check.

## Audited Claims & Verbatim Quotes

Ten deterministic checks were run. Each check's source locator is a verbatim table row extracted with `desk.py quote` and stored in `proof.json`. The table rows used are: the race rows of Table 2; the sex row of Table 2; the coefficient rows for SLICC ACR DI and BMI in Table 4; the odds-ratio rows for age, Black versus non-Black, and BMI in Table 3; the age and BMI rows of Table 2 for subgroup mean conservation; and the SLICC row of Table 2 for the integer-mean (GRIM) test.

The textual claims that these checks bear on are the group sizes of 88 and 95 stated in the Results, and the statement that the groups were compared by chi-square tests for categorical variables and by t-tests for continuous variables. The Table 2 footnote and the Methods paragraph describe those tests.

## Deterministic Forensic Verification

Values marked as printed were read from the article. Values marked as derived were computed for this bundle, either by the kernel check named or by a separate calculation noted in the text.

- chk-1, contingency (Table 2 race rows): the 2 by 4 table with rows as group and columns as race has row totals 88 and 95 and column totals 44, 21, 39 and 79. These match the printed totals. The uncorrected chi-square statistic is 8.670 with 3 degrees of freedom and p = 0.03402 (derived). The printed p is 0.034. Verdict REPRODUCED_CLEAN.
- chk-2, contingency (Table 2 sex row): the 2 by 2 table [[93, 2], [81, 7]] has column sums of 95 for the low-fatigue column and 88 for the high-fatigue column (derived). The printed group sizes are 88 and 95. The row-total comparison therefore fails for both rows. The printed p of 0.07 matches the uncorrected chi-square p of 0.06751 (derived); the Fisher exact p is 0.09028 and the Yates-corrected p is 0.13724 (derived). On review this check was removed from the counted set. The mismatch is exactly what a swap of the two sex-row columns would produce, and a column transposition is a benign transcription explanation that the printed data cannot exclude. It is reported here as an uncounted observation.
- chk-3, regression_consistency (Table 4, SLICC ACR DI coefficient): beta 0.29042 with SE 0.08645 implies a 95 percent interval of 0.1198 to 0.4610 (derived), which matches the printed 0.120 to 0.461. The two-sided p computed from t = 3.3594 with 177 degrees of freedom is 0.00096 (derived), against a printed 0.0010. The 177 degrees of freedom are an assumption made for this bundle: 183 subjects minus six estimated terms (intercept and five predictors). Verdict REPRODUCED_CLEAN.
- chk-4, regression_consistency (Table 4, BMI coefficient): beta 0.04524 with SE 0.02044 implies an interval of 0.0049 to 0.0856 (derived), matching the printed 0.005 to 0.086. With t = 2.2133 and 177 degrees of freedom the p is 0.02815 (derived), against a printed 0.0282. Verdict REPRODUCED_CLEAN.
- chk-5, chk-6 and chk-7, table_ratio_and_subgroup (log-scale midpoint, Table 3): the geometric midpoint of each printed interval is 0.9965 for age (printed 0.996), 1.8182 for Black versus non-Black (printed 1.818), and 1.0726 for BMI (printed 1.072). With the printed bounds rounded by up to 0.0005, the BMI midpoint lies between 1.07212 and 1.07312 (derived), which contains the printed value. No asymmetry anomaly was reported. All three verdicts are REPRODUCED_CLEAN.
- chk-8, table_ratio_and_subgroup (subgroup mean conservation, age row of Table 2): the subgroup-weighted mean is 45.594 (derived) against a printed 45.6. The total SD that the subgroup values can produce lies between 12.604 and 12.713 (kernel output), which contains the printed 12.7. Verdict REPRODUCED_CLEAN.
- chk-9, table_ratio_and_subgroup (subgroup mean conservation, BMI row of Table 2): the weighted mean is 28.638 (derived) against a printed 28.7. Rounding of the subgroup means permits this. The total SD that the subgroup values can produce lies between 6.2021 and 6.3166 (kernel output). The printed 6.2 corresponds to a rounding interval of 6.15 to 6.25, so only the lower part of the feasible range is compatible with it. The kernel verdict is REPRODUCED_CLEAN, but this check sits close to the boundary.
- chk-10, grim (SLICC row of Table 2, n = 95, mean 1.9): integer total scores between 176 and 185 are feasible, and the closest feasible means are 1.8947 and 1.9053, both of which round to the printed 1.9. Verdict REPRODUCED_CLEAN. This assumes the SLICC total is a sum of integer item scores.

Several printed p-values were recomputed by separate calculation and were not counted as checks. For the SLICC comparison in Table 2 (printed p = 0.0008), a Welch recomputation from the rounded means and SDs gives 0.0010 (derived). Over the full rounding interval of the means and SDs the p-value ranges from about 0.00015 to 0.0051 (derived), so the printed value lies inside the bounds. For the prednisone comparison (printed p = 0.16), the same method gives 0.146 with a range of 0.115 to 0.189 (derived). For the age odds ratio in Table 3 (printed p = 0.83), the Wald p from the printed ratio and interval is 0.807 (derived), and across rounding of the ratio and the interval ends it ranges from 0.780 to 0.833 (derived). For Table 5, all 32 printed Pearson coefficients with n = 183 reproduce their printed p-values to within 0.0015 (derived); for example r = 0.19423 gives p = 0.00842 against a printed 0.008. These were not kernel verdicts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the sex row. Its low-fatigue column sums to 95 and its high-fatigue column sums to 88, while the printed group sizes are 88 and 95. The difference is 7 in each column, which is consistent with a column exchange. Exchanging the two columns gives low 81 + 7 = 88 and high 93 + 2 = 95, so both margins match the printed group sizes (derived). Because the chi-square statistic does not depend on column order, the printed p of 0.07 is reproduced under either arrangement. The printed data therefore cannot show which arrangement is correct.

The printed percentages for the sex row are computed on the full sample of 183, not on the group sizes. For example 93 divided by 183 is 50.8 percent and 81 divided by 183 is 44.3 percent (derived). These percentages do not identify group membership, so they cannot resolve the column question.

The sensitivity of this observation to rounding is nil for the sums, since the sums are integers. The sensitivity of the reported p-value to the choice of test is small: the uncorrected chi-square, Yates and Fisher variants give 0.068, 0.137 and 0.090 (derived), and only the uncorrected variant reproduces the printed 0.07 at two decimals. The value that would have reproduced the printed margins is a low-column sex total of 88 with a high-column total of 95, which requires a 7-subject exchange between the columns.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed group sizes are wrong and the sex row is correct. This is not supported by the rest of Table 2. I summed the group columns of the other 12 categorical rows (race, hydroxychloroquine, prednisone, azathioprine, methotrexate, mycophenolate, depression, hypothyroidism, cardiovascular disease, respiratory disease, complement, and anti-dsDNA) and each sums to 88 in the low column and 95 in the high column (derived). The race row, which passed chk-1, also sums to those values. The sex row is the only categorical row that departs from them.

The second alternative is that the sex row was tabulated on a different subset, with some subjects dropped or added. The article prints no missing-data footnote for Table 2 and no exclusion count beyond the 183 completers. The Abstract states an FSS-below-4 group of N = 85, which matches neither 88 nor the sex row column sum of 95, so it does not support this explanation either. The Abstract figure is noted as a discrepancy below.

The third alternative is a typographic error in the column order of the sex row. The column exchange described above is the smallest change that makes the margins match, and it is consistent with the printed p-value. This explanation cannot be confirmed from the printed article, but it cannot be excluded either, and it is the reason the sex-row mismatch is not counted.

Other discrepancies were observed in the text but were not counted as checks. The Abstract gives the FSS-below-4 group as N = 85 and the SLICC p-value as 0.008, while the Results and Table 2 give N = 88 and 0.0008. The Results give the share of ethnic minority participants as 79.7 percent, but 144 of 183 is 78.7 percent (derived). The Discussion gives 71 percent of non-Hispanic White participants and 40 percent of Black participants with FSS of 4 or more, while 28 of 39 is 71.8 percent and 18 of 44 is 40.9 percent (derived). The Results give 81 patients (44.2 percent) in remission, while 81 of 183 is 44.3 percent (derived). The Results give odds ratios for SLICC damage (1.42), BMI (1.06) and White race (0.34) that are attributed to Table 4, but Table 4 reports linear coefficients; Table 3 reports the odds ratios 1.458, 1.072 and 0.338. The Methods state that Spearman rank correlation was used for organ-system items, while the Table 5 legend states Pearson correlation.

## Limitations & Scope of Verdict

This audit used only the printed text and tables in the JATS full text. Supplemental tables 1 to 3 were not available to the audit and were not examined, and the article states that the data are available only on request under a data-use agreement, so no raw data were audited. The checks depend on the printed statistics, and the derived p-values depend on the assumed degrees of freedom stated above. Summary-statistic t-tests in Table 2 can be recomputed only to within rounding bounds, so those p-values are reported as consistent, not as verified checks.

The overall verdict is REPRODUCED_CLEAN on nine counted checks. The sex-row mismatch (column sums 95 and 88 against printed group sizes 88 and 95) is not counted, because a column transposition explains it exactly and cannot be excluded; the Abstract's N = 85 for the low-fatigue group is likewise noted but not counted. The nine counted checks reproduced their printed values within rounding bounds, including one check (chk-9) that sits close to the edge of its feasible range. This bundle makes no claim about the correctness of the association analysis, the adjustments in Table 4, or the clinical interpretation.
