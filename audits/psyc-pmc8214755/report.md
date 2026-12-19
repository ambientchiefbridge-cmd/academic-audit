# Audit Report: COVID-19 Vaccine Intentions and Mistrust in a National Sample of Black Americans.

- Work ID: `psyc-pmc8214755`
- Track: `psych-behavior`
- DOI: `10.1016/j.jnma.2021.05.011`
- PMCID: `PMC8214755`
- Journal: Journal of the National Medical Association

## Target Work & Canonical Source Anchors

- `pmc_pmc8214755` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8214755&retmode=xml` (SHA-256: `a2aabeb89082211c415de738d2e24a3565c956ddc19c61dca4a8811053d96470`)

The paper reports a web survey of 207 self-identified Black participants drawn from the RAND American Life Panel. The survey ran from November 17 to December 2, 2020, and 318 panelists were invited, a 65% completion rate as printed in the Methods. The Methods state that design weights were applied in all analyses. The precheck found five tables, no figures, one supplement entry, no retracted references, and no prior-scrutiny flags. Tables 3, 4 and 5 print odds ratios (ORs), 95% confidence intervals, and p-values from bivariate and multivariable logistic regressions. Table 1 prints item means, standard deviations and response percentages. Table 2 prints weighted sample characteristics next to national comparison figures.

## Audited Claims & Verbatim Quotes

The audit covers the regression statistics in Tables 3 to 5. Each audited row is one printed OR with its printed CI and printed p-value. The methods sentence used as the falsification anchor for every check is "Design weights were employed in all analyses", taken from the Methods section of the JATS source. A representative table quote is the Table 3 row sequence "Male 0.4 (0.2-0.8) 0.01 2.6 (1.3-5.1) 0.006", which the `desk.py quote` tool located at `.//table-wrap[@id='tbl0003']`. The Table 4 row "Male 0.5 (0.3-1.1) 0.10" and the Table 5 row "Male 2.2 (1.0-4.4) 0.04" were located the same way. The Table 1 item rows and the Table 2 rows were read for context and for the arithmetic described below.

Ten rows were selected for kernel checks. They were chosen because each has a printed CI and a printed p-value that is not trivially 1.0 or 0.000. Rows with a CI of 1.0 to 1.0 (for example Age in Table 3) were excluded because the printed precision cannot constrain them.

## Deterministic Forensic Verification

I ran ten `table_ratio_and_subgroup` checks in the `log_ratio_ci_midpoint` mode. Each check tests whether the printed OR sits at the midpoint of its printed log-scale CI and whether the printed p-value agrees with the z statistic implied by that CI, within the printed decimal precision. The ORs and CI bounds are printed to one decimal in most rows, so the half-unit tolerance is wide. I computed a rounding-box range for each row by evaluating all combinations of the ratio and CI bounds at plus or minus half a unit, and I recorded the range of p-values those combinations produce. These ranges and the point values below were computed by me from the printed numbers. None of them were read from a figure image, because the paper contains no figures.

| Check | Printed OR (CI) | Printed p | CI-implied p at printed values | Rounding-box p range |
|---|---|---|---|---|
| T3 negative, Male | 0.4 (0.2-0.8) | 0.01 | 0.0096 | 0.0002 to 0.0712 |
| T3 positive, Male | 2.6 (1.3-5.1) | 0.006 | 0.0061 | 0.0038 to 0.0096 |
| T3 negative, Healthcare-related occupation | 3.0 (1.2-7.3) | 0.02 | 0.0171 | 0.0129 to 0.0222 |
| T3 negative, COVID-19 Vaccine Mistrust | 3.3 (2.0-5.4) | <0.001 | below 0.0001 | below 0.0001 |
| T3 positive, Confidence and Need | 14.4 (4.1-50.7) | <0.001 | below 0.0001 | below 0.0001 |
| T3 negative, Social Vulnerability Index | 3.0 (1.0-9.0) | 0.05 | 0.0500 | 0.0414 to 0.0599 |
| T4 block, negative, Male | 0.5 (0.3-1.1) | 0.10 | 0.0365 | 0.0044 to 0.1246 |
| T4 final, negative, COVID-19 Vaccine Mistrust | 2.2 (1.2-3.9) | 0.007 | 0.0087 | 0.0047 to 0.0150 |
| T5 block, positive, Male | 2.2 (1.0-4.4) | 0.04 | 0.0370 | 0.0253 to 0.0520 |
| T5 block, positive, Confidence and Need | 14.3 (5.3-38.7) | <0.001 | below 0.0001 | below 0.0001 |

Rows run: 10. Rows sealed: 10. The sealed bundle passed `routine.py verify` with ok true. Rows that sit near a threshold are the Social Vulnerability Index row, where the rounding box straddles 0.05, the Table 5 Male row, where the printed CI lower bound of 1.0 places the implied p near 0.04 and the box straddles 0.05, and the Table 4 Male row, where the printed p of 0.10 lies at the far edge of the rounding box.

Table 1 was checked for internal arithmetic. Each of the 27 item rows with five response percentages sums to between 99 and 101, so no row falls outside rounding. I also computed a mean from each row's percentages using a 5-to-1 coding, and each implied mean is within 0.02 of the printed item mean. These are weighted percentages, so I did not treat them as counts. They were not counted as checks, and the GRIM and GRIMMER checks were not run because the means come from design-weighted data.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a rounding-tolerant consistency test. A printed OR and its printed CI imply a log-scale midpoint and a standard error, from which a z statistic and a two-sided p-value follow. If the printed p-value falls outside the range these values can take under half-unit rounding, the check would fail. For the ten rows above, the printed p-value falls inside the rounding-box range in every case. The Table 4 Male row (printed p 0.10) is reached only at one corner of the rounding box: a ratio of 0.55 (the upper edge of its printed interval) with a lower CI bound of 0.25 (the lower edge of its interval). At the printed values the CI-implied p is 0.037, and every other corner of the box gives a p below 0.10. I did not count this row as a finding, because the printed p-value is reachable under the tolerance and the kernel treats it as consistent within that tolerance. It is listed here so that a reader can see how little margin it has.

The sensitivity question for the near-threshold rows is whether the printed decimals fix the significance decision at 0.05. For the Social Vulnerability Index row, the printed p of 0.05 at the printed CI is exactly the boundary, and the rounding box spans 0.0414 to 0.0599, so the decision cannot be fixed from the printed decimals. For the Table 5 Male row, the printed CI lower bound of 1.0 gives an implied p of 0.037 at the printed values, and the rounding box spans 0.0253 to 0.0520. Some corners of that box cross 0.05, so the printed decision is not fixed by the printed decimals either. Under the printed values, no significance decision changes.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the printed p-values come from unweighted models while the ORs come from weighted models. The Methods state that design weights were used in all analyses, so both should come from the same weighted fit. I did not find a printed statement that would contradict this.

The second alternative is a difference in denominators. Table 4 states N = 206 because one respondent is missing the outcome, while Tables 3 and 5 state n = 207. The Table 4 footnote explains the difference, so I did not count it as a discrepancy.

The abstract was also read against the tables. Its three printed ORs for the final models, 2.2 (1.2-3.9) with p = .007, 0.6 (0.4-0.7) with p < .001, and 3.1 (0.9-11.0) with p = .08, match the Table 4 final-model rows exactly. Its response shares of 35%, 40% and 25% agree with the Results text, because 11.4 + 23.5 = 34.9, 21.6 + 18.4 = 40.0, and the 25.2% don't-know share rounds to 25. The abstract rows were not separately kernel-checked, since they repeat the same printed values.

The third alternative is that the regression tables are not comparable across models. The paper states that the multivariable models were fitted in four blocks and then in a final model. Table 4 and Table 5 each print both forms, and I checked each printed form against its own CI and p-value. I did not compare a block-model OR to a bivariate OR, because those are different models.

Several discrepancies were seen but not counted. The Age row in Table 3 prints an OR of 1.0 with a CI of 1.0 to 1.0 or 1.0 to 1.1. The printed precision cannot constrain the ratio, so this row was excluded from the checks. The subjective-norm rows for friends and family print 1.0 with a CI of 1.0 to 1.0, which is also not testable. The Socioeconomic Status Vulnerability row appears in Table 3 as 3.5 (1.2-10.3) with p = 0.03 and in Table 4 as 3.5 (1.2-10.4) with p = 0.02. These are different model specifications, so they are not a same-model conflict, and I did not count them. The Table 3 footnote gives 30% yes, 32% no and 38% don't know. The Results text gives 30.4%, 31.6% and 37.9%. These agree at the printed rounding and were not counted as checks.

## Limitations & Scope of Verdict

This audit is limited to the internal arithmetic consistency of the printed regression statistics. It does not test the model specification, the choice of covariates, the weighting algorithm, or the handling of imputed predictors. The Methods state that overall weighted means were imputed when predictors were missing, and the imputation rule is not described in enough detail to recompute. No raw data, analysis code, or survey weights were available, so no value was recomputed from microdata.

Most ORs are printed to one decimal place, which gives a wide tolerance. A check that passes under that tolerance establishes only that the printed numbers are not arithmetically contradictory. It does not establish that the underlying model was fitted as described.

The verdict is REPRODUCED_CLEAN for the ten printed regression rows that were checked. It does not cover the Table 1 item means, which are weighted and were not treated as counts, and it does not cover the factor analysis, the inter-subscale correlations, or the social-norm scale construction. The paper's Table 3 significance bolding was not visible in the source text and was not checked.
