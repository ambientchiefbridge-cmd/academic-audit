# Audit Report: Lower Incidence Rate of Type 1 Diabetes after Receipt of the Rotavirus Vaccine in the United States, 2001-2017.

- Work ID: `nutr-pmc6565744`
- Track: `nutrition-epi`
- DOI: `10.1038/s41598-019-44193-4`
- PMCID: `PMC6565744`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc6565744` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6565744&retmode=xml` (SHA-256: `eb0ce0266d62c05b1f811c760397ad4f027247234d216ced68350a3a146362cd`)

The paper is a retrospective cohort study of 1,474,535 infants enrolled in a private insurer database in the United States, with follow-up from 2001 to 2017. Its principal comparison is the adjusted hazard ratio for completion of the rotavirus series against unvaccinated infants (0.67, 95% CI 0.54 to 0.83; Table 3). Table 1 reports cohort counts, person-years and cases by vaccination group and by sex. Table 2 reports incidence rates, incidence rate ratios (IRR) and incidence rate differences (IRD) with 95% intervals, overall, by sex and by year of birth. Tables 3 and 4 report Cox hazard ratios and sensitivity analyses. Table 5 gives vaccination status by first digit of residential ZIP code.

The cohort flow is stated in the Results text: 1,475,594 infants were first enrolled, 1,059 were removed (348 abnormal glucose regulation, 7 neonatal diabetes, 2 secondary diabetes, 396 with one diagnosis code, 306 with diagnosis codes in the first six months), leaving 1,474,535. The four vaccination and period groups of Table 1 (540,317; 140,646; 246,600; 546,972) sum to 1,474,535.

## Audited Claims & Verbatim Quotes

The methods passage on the interval estimates reads: "Incidence rate ratios (IRR) and incidence rate differences (IRD) were determined with 95% confidence intervals (CI)." The Cox model is described as adjusted for sex, season of birth and region, and the period trend as a negative binomial model offset by person-years.

The Table 2 row for girls, partially vaccinated, is printed as "Partially Vaccinated 17.1 0.81 0.52, 1.23 -4 -1, 3". Its incidence rate difference (-4) lies outside the printed interval (-1 to 3). The interval is the audited claim for chk-t2-girls-partial-ird-outside-ci.

The Table 1 subgroup rows are quoted as printed. The all-children completed-series row reads "Completed vaccination series, 2006-2017 540,317" with the girls row "Girls Completed vaccination series, 2006-2017 263,528" and the boys row "Boys Completed vaccination series, 2006-2017 276,730". The same layout applies to the partially vaccinated, not vaccinated 2006 to 2017, and not vaccinated 2001 to 2005 blocks, and to the sum-of-follow-up column.

The text on the post-2006 trend reads: "there was a 7.2% annual increase in the incidence prior to 2006 (95% CI: 3.4%, 11.2%) and a 6.9% decrease afterward (95% CI: 2.8%, 19.9%)." The pre-2006 interval is reproduced by the log-scale midpoint rule (7.2% from 3.4% and 11.2%). The post-2006 interval is not, and it was not sealed because the kernel needs a ratio scale and no passage in this paper prints the constant 100 as a token (see the unsealed list below).

## Deterministic Forensic Verification

Two checks are sealed: one discrepancy and one pass. The discrepancy is:

1. chk-t2-girls-partial-ird-outside-ci (regression_consistency). Printed estimate -4, printed 95% CI -1 to 3. The estimate lies outside its own interval, which the kernel reports as REGRESSION_CI_STAT_IMPOSSIBILITY. Recalculation from the printed counts gives a difference of -3.99 per 100,000 with a Poisson Wald interval of -11.4 to 3.4 (derived by the author of this report from the printed cases and person-years; not printed by the paper).

The Girls and Boys rows of Table 1 were also summed against the all-children rows. They fall short by 59, 11, 42 and 118 children, and by 120, 16, 68 and 247 person-years, in the order completed series, partially vaccinated, not vaccinated 2006 to 2017, and not vaccinated 2001 to 2005. These rows are unsealed. The paper does not state that the two sex rows cover every child, and a small group with unrecorded sex would produce shortfalls in both columns. The case counts do sum exactly in all four blocks.

Containment checks run across Table 2: 20 estimate-in-interval pairs (ten rows, each with an IRR and an IRD) were tested, and 19 passed. The only failing pair is the girls partially vaccinated IRD row sealed above. Containment is a check that does not depend on the interval method.

Passing recomputations. The cohort partition (540,317 + 140,646 + 246,600 + 546,972 = 1,474,535) reproduces exactly. Cases by group reproduce: 192, 81, 166 and 834 (girls plus boys in each block). Incidence rates in the All and sex rows of Table 2 reproduce from the printed cases and person-years at one decimal, except the boys partially vaccinated row listed below. The Table 1 mean years of follow-up reproduce from the printed sums and group sizes at two decimals in all twelve rows. The Table 5 percentages reproduce from the printed counts at one decimal in all ten ZIP-digit rows, and each row's three counts sum to the printed total. This block is sealed as chk-t5-zip-digit-vaccination-percentages (contingency, passing).

Table 3 and Table 4 p values. The printed p values were tested against the range reachable under two-decimal rounding of the printed hazard ratio and its interval (a Wald test on the log scale). All 19 p values with a printed interval fall inside that range. None is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the girls partially vaccinated row, the printed lower limit of -1 would need to be about -11 for the interval to contain the printed estimate of -4 and to match a Poisson Wald calculation from the printed counts (33 cases over 192,475 person-years and 83 over 392,756). For the unsealed sex blocks, the rows would sum to the printed totals if 59, 11, 42 and 118 children had no recorded sex. The paper prints no such count.

Unsealed values and the reasons they are unsealed:

- Boys, partially vaccinated, incidence rate printed 23.6 per 100,000. From the printed 48 cases and 202,952 person-years the value is 23.651, which rounds to 23.7. The miss is 0.0509 against a half-unit tolerance of 0.05. No kernel mode checks a single-rate value, so it is listed here as unsealed.
- Post-2006 trend, printed -6.9% with interval 2.8% to 19.9%. As ratios the interval is 0.801 to 0.972 and the printed value is 0.931. The log-scale midpoint of the interval is 0.882, an 11.8% decrease (derived by hand). The kernel needs the ratio expressed as 100 minus the printed percentage, and no passage prints 100 as a standalone token, so the check could not be bound. The pre-2006 interval is consistent with a log-scale interval.
- Hospitalization IRR for enteritis, printed 0.061 with interval 0.028 to 0.118. The log-scale midpoint is 0.0575. The interval reproduces exactly as the exact conditional (Clopper-Pearson-type) interval for 10 events against 540,317 and 75 events against 246,600 (0.0280 and 0.1182, derived). The asymmetry is therefore explained by the interval method, and it is not sealed.
- Table 2 year-of-birth 2012 to 2016, completed series IRR 0.46 with interval 0.26 to 0.86. The log-scale midpoint is 0.473. The stratum counts are not printed. The six overall and sex intervals in Table 2 that have printed counts (all, girls and boys, completed and partially vaccinated) match the exact conditional interval computed from those counts at the printed precision (derived), so the asymmetry in this row is plausibly the same method. Not sealed.
- Partially vaccinated IRR 0.99 with p = 0.967 in the text. The Wald p from the printed interval is 0.94 (derived), and the exact conditional test gives a p near 1.0 (derived). The test used is not stated in the paper. Not sealed.

## Falsification Checks & Alternative Explanations

Alternative explanations for the girls partially vaccinated interval were tested. Rounding of the printed estimate and limits cannot move the estimate from -4 into the printed interval. Using a different interval method, such as an exact conditional interval, does not change the requirement that the point estimate lie inside its own interval, so the containment failure holds for every method. A transposition or dropped digit in the lower limit is the most likely explanation and is stated as a counterfactual only.

For the sex blocks, the alternative of a sex-unknown group cannot be ruled out. The paper prints no count for unknown sex and no footnote on it, but it also does not say that the sex split is complete. The shortfalls are therefore listed as printed differences and are not a confirmed defect.

The post-2006 trend interval was compared with the symmetric log-scale interval that a negative binomial model normally gives. The other trend intervals in the same paragraph and in the age-specific results (3.4%, 3.0%, 1.6% and the 7.2% pre-2006 rate) reproduce under that same symmetric rule, and no exact-interval method has a printed count for a slope, so the post-2006 discrepancy is not explained by a different interval method used for those rows.

The Table 3 and Table 4 p values were tested for rounding consistency and none failed. Where a printed p and a printed interval disagree by a few thousandths, the rounding range of both printed values contains the p value.

## Limitations & Scope of Verdict

The audit is limited to the text, tables and figures in the cached source. Supplementary material was not retrieved, so no supplement content was checked. The Cox standard errors are not printed, so the hazard-ratio p values were tested only for rounding consistency. The Table 2 year-of-birth counts are not printed, so those rows were tested only as printed rates and ratios. The outcome window, the exposure definition and the insurer data are not reproduced; the audit verifies internal arithmetic and the consistency of printed values.

The sealed finding is an arithmetic discrepancy in the printed values. It does not address the causal interpretation of the vaccination association, which the paper presents as observational. The principal hazard ratio reproduces from its printed interval, and the sealed discrepancy is confined to one subgroup interval. The verdict concerns the printed numbers only.
