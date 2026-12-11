# Audit Report: Mask-wearing and control of SARS-CoV-2 transmission in the USA: a cross-sectional study.

- Work ID: `psyc-pmc7817421`
- Track: `psych-behavior`
- DOI: `10.1016/s2589-7500(20)30293-4`
- PMCID: `PMC7817421`
- Journal: The Lancet. Digital health

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC7817421, cached from the NCBI E-utilities endpoint listed below. The study is a serial cross-sectional web survey of 378,207 responses collected between June 3 and July 27, 2020, linked to state-level and week-level estimates of the instantaneous reproductive number (Rt). The survey responses are the exposure and Rt below one is the outcome. The abstract states that 4,186 responses were excluded for missing data. The analysis uses multivariable logistic regression (Table 2) and segmented regression around statewide mask mandates in 12 states.

- `pmc_pmc7817421` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7817421&retmode=xml` (SHA-256: `6f28c864797b1fe7db505ca23b2cc02dc6c886017e21b920013fc42cd0ba9ab4`)

The pre-screen reported two tables and four figures, one supplement, no registry identifier, and one linked preprint (DOI 10.1101/2020.08.23.20078964). No newer published version was found. The citation-integrity lookup returned an HTTP 400 error and checked no references, so citation integrity was not assessed in this audit.

## Audited Claims & Verbatim Quotes

Three recomputable statistics were selected. The first is the sex distribution in Table 1, which the paper reports with a chi-square p-value below 0.0001. The printed row totals are "Female 103 624 (42%) 54 314 (22%) 47 825 (19%) 40 908 (17%) 246 671 (66%)" and "Male 46 543 (38%) 26 374 (21%) 25 226 (20%) 25 910 (21%) 124 053 (33%)". The second is the race distribution in Table 1, with the same printed p-value, using the rows "White 91 105 (35%) 58 395 (22%) 58 303 (22%) 55 380 (21%) 263 183 (70%)", "Black 26 904 (62%) 8638 (20%) 4579 (11%) 2955 (7%) 43 076 (11%)", "Hispanic 8858 (57%) 3237 (21%) 2166 (14%)", and the Other row printed in the table.

The third is the composite odds ratio in Table 2, Model 1, printed as "1·14 * (1·07-1·20)" for the percentage of respondents who were very likely to wear a mask. The abstract also gives a 10 percent odds ratio of "odds ratio 3·53, 95% CI 2·03-6·43", which is not a Table 2 value and is discussed below. The survey-size statement is quoted from the abstract as "378 207 individuals responded to the survey between June 3 and July 27, 2020, of which 4186 were excluded for missing data."

All quotes were extracted with `desk.py quote` and the locators are pasted unchanged into `proof.json`.

## Deterministic Forensic Verification

Three checks were run. Checks chk-1 and chk-2 are `contingency` checks on the sex and race rows of Table 1, with the printed p-value below 0.0001 as the reported value and the operator set to less than. Both returned REPRODUCED_CLEAN. The row counts are printed values. The grand totals used by the kernel (370,724 for sex and 355,368 for race, after excluding missing-category rows) and the column totals (for example 143,377 very likely White, Black, Hispanic and Other respondents) are derived by the kernel and were also checked by hand. The sex grand total equals the printed Table 1 total of 375,309 minus the printed sex-missing count of 4,585, which reconciles exactly.

Check chk-3 is a `table_ratio_and_subgroup` check in the log-ratio mode, with ratio 1.14 and interval 1.07 to 1.20 for Table 2 Model 1. It returned REPRODUCED_CLEAN. The printed values are 1.14, 1.07 and 1.20. The geometric midpoint of the interval, which is derived, is 1.1331. The rounding bounds for the printed point estimate (1.135 to 1.145) overlap the rounding bounds implied by the interval endpoints, so the log-scale symmetry test does not flag the row.

The kernel does not test the 10 percent odds ratio in the abstract. I computed it by hand from the Table 2 Model 1 per-point odds ratio: a 10 point change under the same coefficient gives 1.135 to 1.145 raised to the tenth power, which is 3.548 to 3.873 (derived). The printed 3.53 lies just below this range. The printed 10 percent interval of 2.03 to 6.43 is consistent with the per-point interval (1.88 to 2.06 for the lower bound and 5.94 to 6.46 for the upper bound, derived). Because the abstract does not name the model that produced the 10 percent estimate, this discrepancy is not counted, as described in the Falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question here is which model or unit definition would reproduce the abstract's 10 percent odds ratio. A per-point odds ratio of 1.1345 raised to the tenth power gives 3.53 (derived). The printed per-point odds ratio in Model 2, which uses survey weights, is 1.13, with rounding bounds of 1.125 to 1.135. Its tenth power ranges from 3.247 to 3.548 (derived), which contains 3.53. Model 1, the unweighted base model, gives a range of 3.548 to 3.873 (derived), which does not contain 3.53. The abstract's description of the model (controlling for physical distancing and population demographics) matches Model 1, but Model 2 is also consistent with the printed value. The paper does not state which model underlies the 10 percent estimate, so the counterfactual cannot be resolved from the printed digits.

The abstract's 10 percent interval also shows a small asymmetry on the log scale. The geometric midpoint of 2.03 and 6.43 is 3.613 (derived), compared with the printed 3.53. The log-scale standard error implied by the interval is 0.294 (derived), so the asymmetry is about 0.08 standard errors. The kernel's asymmetry rule does not flag this at its default settings. An asymmetric interval is also what profile-likelihood or other non-Wald methods produce, and the paper does not state its interval method, so no counterfactual adjustment is applied.

Segmented regression results are printed as beta 0.04 with 95 percent CI of -0.47 to 0.54 for crude mask-wearing. The implied standard error is 0.258 and the implied z-statistic is 0.155 (both derived). No p-value is printed for this coefficient, so it was not tested.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries a methods quote. For the two contingency checks the quote is the statement that "Descriptive statistics, stratified by self-reported mask-wearing, were evaluated with two-tailed χ 2 tests at a p<0·05 significance threshold". For the odds ratio check the quote is the statement that "We fitted multivariate logistic regression models with R (version 3.6.2) and the stats package (version 3.6.2) to predict the community transmission control outcome". These quotes establish the test family and the model type behind each check.

Four discrepancies were seen and are not counted. First, the abstract reports 4,186 excluded responses. The printed total responses are 378,207, and the printed Table 1 total is 375,309, which implies 2,898 responses outside the four Table 1 categories (derived). The Table 1 sex row lists 4,585 missing responses. The Methods say that responses missing either item were excluded from the sensitivity and aggregate analyses, and it is not stated whether Table 1 includes responses with one missing item. The 4,186 figure and the Table 1 totals may therefore refer to different denominators, and the paper does not reconcile them.

Second, the abstract's 10 percent odds ratio (3.53) lies just below the range implied by the Model 1 per-point odds ratio, as described above. Third, the abstract's 10 percent interval is asymmetric on the log scale by about 0.08 standard errors, and the paper does not name its interval method. Fourth, the Results give 150,323 respondents as "very likely" to wear a mask both to the grocery store and with family or friends, and print this as 39·8 percent. Dividing by 378,207 gives 39.7 percent (derived), and dividing by 375,309 gives 40.1 percent (derived). Neither matches the printed figure. This is a rounding or denominator difference and is not counted.

No benign explanation has been excluded for the first to fourth discrepancies, and none has been confirmed. Each could arise from a different model, a different denominator or a rounding convention that the paper does not state. For this reason the verdict is REPRODUCED_CLEAN for the three checks that verify, and the discrepancies are reported as printed.

## Limitations & Scope of Verdict

The verdict covers three recomputable statistics: two Table 1 chi-square rows and one Table 2 odds ratio. It does not cover the survey weights, the Rt estimates, the Google mobility measure, the segmented regression p-values, the Figure 1, 3 or 4 values, or the appendix sensitivity analyses. The supplement was not available in the cache and was not recomputed. The Table 1 p-values are printed as "<0·0001" and the kernel returns a p-value near zero for both rows, so the check confirms that the printed significance statement holds and does not test a finer magnitude.

The abstract and Results discrepancies described above are reported as printed. They are not treated as defects because the model behind the 10 percent estimate and the interval method are not named in the paper. No intent is attributed to any printed value, and the verdict makes no statement about the causes of the discrepancies.
