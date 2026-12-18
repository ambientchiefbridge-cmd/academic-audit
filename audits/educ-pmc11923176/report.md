# Audit Report: Social media use and associated mental health indicators among University students: a cross-sectional study

- Work ID: `educ-pmc11923176`
- Track: `education-policy`
- DOI: `10.1038/s41598-025-94355-w`
- PMCID: `PMC11923176`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc11923176` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11923176&retmode=xml` (SHA-256: `76e1547ef4c899f1e6e85c6010f5e9f664d777e64f1d2c1c364d1a75e4c823a3`)

The target is a cross-sectional survey of undergraduate health sciences students at one university in Somalia, fielded from March to May 2023. The JATS record gives 268 completed questionnaires, with 227 students reporting more than three hours of daily social media use and 41 reporting three hours or less. The exposure is that dichotomy. Ten self-reported mental health indicators, covering the past 30 days, are the outcomes. The canonical source is the single PMC JATS XML file named above. The article has three tables and no figures. The precheck found no supplements and no linked code or data repositories, and it recorded no retracted references among those it could read. The reference-integrity lookup returned HTTP 429 (too many requests), so the reference-level retraction check was not completed for this paper.

## Audited Claims & Verbatim Quotes

The audited numerical material is Table 1 (sample characteristics, 27 category rows), Table 2 (comparison of the two usage groups by age, sex, faculty department and academic year, 28 cells), and Table 3 (crude and adjusted odds ratios for ten outcomes). The Methods section states that the chi-square test was used for the demographic comparisons. Verbatim locators for the Table 2 caption, the Methods passage naming the test, and each Table 2 row used by a check are stored in the `source_locator` and `falsification_checks` fields of `proof.json`. The four sealed checks use the Table 2 locators for the age, sex, department and academic-year blocks. No other quotations are relied on.

## Deterministic Forensic Verification

Four contingency checks were run on Table 2, one per demographic variable. Each check takes the printed group counts for the two usage groups (227 and 41 students), the printed column percentages, and the printed p-value, and tests whether an uncorrected Pearson chi-square on the printed counts reproduces that p-value. Rows run: 4. Rows sealed: 4. Result: 4 of 4 reproduce.

- Age group (3 x 2): the printed chi-square is 20.011 and the printed p is below 0.001. The recomputed chi-square is 20.011 (df = 2, p = 0.00005).
- Sex (2 x 2): the printed chi-square is 10.525 and the printed p is 0.001. The recomputed chi-square is 10.525 (df = 1, p = 0.0012).
- Faculty department (5 x 2): the printed chi-square is 11.518 and the printed p is 0.021. The recomputed chi-square is 11.518 (df = 4, p = 0.0213).
- Academic year (4 x 2): the printed chi-square is 16.819 and the printed p is 0.001. The recomputed chi-square is 16.819 (df = 3, p = 0.00077).

The printed chi-square values are derived here from the printed counts, and the p-values are derived in the same way. The sealed checks test the p-values against the printed counts. For the sex comparison, a Yates-corrected chi-square on the same counts gives 9.231 (p = 0.0024). The printed value matches the uncorrected version, so the uncorrected test is the one used in these checks.

Sibling conservation was run on every variable in Table 2. For each of the four variables, the column counts sum to 227 for the more-than-three-hours group and 41 for the three-hours-or-less group. The Table 1 category counts were also summed for all seven variables, and each sums to 268. All 27 Table 1 percentages and all 28 Table 2 cell percentages were recomputed from their counts and denominators. Each computed value falls inside the half-unit rounding interval of its printed value. For the ten Table 3 rows, the crude odds ratio and its log-scale 95 percent Wald interval were recomputed from the 2 x 2 counts. Every printed crude odds ratio and interval reproduces to two decimals. These recomputations were verified but are not sealed as checks in this bundle.

Table 3 adjusted odds ratios could not be recomputed. The regression model and its covariates are not printed, and no supplement is available.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the recomputation path. Printed counts feed a chi-square and p-value recomputation, and the same counts feed the percentage and sum checks. In the four sealed checks, no single-cell change is needed to reproduce a printed value, so no counterfactual cell is proposed.

Rounding bounds were computed for the printed percentages. A printed one-decimal value is consistent with a computed value within plus or minus 0.05 percentage points, and every Table 1 and Table 2 percentage lies inside that interval. The p-values carry three-decimal rounding, so the sealed checks allow a half-unit of 0.0005 on each printed p. The age p-value is reported as an upper bound (below 0.001) and is consistent with the computed value of 0.00005.

The sensitivity analysis changes one assumption at a time. Switching the sex comparison to a Yates-corrected test moves the p-value from 0.0012 to 0.0024, which would print as 0.002 rather than 0.001. The printed value therefore points to the uncorrected test.

## Falsification Checks & Alternative Explanations

Four contingency checks were run and four were sealed, all with the uncorrected Pearson test named in the `test_method` field. Benign alternatives considered: a Yates correction (rejected for the sex comparison, see above), a Fisher exact test (not applicable to the larger tables and not printed), and a different degrees-of-freedom convention (the printed p-values match the standard df).

Other observations, recorded here and left outside the four sealed checks:

- Table 3, depression or hopelessness row: the adjusted odds ratio is printed as 0.9 with 95 percent interval 0.35 to 2.77 and p = 0.986. The log-scale midpoint of the interval is 0.985, so the printed 0.9 reads as a truncation of about 0.98. Taking 0.985 as the estimate, a Wald p-value derived from the interval is 0.977, and moving the interval bounds across their two-decimal rounding range gives derived p-values from about 0.96 to 0.99, which contains the printed 0.986. Taking 0.9 literally gives a derived p of about 0.84. Under either reading the estimate is far from significance, so the significance decision does not change, and the p-value column does not state whether it belongs to the crude or the adjusted estimate.
- Table 3, fear of missing out row: the adjusted odds ratio is printed as 1.8 with interval 0.72 to 4.77. The log-scale midpoint of the interval is 1.85, which sits at a rounding edge. Not counted.
- Methods, sample size: the paper gives n_f = 384 / (1 + 384 / 811) = 256. Recomputed, the expression equals 260.6. No kernel mode covers a stated adjustment formula, so this is reported without a sealed check.
- Table 3, eating disorder row: the crude odds ratio is 3.8 (1.91 to 7.55) and the adjusted odds ratio is 0.03 (0.00 to 0.17). The two estimates point in opposite directions. The adjusted estimate cannot be recomputed, so this is recorded as observed and not as a computational discrepancy.

Four adjusted-estimate rows (sleep disturbance, exhaustion, social isolation, anxiety) have printed p-values that are consistent with a Wald p-value derived from their printed intervals. Those are derived consistency observations and are not sealed.

## Limitations & Scope of Verdict

The verdict covers the four chi-square statistics in Table 2 and their p-values, which reproduce from the printed counts. It also covers the sums and percentages in Tables 1 and 2, and the crude odds ratios in Table 3. It does not assess the adjusted odds ratios, the questionnaire, the sampling procedure, the Cronbach's alpha value, or the validity of the outcome measures. No supplementary files, raw data, or analysis code were available. The reference-level integrity check failed with HTTP 429 and was not retried, so retraction status of cited references is not verified. The Methods do not state a correction for the chi-square test, and the verdict assumes the uncorrected Pearson test, which is the one that reproduces the printed values. The findings above are descriptive and do not characterize the authors or the study beyond the printed numbers.
