# Audit Report: Association of Obesity and Frailty in Older Adults: NHANES 1999-2004.

- Work ID: `nutr-pmc6371801`
- Track: `nutrition-epi`
- DOI: `10.1007/s12603-018-1138-x`
- PMCID: `PMC6371801`
- Journal: The journal of nutrition, health & aging

## Target Work & Canonical Source Anchors

- `pmc_pmc6371801` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6371801&retmode=xml` (SHA-256: `cb7e078ed868704990f37fd067ce6b64f2f262fad0fe0f7dbcf702bfd0a1e45d`)

The source is a secondary analysis of the 1999-2004 NHANES cycle. Its analytic cohort is 4,984 adults aged 60 years or older. Frailty was classified with an adapted Fried phenotype into robust (zero criteria), pre-frail (one or two criteria) and frail (three or more criteria). Gait speed was not collected in the 2003-2004 wave and was imputed, with five multiple-imputation data sets, for 3,645 participants. The analysis incorporated NHANES primary sampling units, weights and strata. The source metadata give received 2018-07-25, accepted 2018-08-08 and published 2018-11-22. The cached full text contains three tables and no figures. One supplement file is listed in the cache; it was not examined in this audit.

## Audited Claims & Verbatim Quotes

The abstract conclusion states: "Our results demonstrate that in older adults, frailty and pre-frailty are associated with a greater likelihood of high WC (as dichotomized) and a greater average WC (continuous)." The statistical methods state: "Results are presented as odds ratios with 95% confidence intervals when classified categorically."

This audit checked the dichotomized claims in Table 3, Model 3 (adjusted for age, sex, race, education, smoking, and the listed comorbidities), for pre-frail and frail participants relative to robust participants. The four printed rows are:

- Waist circumference, pre-frail: `1.1 [0.89-1.4] 0.33`
- Waist circumference, frail: `1.3 [0.9-1.85] 0.15`
- Body fat, pre-frail: `0.77 [0.55-1.1] 0.13`
- Body fat, frail: `0.74 [.48-1.2] 0.19`

For the waist circumference pre-frail row, the printed interval includes 1.0 and the printed p-value is 0.33, so the Model 3 pre-frail dichotomized association is not significant at 0.05. The abstract conclusion is worded for both pre-frailty and frailty. This wording-versus-table difference is recorded here as an observation. It is not counted as a finding.

## Deterministic Forensic Verification

Rows run: 4. Rows sealed: 4, once `verify` returns ok. Every check is `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`, with `ci_level` 0.95, `alpha` 0.05, `p_operator` "=", and `p_decimals` 2. The `decimals` value is 1 for the waist rows (printed ratio at one decimal) and 2 for the body-fat rows (printed ratio at two decimals). Each row uses the printed ratio, interval and p-value as inputs. No values were read off a figure, because the source has no figures.

Printed values are the ratio, interval and p-value above. Derived values are computed by the audit script:

| Row | Printed OR [95% CI] | Printed p | Derived midpoint (sqrt of lower x upper) | Implied Wald p from midpoint | Envelope of implied p over endpoint rounding | Implied Wald p from printed OR |
|---|---|---|---|---|---|---|
| Waist, pre-frail | 1.1 [0.89-1.4] | 0.33 | 1.116 | 0.341 | 0.290 to 0.409 | 0.410 |
| Waist, frail | 1.3 [0.9-1.85] | 0.15 | 1.290 | 0.166 | 0.097 to 0.255 | 0.153 |
| Body fat, pre-frail | 0.77 [0.55-1.1] | 0.13 | 0.778 | 0.155 | 0.095 to 0.227 | 0.139 |
| Body fat, frail | 0.74 [0.48-1.2] | 0.19 | 0.759 | 0.238 | 0.180 to 0.300 | 0.198 |

The implied p-value from the midpoint lies inside the rounding envelope for all four rows, and each printed p-value lies inside its envelope. The implied p-value from the printed ratio differs from the printed p-value for the waist pre-frail row (0.410 against 0.33). The difference does not change the significance decision, since both values are above 0.05, so it is listed here and not counted. Solving the Wald formula for p = 0.33, using the interval-based standard error, gives a ratio of about 1.119, which rounds to the printed 1.1.

Each of the four intervals has a width above 0.05 on the ratio scale (widths 0.51, 0.95, 0.55 and 0.72), so each row is substantive. No row shows a contradiction between the interval and the p-value decision.

Table 3 continuous rows (beta with standard error and p) were not run as checks. For the waist pre-frail Model 3 row (2.18 with SE 0.64, printed p 0.002), a normal approximation gives p = 0.0007; a t distribution gives p near 0.002 only at roughly 30 residual degrees of freedom, which the paper does not state. For the waist pre-frail Model 1 row (0.6 with SE 0.66, printed p 0.29), the normal p is 0.363 (rounding envelope 0.321 to 0.408), and no t distribution gives p below 0.363, so the printed 0.29 is not reproduced. Both rows are non-significant at 0.05 under either value, so this is recorded and not counted. For the body-fat frail Model 3 row (0.97 with SE 0.43, printed p 0.03), the normal p is 0.024 and a t distribution with 20 degrees of freedom gives 0.035; the degrees of freedom are not stated.

Table 1 count sums were checked. The race counts sum to 4,984 in the total column, and their group sums (2,246, 2,195 and 541) equal the robust, pre-frail and frail columns. The printed percentages are survey-weighted and do not reproduce from the counts, so these sums are not counted as substantive. Weighted means in Table 1 were not subjected to subgroup-conservation arithmetic, because the means are survey-weighted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The arithmetic test asks whether a printed ratio sits at the log-scale midpoint of its printed interval, and whether the implied Wald p-value agrees with the printed p-value within rounding. For the waist pre-frail row, the printed ratio 1.1 is within rounding of the midpoint 1.116. The printed p of 0.33 is reproduced by a ratio of about 1.119 under the same standard error. A ratio of 1.10 would give p of about 0.41 under the same standard error, which is the value the printed-ratio column shows. Both values are non-significant.

The row would be flagged as a decision contradiction only if the interval excluded 1.0 while the printed p was 0.05 or higher, or if the interval included 1.0 while the printed p was below 0.05 and the implied Wald p exceeded 0.10. Under the printed values, none of the four rows meets either condition. The endpoints nearest 1.0 are 0.9 (waist, frail) and 1.1 (body fat, pre-frail), each 0.1 from 1.0. A half-unit of rounding at one decimal is 0.05, so no rounding of these endpoints can move an interval across 1.0.

## Falsification Checks & Alternative Explanations

The checks assume a symmetric interval on the log scale, which is the standard Wald form for an odds ratio. The paper does not name its variance estimator for the survey-weighted logistic models. If the software used design-based t statistics with a small number of degrees of freedom, p-values would be larger than normal-based values. That explanation can account for the waist pre-frail Model 3 p-value but cannot account for the waist pre-frail Model 1 continuous p-value of 0.29, which no degrees of freedom reproduce.

Multiple imputation was applied to 3,645 participants (73.1 percent of the cohort, derived from the printed counts). The five imputed data sets were averaged into one analysis data set, and the paper does not describe how variance is combined across imputations. Averaging could change the standard errors relative to a single-data-set Wald calculation, which is an alternative explanation for the p-value gaps noted above. The source states that results on the non-imputed subset are not shown.

Table 1 group totals sum to 4,982 against a printed N of 4,984. The female total of 2,531 is 2 higher than the female group sum of 2,529, while the male total of 2,453 matches its group sum exactly. The 2-person gap is consistent with two unclassified female participants. The printed percentages are weighted, so they cannot be checked against the counts.

Table 1 smoking counts sum to 4,973 against a printed N of 4,984, and the robust and frail smoking sums (2,240 and 538) fall short of the group Ns (2,246 and 541). The paper does not state the number of missing smoking values.

Table 2 low and high body-fat counts sum to 4,791 against a printed N of 4,984. The overall zero-component count of 2,246 exceeds the sum of the low and high body-fat counts at zero components (265 plus 1,943, or 2,208). These differences are consistent with missing body-fat measurements, which the paper does not quantify. None of these differences is counted as a finding.

The text reports 56.5 percent females, while Table 1 prints 56.6 percent. The 0.1-point difference is below the 0.2-point threshold and is not counted.

Table 3 body-fat Model 1 is laid out so that the robust, pre-frail and frail columns do not line up with the printed p-values. Those cells were not used. No whole-row duplication or cloned value tuple was observed in Tables 1 to 3.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four Table 3 odds-ratio rows only. It establishes that the printed ratios, intervals and p-values agree with one another on the log scale within rounding. It does not verify the NHANES data, the survey weights, the imputation model, the covariate sets, or the regression estimates. The supplement was not examined. The continuous Table 3 rows, the weighted Table 1 and Table 2 percentages, and the count differences described above are not counted toward the verdict.

Values printed in the source were used as given. Derived values (midpoints, implied p-values, rounding envelopes, and the solved ratio of about 1.119) were computed by the audit script from those printed values. No values were read off an image.
