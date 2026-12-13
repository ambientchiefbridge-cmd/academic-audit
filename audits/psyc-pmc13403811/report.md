# Audit Report: Mental health, physical health, and social support in health profession students: a proof-of-concept study.

- Work ID: `psyc-pmc13403811`
- Track: `psych-behavior`
- DOI: `10.1186/s12909-026-09556-2`
- PMCID: `PMC13403811`
- Journal: BMC medical education

## Target Work & Canonical Source Anchors

- `pmc_pmc13403811` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13403811&retmode=xml` (SHA-256: `d8cca09c0b8e141ae81e28371a5694509aa6e7064ecc704c39dc66ed85be07e2`)

The target is a Phase Ia proof-of-concept survey study of first- and second-year students in osteopathic medicine, dental medicine, veterinary medicine, and physical therapy at one health sciences university. Surveys were administered in August (T1) and at the end of the fall semester (T2). The analysed sample is N = 38 students who completed both time points. The paper contains three tables and no figures. The precheck found no supplements, no registration numbers, and no linked code repositories. The source is the cached JATS XML retrieved on 2026-12-13.

Every number in this report is one of three kinds. Printed values are copied from the paper's tables or text. Derived values were computed in this audit from printed values, using scipy distribution functions. No value was read off a figure image, because the paper has none. Recomputed p-values for Spearman coefficients use the t-approximation implemented in the forensic kernel with df = N - 2 = 36, not an exact permutation distribution.

## Audited Claims & Verbatim Quotes

The audit covered the following claims. The F test appears in the Results text: "( F (1,32) = 7.07, p = 0.01)". The Methods state that "Nonparametric tests were used due to small sample size and unbalanced subgroups". The abstract reports Spearman coefficients with the label "p < 0.01": "perceived stress ( rho = -0.43, p < 0.01)", "depression ( rho = -0.43, p < 0.01)", and "physical symptoms ( rho = -0.46, p < 0.01)". The Results state "N = 38 students completed both time points." Table 1 prints counts and percentages for program, year, race, ethnicity, gender, and sexual orientation, for example "DO 20 52.6 DVM 11 28.9 DDM 6 15.8".

## Deterministic Forensic Verification

Seven checks were run and all seven returned REPRODUCED_CLEAN. Check chk-1 recomputes the F test with df1 = 1 and df2 = 32. The recomputed two-tailed p is 0.01214 (derived), which agrees with the printed p = 0.01 at two decimals. Checks chk-2, chk-3, and chk-4 recompute the three abstract Spearman coefficients with n = 38. The recomputed p-values are 0.00705 for rho = -0.43 (derived), 0.00705 for rho = -0.43 at T2 depression (derived), and 0.00366 for rho = -0.46 (derived). All three are below the printed p < 0.01.

Checks chk-5, chk-6, and chk-7 verify Table 1 percentages against the printed total of 38. Program percentages recompute as 52.63 for DO (printed 52.6), 28.95 for DVM (printed 28.9), and 15.79 for DDM (printed 15.8), all derived. Gender recomputes as 68.42 for female (printed 68.4) and 31.58 for male (printed 31.6). Year recomputes as 76.32 for first year (printed 76.3) and 23.68 for second year (printed 23.7). The printed counts sum to 38 in each table, so the margins are consistent.

Discrepancies that were seen but not counted, per the bundle rules, are listed here. First, the abstract labels rho = -0.34 (anxiety, T1) with p < 0.01, but the recomputed p is 0.0368 (derived), and Table 3 marks it with one star. Second, the abstract labels rho = -0.40 (depression, T1) with p < 0.01, but the recomputed p is 0.0128 (derived), and the rounding range of rho gives 0.0117 to 0.0141 (derived). Table 3 marks it with two stars. Third, Table 3 marks rho = 0.47 (anxiety with physical symptoms, T1) with one star, but the recomputed p is 0.0029 (derived), which corresponds to two stars under the table's own legend. None of these three changes a significance decision at alpha = 0.05. Fourth, the Table 3 legend reads "* p <= 0.5", which appears to be a typo for 0.05. Fifth, Table 1 prints 2.7 for DPT, while 1/38 = 2.63 (derived), and prints 10.6 for Native American, while 4/38 = 10.53 (derived). Both differences are under 0.2 point, so they are not counted. Sixth, the Results state a "survey completion rate of 99%", while 38 of 40 targeted students (95.0%, derived) completed both surveys. The denominator for the 99% figure is not stated, so it may be an item-level rate. Seventh, the F test is reported with df2 = 32, but N = 38 would give df2 = 36 for a two-group comparison (derived p 0.01162). The printed p agrees under df2 of 32, 34, or 36, and the model and any covariates are not described, so this is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from printed values to the seven checks. For the F test, the printed p = 0.01 implies a true p in [0.005, 0.015). Across df2 = 32 to 36, the recomputed p ranges from 0.01162 to 0.01214 (derived), inside that interval. For the printed p = 0.01 to be inconsistent at two decimals, the F statistic would have to lie outside 6.61 to 9.09 (derived, df2 = 32); the printed 7.07 lies well inside that range, so the reported p is insensitive to the df discrepancy.

For the Spearman coefficients, the printed rho values carry two decimals. The rounding interval for rho = -0.43 is [-0.435, -0.425], which gives recomputed p between 0.00635 and 0.00782 (derived). The rounding interval for rho = -0.46 is [-0.465, -0.455], giving p between 0.00327 and 0.00410 (derived). Both stay below 0.01, so the reported "p < 0.01" for those two coefficients holds across the rounding range. For rho = -0.40, the same procedure gives p between 0.01166 and 0.01411 (derived), which does not fall below 0.01 at any point in its rounding range; this is the discrepancy noted above.

For Table 1, the stated total of 38 matches the printed counts in every table. The 0.2-point rounding tolerance is not exceeded by any percentage that was included in a check.

## Falsification Checks & Alternative Explanations

The significance claims were tested by recomputation under the kernel's t-approximation for Spearman coefficients. An exact Spearman permutation p for n = 38 could differ slightly from the t-approximation, particularly near the 0.01 threshold, so the abstract's threshold claims are only tested to that approximation. The F test was tested under df2 values 32, 34, and 36, and all three give the printed p at two decimals. The Methods describe only nonparametric tests, while the Results report an F statistic. The model behind the F statistic is therefore not described, and an adjusted model with undisclosed covariates would explain a df2 of 32. This explanation cannot be confirmed from the text.

The Table 3 star assignments were tested against the table's own legend. Three of the stars disagree with the recomputed p-values, as listed above. The alternative explanation is that the stars were assigned under a different rule or from an earlier analysis, which the paper does not state. Table 2 reports a column headed "Wilcoxon signed-rank statistic (W)" with values 4.34, 2.90, 3.17, and 2.82. These values are consistent with two-tailed normal p-values of 0.00001, 0.0037, 0.0015, and 0.0048 (derived), and with the printed stars. The values appear to be z-type statistics rather than rank sums, but this cannot be confirmed without the data.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers seven checks: one F test, three Spearman coefficients from the abstract, and three Table 1 percentage sets. It does not cover the Table 2 means, standard deviations, or Wilcoxon statistics, because those require the raw data. The paper states that the dataset is deposited on Kaggle, but that deposit was not downloaded for this audit, so no check against raw responses was run. The verdict also does not cover the study design, the choice of nonparametric methods, the claims about Hispanic students, or the interpretation of the correlations. Conclusions about causality are outside the scope of a deterministic check, and the paper itself describes its design as proof-of-concept.

The discrepancies listed under the deterministic section are reported only and are not findings. They concern printed p-value labels, star assignments, two rounding differences under 0.2 point, a completion-rate denominator, and an F-test df that is not explained by the methods text. None of them changes a significance decision.
