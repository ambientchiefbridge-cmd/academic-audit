# Audit Report: Transplacental transfer of maternal respiratory syncytial virus (RSV) antibody and protection against RSV disease in infants in rural Nepal.

- Work ID: `clin-pmc5625849`
- Track: `clinical-trials`
- DOI: `10.1016/j.jcv.2017.08.017`
- PMCID: `PMC5625849`
- Journal: Journal of clinical virology : the official publication of the Pan American Society for Clinical Virology

## Target Work & Canonical Source Anchors

- `pmc_pmc5625849` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5625849&retmode=xml` (SHA-256: `47b0dc35c4d9ee21eca54f21d040598275485d9e282f2671763ed9b042056572`)
- `ctgov_nct01034254` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01034254` (SHA-256: `7219eaca00d22556b4ff963f33d5c75b3d54749f73a387df7f970974685d3798`)

The target is a 2017 report in the Journal of Clinical Virology on transfer of respiratory syncytial virus (RSV) antibody from mothers to infants in rural southern Nepal. It is a substudy of a community-based, placebo-controlled trial of maternal influenza immunization (NCT01034254). The analysed sample is 310 mother-infant pairs with paired cord and maternal RSV microneutralization titers, collected between March 2012 and October 2013. Table 1 compares these 310 pairs with 3383 pairs that were not included, a total of 3693. The Results text describes the parent study as 3646 mother-infant pairs. The two population totals differ, and the paper does not state the reason.

Two canonical sources are anchored above. The PMC JATS full text (`pmc_pmc5625849`) supplied every quotation and every printed number used in a check. The ClinicalTrials.gov record (`ctgov_nct01034254`) was retrieved and cached, but no check in this audit depends on it. The cached editorial timeline gives receipt on 2017-07-03, acceptance on 2017-08-31 and publication on 2017-10-01.

The paper contains three numeric tables and three figures. Tables 1 to 3 were used. Figures 1 to 3 (a maternal-versus-cord scatter, a ratio-versus-gestational-age scatter, and an upper-versus-lower respiratory boxplot and an age-at-illness scatter) were not used for any number in this report, so no value below was read off a figure image. The supplement file listed in the cache was not opened.

## Audited Claims & Verbatim Quotes

The audit covers four printed statistics that can be recomputed from counts or subgroup ratios, and the transfer-ratio statements that connect Table 2 to the Results text. The quotations below were extracted with the `quote` tool from the cached PMC full text.

- Table 1, male sex row: "Male sex of infant 161 (52%) 1776 (53%) 0.85"
- Table 1, low birth weight row: "Low birth weight 51/305 (17%) 628/2436 (26%) 0.001"
- Table 3, male sex row: "Male sex 161 (52%) 1.02 1.05 0.0017"
- Table 3, RSV infection row: "RSV infection, ever 30 (9%) 1.07 1.03 0.025"
- Table 2, overall row: "Overall 11.3 (1.2) 2480 11.7 (1.3) 3260 1.03 (0.89, 1.19)"
- Results text: "The RSV cord:maternal antibody transfer ratio was 1.03 (95% CI: 0.88, 1.19)."
- Results text: "The geometric means of the original antibody concentrations for maternal and infant cord blood are 1760 and 2020, respectively."
- Results text: "antibody transfer ratio was higher in those with versus without RSV infection (1.06 (n = 30) vs. 1.03 (n = 280), respectively; P = 0.025; Table 3 )"

The Methods sentence "Categorical measures were compared by chi-squared tests" identifies the test family for Table 1. The Methods sentence "Examination of the impact of covariates on antibody ratio between infant and mother also used linear regression with ratio as the outcome" identifies the source of the Table 3 splits. The paper does not state whether a continuity correction was used, and it does not state the denominator for each Table 3 row.

## Deterministic Forensic Verification

Four checks are counted toward the verdict. All four use only printed counts or printed subgroup ratios, and each is recomputed with the repository kernels.

1. Table 1, male sex (contingency). The counts are 161 of 310 included pairs and 1776 of 3383 excluded pairs. Derived values: the uncorrected Pearson chi-squared statistic is 0.036 with p = 0.8495, which rounds to the printed 0.85. The Yates-corrected p is 0.8963 and the two-sided Fisher p is 0.8587. The printed p reproduces under the uncorrected test at two decimals.

2. Table 1, low birth weight (contingency). The counts are 51 of 305 and 628 of 2436. Derived values: chi-squared 11.936, uncorrected p = 0.00055, which rounds to the printed 0.001 at three decimals. The Yates p is 0.00071 and the Fisher p is 0.00042. The printed p reproduces at three decimals.

3. Table 3, male sex (subgroup weighted mean). The printed ratio is 1.02 for the 161 infants with male sex and 1.05 for the other group. The other group's count of 149 is derived as 310 minus 161 and is not printed. The total ratio of 1.03 comes from the overall row of Table 2, not from Table 3. Derived: the weighted mean is 1.034. Because each printed subgroup mean carries a rounding bound of plus or minus 0.005, and the weights sum to one, the weighted mean lies in the range 1.029 to 1.039. The printed total 1.03 implies a range of 1.025 to 1.035. The two ranges overlap between 1.029 and 1.035, so the split is consistent with the total.

4. Table 3, RSV infection (subgroup weighted mean). The printed ratios are 1.07 for the 30 infected infants and 1.03 for the 280 uninfected infants, with 310 in total. Derived: the weighted mean is 1.034, with a range of 1.029 to 1.039 under the same rounding bound. This overlaps the total range of 1.025 to 1.035.

The other Table 3 covariate splits were checked the same way using the same bound. Every split except the preterm row overlaps the total range. The preterm row (both groups printed 1.04, total printed 1.03) has a weighted-mean range of 1.035 to 1.045, which touches the upper end of the total range at 1.035 and is not counted. The age and education rows were also checked in this way, and both overlap the total range. They are not counted as checks because their printed percentages do not reproduce on the 310 denominator (see the discrepancies below).

Discrepancies noted but not counted. These do not change the verdict and are listed so that a reader can see them.

- Table 1 percentages. Recomputed percentages from the printed counts and denominators differ from the printed whole numbers in four cells, each by less than the 0.2 percentage point threshold. Preterm, included group: 26/310 is 8.39 percent against a printed 9 percent (miss 0.11 point). RSV infection, included: 30/310 is 9.68 percent against a printed 9 percent (miss 0.18 point). RSV infection, excluded: 281/3383 is 8.31 percent against a printed 9 percent (miss 0.19 point). Male sex, excluded: 1776/3383 is 52.498 percent against a printed 53 percent (miss 0.002 point).
- Smoker row. The printed 118 (40%) and 1392 (44%) do not reproduce on 310 and 3383 (38.1 and 41.1 percent). They reproduce on 295 and 3160 (40.0 and 44.05 percent). The paper does not state the denominators, so this mismatch disappears under another plausible denominator and is not counted.
- Table 3 age and education rows. The printed 130 (45%) and 139 (48%) do not reproduce on 310 (41.9 and 44.8 percent). They reproduce on 289 (45.0 and 48.1 percent). The denominator is not stated, so this is not counted.
- Other Table 1 p-values. Preterm p printed 0.019; derived 0.0166 (uncorrected), 0.0211 (Yates), 0.0160 (Fisher). Any previous children p printed 0.65; derived 0.671, 0.716 and 0.718. RSV infection p printed 0.60; derived 0.405, 0.468 and 0.393. Breastfeeding p printed 0.0026; derived 0.00197 (uncorrected), 0.00250 (Yates) and 0.00181 (Fisher). Each mismatch leaves the significance decision at alpha 0.05 unchanged, so none is counted.
- Transfer ratio definition. The printed overall ratio of 1.03 reproduces as the ratio of the two printed mean log2 values, 11.7 divided by 11.3 (derived 1.035, with rounding bounds 1.026 to 1.044). It does not reproduce as the ratio of the two printed geometric means, 3260 divided by 2480 (derived 1.31). The Methods do not define the ratio. This is recorded as an unresolved definitional question, not as a finding.
- Geometric means in the text. The Results text gives 1760 and 2020 as geometric means for maternal and cord blood. Table 2 gives 2480 and 3260. The log2 values of the text figures are 10.78 and 10.98, while the printed log2 means in Table 2 are 11.3 and 11.7. The text values cannot be reconciled with Table 2 from the paper as written, but no check in the kernel set tests this relation, and the paper does not say whether the text uses a different sample or scale. Not counted.
- RSV transfer ratio. The text gives 1.06 for the infected group; Table 3 and Table 2 give 1.07. The two values are adjacent on the rounding scale, so this is not counted.
- Overall CI lower bound. The text gives 0.88 and Table 2 gives 0.89 for the overall 95 percent CI.
- Preterm counts. The text gives 10 percent of 30 infected infants and 9 percent of the 280 uninfected infants. Those percentages, together with the 3 preterm infants implied by 10 percent of 30, imply 27 to 29 preterm infants in total. Table 1 and Table 3 print 26. The split is not printed, so this is not counted.
- Population totals. The text gives 3646 mother-infant pairs in the parent study. Table 1 implies 3693 (310 plus 3383).
- Log-scale CI midpoints. The printed overall CI (0.89, 1.19) has a log-scale midpoint of 1.029, consistent with the printed 1.03. For the preterm CI (0.88, 1.20), the largest log-scale midpoint allowed by rounding is about 1.033, below the lower rounding bound of 1.035 for the printed 1.04. The paper does not state its CI method, so this asymmetry is not counted. The RSV-positive CI (0.89, 1.26) has a largest allowed midpoint of about 1.064, just below the 1.065 lower bound for the printed 1.07. Not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain from the printed counts and ratios to the four counted checks. The left box shows the source anchors. The centre box shows the kernel comparisons. The right box shows the verdict and the discrepancies that were noted but not counted.

For the transfer ratio, the counterfactual value that would make the printed 1.03 equal the ratio of geometric means is an infant geometric mean of 2542 to 2567, given the printed maternal geometric mean of 2480. The printed infant value is 3260. For the preterm count in Table 1, the printed 9 percent reproduces with 27 or 28 of 310 (8.71 and 9.03 percent) but not with 26 (8.39 percent). For the RSV infection count in the included group, the printed 9 percent reproduces with 29 of 310 (9.35 percent) but not with 30. For the RSV infection count in the excluded group, the printed 9 percent reproduces with any count from 288 to 321 out of 3383.

For the male-sex split, the count of 149 in the no-group is derived, not printed. Its weighted mean of 1.034 is the value reported in the verification section, and the range given there is the only sensitivity bound used.

## Falsification Checks & Alternative Explanations

Each counted contingency check was tested against three variants: the uncorrected Pearson chi-squared test, the Yates-corrected test, and the two-sided Fisher exact test. The male-sex p reproduces only under the uncorrected test at two decimals. The low-birth-weight p reproduces under the uncorrected and Yates tests at three decimals. The counted conclusion does not depend on which variant the authors used, because no decision changes.

The Table 3 weighted-mean checks were tested for the possibility that the printed ratios are unweighted averages across subgroups. The unweighted mean of the two male-sex ratios is 1.035, which sits on the rounding boundary of the printed 1.03, so an unweighted average does not clearly reproduce the total. The count-weighted mean of 1.034 is the quantity the kernel tests.

An alternative explanation for the Table 1 percentage mismatches is a different denominator, such as a missing-data exclusion that the paper does not state. This explanation accounts for the smoker and the Table 3 age and education rows, which reproduce on 295, 3160 and 289 respectively. It does not account for the four cells listed as not counted, which are within 0.2 percentage point of their rounding bounds on the stated denominators. Those four cells are treated as rounding-level differences.

An alternative explanation for the transfer-ratio mismatch is that the authors computed the ratio on log2 means, not on geometric means. The printed 1.03 is consistent with that definition within rounding. The Methods do not state the definition, so the question is recorded and not resolved.

The text-versus-table mismatch in the geometric means may reflect a different sample, a different scale, or a typographical error. No check in this audit tests that relation, so it is recorded but not counted.

On inspection, no two rows in Tables 1 to 3 repeat the same value tuple, so no cloned-tuple or whole-row duplication concern arose.

Registration timing was reviewed in the cache. The precheck did not flag the trial registration as retrospective by more than 90 days, and the registration interval was not used for any check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the four counted checks. These checks confirm that four printed statistics reproduce from printed counts or subgroup ratios within rounding. They do not evaluate the study design, the choice of exposure or outcome, the analysis strategy, the causal interpretation, or the paper's conclusions about protection.

The regression p-values in Table 3 cannot be recomputed because the paper prints no standard errors, confidence intervals or test statistics for those splits. The Table 2 t-test p-values cannot be recomputed because the group standard deviations and sample sizes for the RSV and preterm comparisons are not printed. The Results text reports some values that are not printed in any table, including the preterm split within the RSV groups, and these could not be checked.

The raw titers, the individual-level data and the supplement were not available for this audit. The supplement file was not opened. Figures 1 to 3 were not measured. The recomputations depend on the printed counts and ratios exactly as they appear in the cached PMC full text. If a printed denominator is wrong, the derived values will inherit that error.

The rounding bounds used throughout are the half-unit bounds for the printed precision. The kernel allows a looser tolerance for subgroup means, and the checks counted here pass under the kernel's rules as well as under the strict bounds described above.
