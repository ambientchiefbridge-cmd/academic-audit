# Audit Report: The Effects of MyChoices and LYNX Mobile Apps on HIV Testing and Pre-Exposure Prophylaxis Use by Young US Sexual Minority Men: Results From a National Randomized Controlled Trial.

- Work ID: `clin-pmc11840373`
- Track: `clinical-trials`
- DOI: `10.2196/63428`
- PMCID: `PMC11840373`
- Journal: JMIR public health and surveillance

## Target Work & Canonical Source Anchors

- `pmc_pmc11840373` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11840373&retmode=xml` (SHA-256: `c9a2663f75ec97ae7a0ffcaf1502fd02510ad259b2c777476dd4d1fa6da69cdc`)
- `ctgov_nct03965221` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03965221` (SHA-256: `58bb1c4f9cbf68233cb55b6a8d3c37f232abfb091f8a05fe4eee25b06a8ad9bd`)

The paper reports a three-arm randomized trial (standard of care, n=130; LYNX app, n=127; MyChoices app, n=124; total randomized N=381) with an intent-to-treat analysis. The methods state that missing data were under 10% and that complete-case analysis was used for each aim. Primary efficacy comparisons of HIV testing and PrEP initiation over 6 months used chi-square tests, and risk ratios were calculated by log-binomial regression. The main text contains eight tables. The precheck identified one trial registration (NCT03965221), which was registered on 2019-05-17 before the 2019-10-14 start date, and one post-completion registry update 61 days after the primary completion date. The registry endpoint list was not compared against the paper in this bundle. The reference-level citation lookup returned HTTP 429, so reference integrity was not assessed.

## Audited Claims & Verbatim Quotes

The audited claims are the randomized sample sizes, the Table 1 sexual orientation and census-region distributions, the arm-level HIV testing and PrEP initiation p-values in Table 2, the three-arm PrEP omnibus p-value (text: "not statistically significant (P=.52; Table 2)"), and the race-stratified p-values in Table 5. The methods sentence used as the falsification field for every check reads: "As missing data was minimal (less than 10%), we used complete case analysis for each study aim."

Analysis denominators are not printed as standalone values in Tables 2 and 5. Each denominator used here is the unique integer (or, where marked, the integer that also reproduces the printed risk ratio and interval) that reproduces the printed percentage at its printed precision. These denominators are derived by the auditor. Printed values are the counts, percentages, risk ratios, confidence intervals, and p-values in the tables. No value was read off a figure image.

## Deterministic Forensic Verification

Eleven checks were sealed, all with claimed verdict REPRODUCED_CLEAN.

1. Table 1 arm counts (130, 127, 124) sum to the printed N of 381 with no declared exclusions.
2. Table 1 sexual orientation counts (69, 228, 77, 7) sum to 381, and the printed percentages (18.1, 59.8, 20.2, 1.8) reproduce.
3. Table 1 census-region counts (56, 112, 200, 13) sum to 381, and the printed percentages (14.7, 29.4, 52.5, 3.4) reproduce.
4. Table 2 HIV testing, MyChoices versus standard of care: derived denominators 117 and 123 reproduce 74.4% and 58.5%. The chi-square p-value on the printed counts (uncorrected) is 0.0096, which rounds to the printed .01.
5. Table 2 HIV testing, LYNX versus standard of care: derived denominator 115 reproduces 70% and the printed 1.19 risk ratio. The uncorrected chi-square p-value is 0.0767, which rounds to the printed .08.
6. Table 2 PrEP initiation, MyChoices versus standard of care: derived denominators 108 and 122 reproduce 21.3% and 15.6%. The uncorrected chi-square p-value is 0.2623, which rounds to the printed .26.
7. Table 2 PrEP initiation, LYNX versus standard of care: derived denominators 107 and 122 reproduce 19.6% and 15.6%. The uncorrected chi-square p-value is 0.4203, which rounds to the printed .42.
8. Three-arm PrEP initiation omnibus test on the printed counts: uncorrected chi-square p-value 0.5159, which rounds to the printed P=.52 quoted in the text.
9. Table 5 White, non-Hispanic, LYNX versus standard of care: derived denominators 51 and 58 reproduce 68.6% and 48.3%. The uncorrected chi-square p-value is 0.0318, which rounds to the printed .03.
10. Table 5 Non-White, MyChoices versus standard of care: derived denominators 42 and 64 reproduce 71.4% and 67.2%. The uncorrected chi-square p-value is 0.6446, which rounds to the printed .64.
11. Table 5 Non-White, LYNX versus standard of care: derived denominators 64 and 64 reproduce 70.3% and 67.2%. The uncorrected chi-square p-value is 0.7029, which rounds to the printed .70.

Each p-value is compared with its printed value at the printed precision (two decimals). Each percentage is compared with its rounding interval. All eleven checks fall inside those intervals. The Table 1 race column is not one of the sealed checks, because its category counts sum to 379 rather than 381 (see below).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The LYNX HIV-testing denominator has two integers that reproduce the printed 70% (114 and 115). Denominator 114 gives a risk ratio of 1.199, which rounds to 1.20 and not the printed 1.19, and a 95% interval of 0.99 to 1.45, which does not match the printed 0.98 to 1.44. Denominator 115 gives 1.188 and 0.981 to 1.439, which match the printed values. The sealed check uses 115. With denominator 114, the uncorrected chi-square p-value would be 0.062, which does not round to the printed .08 (check 5). Denominator 115 is therefore the only integer that reproduces the printed risk ratio, interval, and p-value together.

The Table 5 LYNX White interval is discussed under discrepancies below. Its printed p-value of .03 is reproduced by the counts (check 9), and the counts also reproduce the interval shown in the text (1.0 to 2.0), not the interval printed in the table.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the Table 2 and Table 5 p-values is a different test. The paper states chi-square tests for the primary comparisons, and for each sealed comparison the uncorrected chi-square p-value rounds to the printed value. Yates-corrected and Fisher values are larger for most of these comparisons, so the uncorrected chi-square is the scheme that matches. The paper does not state which test was used for the stratified analyses, so the stratified checks (9 to 11) are recorded as matching under the uncorrected chi-square and are not a claim about the paper's test.

A second alternative is complete-case denominators. Table 1 category counts do not all sum to 381. The race column sums to 379 (standard of care 129, LYNX 127, MyChoices 123), and several other variables sum to 378 to 380. The Table 1 percentages reproduce when each percentage uses the category sum as its denominator, which is consistent with the stated complete-case approach. This pattern is recorded here and is not counted as a finding.

Several printed values were checked and recorded as discrepancies, not findings, as described in the next section.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN applies to the eleven sealed checks only: the Table 1 arm and percentage reconciliations, the Table 2 arm-level chi-square p-values and the three-arm PrEP omnibus p-value, and the Table 5 race-stratified chi-square p-values. It does not cover the Table 3 incidence rate ratios, the Table 4 hazard ratios, the Table 8 dose-response models, the Table 6 and Table 7 risk ratios, the app-use descriptives, the registry endpoint comparison, or the reference list.

### Discrepancies recorded but not counted

- Table 5, White, non-Hispanic, LYNX: the printed interval 0.67 to 3.00 cannot be derived from the printed counts (35/51 versus 28/58). The Wald interval from those counts is 1.03 to 1.97, and the text reports 1.0 to 2.0. The printed risk ratio 1.42 and p-value .03 are reproduced. This is a single-cell difference contradicted by the text and by the other cells, so it is not counted.
- Table 6, condomless sex yes and no strata: the printed risk ratios (MyChoices yes 5.61; MyChoices no 1.53; LYNX yes 1.98; LYNX no 1.46) do not reproduce as crude ratios from the printed counts, which give 1.45, 1.18, 1.23, and 1.16. The printed p-values for MyChoices yes (.004) and for the no and LYNX-yes strata are close to values from the same counts (Yates-corrected 0.0044 for MyChoices yes; uncorrected 0.21, 0.28, and 0.12 for the others). The text repeats the printed 5.6. The methods state log-binomial regression for risk ratios and do not state whether these stratified estimates were covariate-adjusted, so a different estimator is not ruled out. This is the largest open item in the bundle and is not counted.
- Table 7, pre-COVID-19 enrollment strata: the printed MyChoices yes risk ratio 1.04 (0.68 to 1.59, p .86) and LYNX yes risk ratio 0.90 (0.57 to 1.40, p .63) do not reproduce from the counts, which give 0.86 and 0.80. The no strata reproduce for risk ratio and interval, but the MyChoices no p-value printed as .005 compares with 0.0015 from the counts; the decision is unchanged.
- Table 7, standard of care, no stratum: 59 (56.7%) implies a denominator of 104. Table 1 reports 103 standard-of-care participants enrolled after the shutdown. This is a one-case difference. The table definition may differ from Table 1, which is not ruled out.
- Table 7, LYNX yes: 12 of 22 is 54.5%, printed as 54.6%. The gap is 0.005 points and is not counted.
- Table 6, LYNX yes: the uncorrected chi-square p-value is 0.122 (rounds to .12), printed .13. Within the 0.2 threshold; not counted.
- Text, Table 1: "53% (n=200)" resided in the South. The derived share is 52.49%, which rounds to 52%. The difference is within 0.2 points and is not counted.

Scope note: the verdict is descriptive of the printed numbers only. No intent or motive is inferred, and the discrepancies above are recorded as differences between printed values.
