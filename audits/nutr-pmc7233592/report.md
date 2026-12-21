# Audit Report: Financial health as a measurable social determinant of health.

- Work ID: `nutr-pmc7233592`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0233359`
- PMCID: `PMC7233592`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7233592` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7233592&retmode=xml` (SHA-256: `8512df1f418b47b87ae6355abe4fc8c3308e65e8923ed0aad02a42453d699f2f`)

The target is a PLoS ONE research article (published 2020-05-18) on four financial-health domains (spend, save, borrow, plan) among caregivers of young children who receive public assistance. The study is a cross-sectional analysis of baseline surveys from the Building Wealth and Health Network, Phase II, 2015 to 2017. Table 2 and Table 3 print N = 373 in their titles, and Table 4 states N = 373 in its title. Table 5 prints no N. The paper has five tables and one figure. Figure 1 was not used, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited printed values are the adjusted odds ratios (AOR) and 95% confidence intervals in Table 4, and the count rows of Table 2, which were checked for conservation but not sealed. The Table 4 cells are quoted as printed: "Spend 1.08 (0.68-1.70) 1.04 (0.69-1.57) Save 0.73 (0.39-1.36) 0.94 (0.52-1.71) Borrow 2.16 (1.21-3.87) 1.83 (1.05-3.20) Plan 0.42 (0.21-0.83) 0.46 (0.24-0.87)". The Table 2 gender rows are quoted as "Gender Male 19 (5.1) Female 354 (94.9)". The methods sentence used for the regression checks is "separate multivariate logistic regressions were run modelling the odds of poor-fair vs. good-excellent self-rated physical health and depression (yes/no)".

The text of the Results section gives a different interval for one of the Table 4 estimates. It reads "(AOR = 2.16, 95% CI: 0.21-0.83)" for the borrow and depression association. The Table 4 cell for that association is 2.16 (1.21-3.87), and 0.21-0.83 is the printed interval of the plan and depression cell (0.42). This is recorded in the discrepancy list below and is not counted.

## Deterministic Forensic Verification

Rows run: 9 (8 Table 4 intervals and the Table 2 gender split), plus every sibling split of Table 2. Rows sealed as REPRODUCED_CLEAN: 8. Rows released: 0.

Eight rows (chk-1 to chk-8) apply the log-ratio confidence-interval midpoint test to each Table 4 adjusted odds ratio. The geometric midpoint of the printed lower and upper bounds, sqrt(lower x upper), is derived by the kernel and compared with the printed estimate at two decimals. The derived midpoints are: Spend, depression 1.075 (printed 1.08); Save, depression 0.728 (0.73); Borrow, depression 2.164 (2.16); Plan, depression 0.417 (0.42); Spend, fair/poor 1.041 (1.04); Save, fair/poor 0.943 (0.94); Borrow, fair/poor 1.833 (1.83); Plan, fair/poor 0.457 (0.46). With two decimals, a row would flag only if the derived and printed values differed by more than 0.01. The largest gap is 0.0048 (Spend, depression), so all eight rows reproduce.

One further row was run but not sealed: the denominator conservation test on the gender split of Table 2. The printed count of 19 males plus 354 females is 373, which equals the printed N. The derived percentages are 19/373 = 5.09 percent (printed 5.1) and 354/373 = 94.91 percent (printed 94.9). The declared-missing value of 0 is the paper's implicit assumption, since the paper prints no missing count for this variable. Because sibling splits of the same table fall short of N (below), this row is not sealed: a passing split is not counted while a sibling split fails.

Sibling splits of Table 2 were run under the same conservation test. Three sibling splits do not sum to N = 373 and are listed here as failures that were not counted. Sexual orientation sums to 359 (318 + 13 + 28), 14 short of N, with no missing count printed. Education sums to 372 (94 + 172 + 106), one short. Household food security sums to 372 (112 + 63 + 92 + 105), one short. The race and ethnicity split (341 + 9 + 13 + 10 = 373), the housing insecurity split (143 + 101 + 129 = 373), the energy insecurity split (240 + 42 + 91 = 373), and the recruitment site split (258 + 115 = 373) sum to N. The race and ethnicity split is not counted, because the paper does not state that its categories are mutually exclusive.

Table 5 Spearman p-values were not counted. The table prints no N for each row. At N = 373, the t approximation gives p of about 0.02 for food insecurity and saving (printed 0.04) and about 0.08 for food insecurity and planning (printed 0.14). The hourly wage and saving cell reports r = 0.42 with p = 0.003, which would require a much smaller N than 373 for that row. The currently employed count of 65 in Table 2 is one plausible row N, but the paper does not state it, so no p-value in Table 5 was recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the sealed checks, the eight odds-ratio interval midpoints from Table 4, and the Table 2 conservation rows that were run but not sealed. Only printed values and derived quantities enter the calculation. No intervals were changed to produce a match.

Printed-precision bounds. For a two-decimal estimate, the half-unit is 0.005, so the kernel tolerance is 0.01. Each derived midpoint lies within 0.005 of its printed value, which means the printed estimate is within rounding of the geometric midpoint of the printed interval. The closest case is Spend, depression, at a gap of 0.0048. The Borrow and Plan rows are at 0.004 or less, and the Save rows are at 0.003 or less.

Percentage bounds for Table 2. For a one-decimal percentage with N = 373, the half-unit is 0.05 points, so a gender percentage would flag only if it differed from the derived value by more than 0.1 point. The gender percentages differ by 0.01 point (male) and 0.01 point (female).

Values that would reproduce a different printed figure. For the Table 2 rows that miss N = 373 by 0.1 point or more, the printed percentage reproduces at a different denominator. The denominators are listed under the discrepancy heading below. These are reported as denominator differences, not as counted findings.

Derived, printed, and figure-read values. Printed: all Table 2 and Table 4 counts, percentages, estimates, and intervals. Derived: the geometric interval midpoints, the count-based percentages, and the N sums. Read from a figure image: none.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, asymmetric intervals. If Table 4 intervals came from a profile-likelihood or other asymmetric method, the geometric midpoint would not be expected to match the printed estimate. All eight rows match within half a rounding unit, which is consistent with symmetric Wald intervals on the log scale. The methods sentence describes multivariate logistic regressions, which is the usual setting for Wald intervals, but the paper does not name the interval method.

Alternative explanation 2, a different denominator for the gender split. For the male count, the percentage 5.1 reproduces at several denominators from 369 to 374. The female count, 354 (94.9), reproduces only at 373. Because the female row is the larger category and it reproduces only at N = 373, a different denominator for the gender split is not supported.

Alternative explanation 3, undisclosed exclusions. The failing sibling splits could reflect respondents with missing answers. This would explain the shortfalls of one and 14 respondents, but the paper does not print a missing count for any Table 2 variable, so the explanation cannot be confirmed from the paper alone.

Discrepancies recorded and not counted. (a) The Results sentence "AOR = 2.16, 95% CI: 0.21-0.83" does not contain its estimate. The table cell for that estimate gives 1.21-3.87. This is a transcription error in the text, and the table contradicts it. (b) The Table 2 percentages for these rows reproduce only at a different denominator: TANF 267 (77.0) reproduces at N = 347 and not at 373, where it gives 71.6; SNAP 358 (96.8) and WIC 203 (54.9) reproduce at 370. (c) These Table 2 percentages miss N = 373 by 0.1 point, which is within the 0.2-point tolerance: checking row 138 (36.9, derived 37.0), savings 100 (26.7, derived 26.8), currently employed 65 (17.3, derived 17.4), some college 106 (28.3, derived 28.4), heterosexual 318 (85.2, derived 85.25), some high school 94 (25.3, derived 25.2), bisexual 28 (7.6, derived 7.5), food security high 112 (30.2, derived 30.0), food security low 92 (24.8, derived 24.7), food security very low 105 (28.3, derived 28.2), housing severe 129 (34.7, derived 34.6), and energy secure 240 (64.5, derived 64.3). (d) The Table 5 p-values listed above.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the eight Table 4 rows listed above. It does not cover the paper as a whole. No raw survey data were available, so the checks use only the printed tables and text. The two supplement files were not used. The Table 5 correlations and their p-values were not verified because no row-level N is printed. No Table 2 row is sealed, because three sibling splits fall short of N; the gender split reproduces but is reported only. No claim about the direction or size of any association was tested. The verdict makes no statement about intent, and the discrepancies above are recorded as arithmetic and transcription observations only.
