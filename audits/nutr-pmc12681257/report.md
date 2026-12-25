# Audit Report: Inhaled Cannabis, Asthma, and Chronic Obstructive Pulmonary Disease: A Population-Based Cross-Sectional Study of n = 379,049.

- Work ID: `nutr-pmc12681257`
- Track: `nutrition-epi`
- DOI: `10.1007/s11606-025-09833-8`
- PMCID: `PMC12681257`
- Journal: Journal of General Internal Medicine

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of adults aged 18 to 74 years who answered the cannabis module of the 2016-2020 Behavioral Risk Factor Surveillance System. It reports self-reported asthma and COPD by past-30-day inhaled cannabis use, adjusted for sociodemographics and tobacco use. The canonical source is the PMC JATS XML for PMC12681257, cached with SHA-256 `e77aab7c45845854b29583074f8a2e6515c4e8bb50b963389c112a6a84ca9793` and recorded in `source_snapshot.json`. Three tables are printed. Table 1 gives unweighted counts and weighted column percentages with 95% CIs by cannabis use category (no use, non-daily use, daily use). Table 2 gives adjusted odds ratios for asthma and COPD in the full sample, stratified by age. Table 3 gives the same models in adults with no lifetime tobacco cigarette use. The Supplemental Methods and the online data supplement were not retrieved. Figures 1 and 2 are plotted curves and were not read as data. Every number below was printed in the source or derived from printed numbers by the arithmetic shown.

## Audited Claims & Verbatim Quotes

The sample-size claims were checked first. The title, abstract and Table 1 give n = 379,049. The Table 1 column headers give 356,014 (no use), 14,398 (non-daily use) and 8,637 (daily use), which sum to 379,049 (derived). The abstract's "n = 23,035 reported inhaled cannabis use" equals 14,398 + 8,637 (derived). The Table 3 denominator of 221,767 equals the printed Table 1 total for "Never" cigarette use. The text figure of 7,277 cannabis users among those with no lifetime cigarette use equals 5,324 + 1,953 from the same Table 1 row (derived).

The prevalence statements are the claims most directly in conflict. The Results state:

> "among those with asthma, 7.4% (95% CI 6.1-8.8%) of those younger than 35 years and 3.1% (95% CI 2.7-3.6%) of those 35 years or older"

> "Among respondents with COPD, 10.5% (95% CI 8.6-12.3%) of those younger than 50 years and 2.9% (95% CI 2.5-3.3%) 50 + years reported daily"

The Discussion states:

> "We found a high prevalence of daily cannabis use among younger adults with asthma (9%) or COPD (15%)."

The Table 2 footnote defines the younger groups as "< 35 years for asthma; < 50 years for chronic obstructive pulmonary disease (COPD)", the same cut-offs used in the Results.

The age-stratified odds ratios in the Results text (asthma 1.45, 95% CI 1.19-1.76 and 1.42, 95% CI 1.21-1.67; COPD 1.39, 95% CI 1.13-1.71 and 1.13, 95% CI 0.96-1.33) match Table 2. The Table 3 odds ratios in the Results text match Table 3. The overall odds ratios in the abstract and Results (asthma 1.44 and COPD 1.27) are not printed in any table.

The Methods state the missing-data rule for the outcome questions only:

> "Those with missing values for these questions (0.2 to 0.6%) were excluded."

## Deterministic Forensic Verification

Rows run: all 24 printed count rows of Table 1, in seven variable blocks (age, sex, race and ethnicity, education, income, cigarette use, e-cigarette use, alcohol). Each row was checked as its four printed counts against its printed total, and each block's column sums were checked against the column headers. Of the 24 rows, 20 reconcile exactly. Four rows fail: non-Hispanic White (cells 200 below the total), non-Hispanic Other and Hispanic (cells 5,458 above and below their totals), and no alcohol use (cells 10 above the total). Each failing row is sealed as a separate check. Two income and e-cigarette blocks do not reach the printed total and are not sealed (see the Falsification section).

Sealed checks: six in total.
- `chk-asthma-prevalence-matched` (claim_consistency, matched): Results 7.4% against Discussion 9%. Gap 1.6 percentage points against a matched tolerance of 0.55.
- `chk-copd-prevalence-matched` (claim_consistency, matched): Results 10.5% against Discussion 15%. Gap 4.5 percentage points against a tolerance of 0.55.
- `chk-race-nh-white-row` (contingency): cells 272,311 + 10,108 + 6,043 = 288,462 against a printed total of 288,662. Gap of 200.
- `chk-race-nh-other-row` (contingency): cells sum to 27,812 against a printed total of 33,270. Gap of 5,458.
- `chk-race-hispanic-row` (contingency): cells sum to 33,270 against a printed total of 27,812. Gap of 5,458 in the opposite direction.
- `chk-alcohol-none-row` (contingency): cells sum to 181,130 against a printed total of 181,120. Gap of 10.

Checks that were run and pass or are not substantive: the age, sex, education, cigarette and alcohol daily and non-daily rows reconcile exactly. Count-only sums are not substantive, so they are not sealed as passes. The weighted percentages of each partition sum to 100 within printed rounding (derived by hand). Weighted percentages cannot be recomputed from unweighted counts, so no contingency check was run on them.

The Table 2 and Table 3 confidence intervals were checked by hand. Each geometric midpoint agrees with its point estimate at printed precision: asthma under 35 1.447 against 1.45, asthma 35 and over 1.422 against 1.42, COPD under 50 1.390 against 1.39, and COPD 50 and over 1.130 against 1.13. No per-row standard error or p-value is printed, so these are not substantive checks.

The interaction p-values were approximated with an independent-strata z-test on the printed CIs. This gives p of about 0.87 for asthma (printed 0.88) and about 0.12 for COPD (printed 0.11). The test form and the covariance between the two strata estimates are not printed, so this is inconclusive and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The four count failures are arithmetic, and each closes under a single printed value change. For the non-Hispanic White row, the implied non-daily cell is 10,308 (derived: 288,662 - 272,311 - 6,043), against the printed 10,108. The non-daily column for race then sums to 14,198 against a column header of 14,398, and the implied value closes that gap as well. For the no-alcohol row, the implied non-daily cell is 3,450 (derived: 181,120 - 174,465 - 3,205), against the printed 3,460. With 3,450 in place, the non-daily alcohol column sums to 14,398, matching its header; as printed it sums to 14,408.

The Hispanic and non-Hispanic Other rows do not close with one digit. Their printed totals are exchanged: swapping 33,270 and 27,812 makes each row reconcile exactly. The block total of 379,049 holds either way, so block-level checks cannot detect this pattern.

For the prevalence sentences, the sensitivity to rounding was tested. Read as integers, 9 covers 8.5 to 9.5 and 15 covers 14.5 to 15.5. The gaps to 7.4 and 10.5 remain at least 1.1 and 4.0 percentage points, which exceed the matched-claim tolerance of 0.55 in both cases. The Results confidence intervals (6.1-8.8 and 8.6-12.3) also exclude the Discussion values.

The counterfactual values are derived from printed numbers only. No value was inferred from a figure image, and no weighted quantity was recomputed.

## Falsification Checks & Alternative Explanations

Contingency checks. The Table 1 footnote and missing-data statements were checked. Table 1 has no footnote and no missing-data row. The only missing-data statement in the main text concerns the outcome questions (0.2 to 0.6% excluded), so it does not provide a demographic denominator for any row. Under the printed unweighted counts, no benign denominator other than the printed total is plausible for these rows. An alternative in which the printed total is correct and one cell is misprinted is the basis of the counterfactual values above, and each alternative is stated as derived. An alternative that the table was built with a different row ordering explains the exchanged Hispanic and non-Hispanic Other totals; it does not explain the 200 and 10 gaps.

Claim checks. The Methods state that all analyses were weighted. Neither prevalence sentence states its weighting, and both are read as the same weighted quantity. The paper states no different denominator or rounding for the Discussion values. A reading in which the Discussion used the full population of younger adults rather than those with asthma or COPD would change the claim, but the Discussion wording names the disease group, so this reading was not adopted. Both sentences use the cut-offs defined in the Table 2 footnote.

Unsealed items, with reasons.
1. Income block: categories sum to 333,965 against the printed total of 379,049 (derived gap 45,084; no-use 42,640, non-daily 1,493, daily 951). E-cigarette categories sum to 358,141 (derived gap 20,908; 19,609, 769 and 530). No missing-data row or footnote is printed, and the main text gives no handling for these variables. The Supplemental Methods were not retrieved. The cause of each gap (missing responses, exclusions or a transcription error) is not stated in the main text, so the check would rest on an unstated rule and was not sealed.
2. Married row: the printed lower bound reads "51/4". It is not a number and cannot be bound. The point estimate 51.7 was not tested against it.
3. E-cigarette former-use CI printed as "(14.4 14.9)" with no separator. The point estimate 14.7 lies inside the parsed bounds. This is typographical and no kernel check was run on it.
4. The interaction p-values (0.88 and 0.11) are inconclusive, as above.
5. Overall odds ratios (abstract and Results) are not printed in any table and were not checked against the tables. The overall asthma midpoint 1.433 agrees with 1.44 at printed precision by hand.
6. Text prevalence figures for non-users and for daily users in the 35 and over group (8.6%, 8.9%, 2.9%, 10.1%, 3.1%) appear only in the text. Table 1 prints no asthma or COPD rows, so they cannot be tested against it.
7. The sensitivity analyses and supplementary tables (E4 to E9) were not retrieved.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML and the printed tables and sentences in it. The PDF was not compared with the XML. The Supplemental Methods, supplementary tables and online data supplement were not retrieved, so statements that refer to them are not verified. The regression models were not re-estimated, the BRFSS microdata were not accessed, and no survey weights were applied. Figure 1 and Figure 2 curves were not read as data.

The six sealed checks establish printed-value inconsistencies only. The headline association estimates in Tables 2 and 3 were not recomputed, and the sealed findings concern descriptive counts in Table 1 and two prevalence sentences in the Discussion. For this reason the headline impact is recorded as does_not_affect_headline. The count-level findings are provisional on the printed table layout. The swapped row totals could reflect a typesetting order rather than a counting error, and the report records both readings.

Checks that reconcile: the sample-size sums (379,049), the cannabis-user total (23,035), the no-cigarette denominator (221,767), the no-cigarette cannabis-user count (7,277), the prose percentages for sex, non-Hispanic White, never-cigarette and never-e-cigarette use against Table 1 (read against the printed values), and the Table 2 and Table 3 odds ratios and CIs as quoted in the Results (read against the tables). None of these is sealed as a substantive pass: the counts reconcile only with each other, and the percentages are matched by reading, not by recomputation.
