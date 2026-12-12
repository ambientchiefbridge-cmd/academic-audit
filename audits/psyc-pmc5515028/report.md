# Audit Report: Community engagement in sexual health and uptake of HIV testing and syphilis testing among MSM in China: a cross-sectional online survey.

- Work ID: `psyc-pmc5515028`
- Track: `psych-behavior`
- DOI: `10.7448/ias.20.01.21372`
- PMCID: `PMC5515028`
- Journal: Journal of the International AIDS Society

## Target Work & Canonical Source Anchors

The audited article is a 2017 cross-sectional online survey of men who have sex with men in China (n = 1,189), published in the Journal of the International AIDS Society (DOI 10.7448/ias.20.01.21372; PMCID PMC5515028). The canonical source is the PMC JATS XML record `pmc_pmc5515028`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5515028&retmode=xml` with SHA-256 `106dc3e796a95af0088b3b33b686743572a323574de5f71ffc5598df6e4310ec`.

The analysis uses four printed tables. Table 1 gives sociodemographic characteristics by level of community engagement. Table 2 gives univariate and multivariable odds ratios for ever having tested for HIV (n = 1,189). Table 3 gives the same for frequent versus infrequent HIV testing among the 646 people who had tested. Table 4 gives the models for ever having tested for syphilis (n = 1,189). The precheck counted four tables and no figures. The statistical analysis section states that logistic regression was run in SAS 9.4 and does not name a method for the odds-ratio intervals.

Values in this report fall into three groups. Printed values are numbers that appear in the article's tables or text. Derived values are numbers I computed from printed values with Python in a scratch script outside the repository. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Four printed values were checked for internal agreement. The first is the unadjusted odds ratio for education in Table 2, printed as "1.78 (1.41, 2.26)". The second is the unadjusted odds ratio for annual income of 9,201 to 15,000 USD in Table 3, printed as "1.16 (0.69, 1.95)". The third is the unadjusted odds ratio for age over 30 in Table 2, printed as "1.61 (1.18, 2.21)". The fourth is the Table 2 counts for the age comparison, printed as "519 (52.5) 470 (47.5)" for age 30 or younger and "128 (64) 72 (36)" for age over 30, with the univariate P of 0.003 for that row.

The methods sentence used as the methods quote for all four checks reads "Univariate logistic regression was conducted to identify variables associated with the outcome variable in each analysis set."

Two adjusted odds ratios were also examined and are reported below as discrepancies that were not counted. These are the adjusted odds ratio of 1.76 (1.25, 2.28) for four-year college or graduate education in Table 2, and the adjusted odds ratio of 1.10 (0.60, 1.76) for annual income of 9,201 to 15,000 USD in Table 3. The table footnotes read "Multivariable analysis controlled for age, education, and annual income."

## Deterministic Forensic Verification

Four checks were run with the kernel's log-scale midpoint mode and a contingency check. Each returned REPRODUCED_CLEAN.

Check chk-t2-uor-education (Table 2, OR 1.78, interval 1.41 to 2.26, two decimals). The derived geometric midpoint of the printed interval is 1.785, with a two-decimal rounding range of 1.780 to 1.790. The printed 1.78 has a rounding cell of 1.775 to 1.785, and the two ranges overlap.

Check chk-t3-uor-income-9201-15000 (Table 3, OR 1.16, interval 0.69 to 1.95, two decimals). The derived geometric midpoint is 1.160, with a rounding range of 1.154 to 1.166. The printed 1.16 is contained in that range.

Check chk-t2-uor-age (Table 2, OR 1.61, interval 1.18 to 2.21, two decimals). The derived geometric midpoint is 1.615, with a rounding range of 1.610 to 1.620. The printed 1.61 falls in the overlap of the two ranges.

Check chk-t2-age-unadjusted-p (contingency on the Table 2 age counts, printed P = 0.003). The derived Pearson chi-square p-value on the printed 2-by-2 counts is 0.00284, which rounds to 0.003. The Wald test for the univariate logistic coefficient gives 0.00300. The unadjusted odds ratio computed from the counts is 1.610, which matches the printed 1.61 at two decimals. A Yates-corrected chi-square would give 0.00366, which would round to 0.004 and not match the printed value, so the printed p-value agrees with the uncorrected test and the logistic Wald test.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the computation used for each log-scale check. The point estimate and interval endpoints are rounded to two decimals, and the geometric midpoint of the rounded endpoints is compared with the printed estimate.

Sensitivity to rounding is small for the four checks. For the education odds ratio, the printed 1.78 is the only two-decimal value whose cell overlaps the midpoint range of 1.780 to 1.790. For the income odds ratio, 1.16 is the only two-decimal value in the range 1.154 to 1.166. For the age odds ratio, 1.61 is the only two-decimal value in the range 1.610 to 1.620. The age p-value is reproduced under the uncorrected chi-square and the logistic Wald test, but not under the Yates-corrected test.

The two adjusted odds ratios behave differently. For the education row (1.76, 1.25 to 2.28), the geometric midpoint is 1.688, a difference of 0.072 from the printed point. Its two-decimal rounding range is 1.683 to 1.693, which does not reach the printed rounding cell of 1.755 to 1.765. For the income row (1.10, 0.60 to 1.76), the geometric midpoint is 1.028, a difference of 0.072, with a rounding range of 1.022 to 1.033 that does not reach the printed rounding cell of 1.095 to 1.105.

The printed p-value for the income row gives a second indication in the same direction. The printed interval implies a standard error of 0.2745 on the log scale. A two-sided p-value of 0.931 corresponds to an odds ratio of about 1.024. At the printed 1.10, the same interval implies p of about 0.728.

For the education row, the printed interval implies p of about 0.0002, consistent with the printed P below 0.001, so the p-value does not discriminate.

## Falsification Checks & Alternative Explanations

The two adjusted rows were not counted as verified clean checks. Under a symmetric log-scale interval, the printed point estimate should lie at the geometric midpoint of the printed interval within rounding. Both rows fall outside that rounding band. The kernel for this mode flags a row only when its asymmetry exceeds 0.35 standard errors of the log odds ratio, and it reported both rows as clean. The asymmetry is 0.272 standard errors for the education row and 0.248 for the income row. The kernel's threshold is therefore not reached, and the kernel result was recorded as returned. This report does not treat that result as confirmation that the rows match.

The first alternative explanation is an interval method that is not symmetric on the log scale, such as profile likelihood. The methods section does not name the interval method, so this cannot be excluded from the text. The size of any asymmetry depends on the data, which are not available here, and whether a profile-likelihood interval could produce a gap of 0.07 for either row was not tested.

The second alternative explanation is a transcription difference in the printed point estimate. For the income row, the printed p-value of 0.931 is consistent with an estimate near 1.02. This is a plausible reading, but the article does not state it, and it is not verified.

The third point concerns missing data. Neither table footnote states a missing-data count or handling rule, so no missing-data disclosure was found for these tables. The rounding bounds above do not depend on it.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, based on four checks: three unadjusted odds ratios and one p-value reproduced from printed counts. The verdict covers printed table values only. The raw survey data are not available in the cached material, so no odds ratio was re-estimated. The two adjusted odds ratios discussed above are outside the verdict's scope, because the paper does not state its interval method and the kernel did not flag them.

The full set of odds ratios in Tables 2 to 4 was screened with the same midpoint test, and the two adjusted rows discussed above were the only rows outside their rounding bands. The text values for community engagement (adjusted OR 5.35, 95% CI 3.16 to 9.04, and adjusted OR 3.07, 95% CI 1.89 to 4.98) are consistent with their midpoints at two decimals and were not separately counted.

The report makes no statement about the authors' intent. It describes printed numbers and the arithmetic that relates them.
