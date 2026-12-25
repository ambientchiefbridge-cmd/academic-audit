# Audit Report: Contribution of DNA methylation predicted leptin to all-cause, cancer, and cardiovascular mortality among US adults aged 50 years and older: findings from NHANES 1999-2002.

- Work ID: `nutr-pmc12976403`
- Track: `nutrition-epi`
- DOI: `10.1177/20420188261426713`
- PMCID: `PMC12976403`
- Journal: Therapeutic Advances in Endocrinology and Metabolism (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc12976403` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12976403&retmode=xml` (SHA-256: `1e243803ebeaf79d818ab52d44df3f6bde013197ba759f3b316cfd98b6f2416a`)

The paper reports a population-based cohort analysis of 2,531 adults aged 50 years and older from NHANES 1999-2002, with DNA-methylation-predicted leptin derived from whole-blood profiles. Mortality was linked to the National Death Index, with follow-up ending on 31 December 2019. Cox models with survey weights estimate hazard ratios across quartiles of the predicted leptin value, with Quartile 2 as the reference. The study has five tables: Table 1 (baseline characteristics by quartile), Table 2 (hazard ratios for all-cause, cancer and cardiovascular mortality, Models 1 to 4), and Tables 3 to 5 (subgroup hazard ratios for the three outcomes). The source states that trial registration is not applicable, and no NCT identifiers are listed. Totals quoted below as deaths (1,360 all-cause, 271 cancer, 435 cardiovascular) are derived by summing the four quartile rows of Table 2.

Table 1 and Table 2 are printed in the cached JATS XML as text tables. Supplemental Tables 1 to 4 and Figures 1 to 4 were not retrieved, so no value below was read from a figure image.

## Audited Claims & Verbatim Quotes

The claims checked against the printed tables are listed here with the printed token that carries each value.

1. Abstract and Results, all-cause mortality, fully adjusted: the hazard ratios 1.28 (1.00-1.62) for Quartile 1, 1.32 (1.01-1.73) for Quartile 3 and 1.35 (1.11-1.64) for Quartile 4 match the Model 4 cells of Table 2 exactly. Quartile 2 is the reference with 1.00.
2. Abstract, cardiovascular mortality: Quartile 4 versus Quartile 2 is described as limited to the highest quartile. Table 2 Model 4 prints 1.66 (1.17-2.37) for Quartile 4, and the Quartile 3 cell 1.46 (0.90-2.37) includes 1.00 within its bounds. The description is consistent with the printed intervals.
3. Abstract, cancer mortality: the fully adjusted estimates are not described as significant. Table 2 Model 4 prints 1.31 (0.71-2.42) for Quartile 4, which includes 1.00, so the description is consistent.
4. Abstract, counts: 1,360 deaths and 2,531 participants. The four quartile death counts (288, 292, 345, 435) sum to 1,360. The four quartile participant counts (585, 611, 638, 697) sum to 2,531 and equal the Table 1 N.
5. Abstract and Results, follow-up: a mean follow-up of 17.1 years. Table 2 person-years total 35,393 (8,364 + 8,936 + 8,981 + 9,112). Over 2,531 participants this is 13.98 years per participant on an unweighted reading. This claim is not resolved; see the verification section.
6. Results, Table 1 p values: age 0.002, education 0.002, body mass index below 0.001, cardiovascular history 0.054, smoking 0.5, alcohol 0.4, systolic pressure 0.089, diastolic pressure 0.10, total cholesterol 0.6 and ethnicity 0.11. Each value is printed in the Table 1 p column, and each is described in the text as in the printed direction.
7. Methods, participant flow: 4,983 participants, 2,451 excluded for missing demographic or methylation data or sample weights, and one excluded for a negative predicted value. The arithmetic 4,983 - 2,451 - 1 = 2,531 holds.
8. Results, Table 1 paragraph: "Participants in Q4 had a significantly higher prevalence of diabetes mellitus." Table 1 has no diabetes row, so this statement cannot be checked against a printed value.

## Deterministic Forensic Verification

Four `table_ratio_and_subgroup` checks were sealed, each in the log-ratio CI midpoint mode with decimals set to 2, ratio kind HR and a CI level of 0.95. Each check takes the printed hazard ratio and its printed bounds. The kernel tests whether the ratio sits at the geometric midpoint of the bounds within the printed rounding. All four checks passed with no anomaly.

- chk-1: all-cause, Quartile 4, Model 4, 1.35 (1.11-1.64). Derived geometric midpoint 1.3492. Rounding-consistent range of the midpoint 1.3441 to 1.3543, overlapping the printed range 1.345 to 1.355.
- chk-2: all-cause, Quartile 3, Model 4, 1.32 (1.01-1.73). Derived midpoint 1.3219. Rounding-consistent range 1.3167 to 1.3270, overlapping the printed range 1.315 to 1.325.
- chk-3: all-cause, Quartile 1, Model 4, 1.28 (1.00-1.62). Derived midpoint 1.2728. Rounding-consistent range 1.2677 to 1.2779, overlapping the printed range 1.275 to 1.285 only between 1.2750 and 1.2779. This is the narrowest overlap among the sealed checks.
- chk-4: cardiovascular, Quartile 4, Model 4, 1.66 (1.17-2.37). Derived midpoint 1.6652. Rounding-consistent range 1.6599 to 1.6705, overlapping the printed range 1.655 to 1.665.

Outside the sealed set, the same rounding-interval arithmetic was run on all 273 printed ratio cells that carry a confidence interval in Tables 2 to 5. The Quartile 2 reference cells, which print 1.00 without an interval, were excluded. Zero cells failed. Three cells pass with narrow margins and are listed here without sealing: the cardiovascular per-SD estimate in Table 2 Model 1, 1.66 (1.32-2.11), with a margin of 0.0013; and two age 65 and older cells in Table 4, 0.98 (0.51-1.92) for Quartile 1 with a margin of 0.0016, and 1.26 (0.64-2.44) for Quartile 4 with a margin of 0.0008. Rows run: 273 ratio cells. Rows sealed: 4.

Count reconciliations were checked by hand and are count-only, so they are not substantive checks. Each of the eight categorical blocks in Table 1 sums to its printed N, and its four quartile columns sum to the overall column: ethnicity 2,531, marital status 2,419, family poverty ratio 2,234, education 2,527, smoking 2,525, alcohol 2,404, physical activity 2,521, and healthy eating index 2,430. The sex row sums to 1,247 and the cancer history and cardiovascular history rows sum to 343 and 500.

The printed Table 1 percentages do not reproduce from the printed counts. Female participants are 1,247 of 2,531, or 49.3 percent, against the printed 54 percent. Cancer history is 343 of 2,528, or 13.6 percent, against the printed 17 percent. The percentages are therefore treated as survey-weighted, and they were not used as contingency checks.

The overall age mean of 64 (10) was compared with the weighted average of the quartile means, using the quartile counts 585, 611, 638 and 697. That average is 64.31, inside the integer rounding of the printed value. The overall mean is not used as a substantive check, because the percentages in the same table are weighted and the means are presumed weighted too.

Printed p values in Table 1 and the trend and interaction p values in Tables 2 to 5 were not recomputed. The source names only the test family in the Table 1 footnote, and no test statistic is printed for any of them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the audit path: the printed hazard ratios and bounds in Table 2 feed the log-ratio midpoint check, and the participant and death counts feed the count reconciliations.

The rounding sensitivity of the sealed checks is small. For chk-3, the printed point estimate 1.28 requires a true value of at least 1.275, while the geometric midpoint of the printed bounds reaches at most 1.2779 once the bounds are read at their upper rounding limits. The printed value is therefore compatible only in the band 1.275 to 1.2779.

The follow-up discrepancy has a counterfactual of its own. With 2,531 participants, a mean follow-up of 17.1 years implies 43,280 person-years (17.1 multiplied by 2,531), against the printed total of 35,393. The difference is 7,887 person-years, or about 3.1 years per participant. The gap is a derived number. It is not a finding, because the text does not say whether the 17.1-year mean is survey-weighted, and the printed person-years may also be weighted.

Two subgroup rows print identical values to a different row. In Table 5, the Current-smoker row is identical to the Never-smoker row in all six printed values, including the interval 2.03 (1.30-3.16) and the trend p value 0.107. In Table 4, the Current-smoker row is identical to the Current-smoker row of Table 3, with 1.57 (0.86-2.88), 1.28 (0.68-2.40), 1.60 (0.89-2.89) and a trend p value of 0.715. The outcomes differ in event count, with 271 cancer deaths against 1,360 all-cause deaths, so identical intervals across outcomes would be unexpected. No computation in this audit establishes why the rows match.

## Falsification Checks & Alternative Explanations

Alternative 1 for the Table 1 percentages is survey weighting. It accounts for the mismatch with unweighted counts in every categorical row checked, and it is consistent with the stated use of sample weights in the Methods.

Alternative 2 for the follow-up gap is that the 17.1-year mean is survey-weighted while the person-years are unweighted, or the reverse. The source does not define either quantity precisely, so the gap cannot be resolved from the printed material.

Alternative 3 for the repeated subgroup rows is a transcription error in the table layout or a true coincidence. The printed material cannot distinguish the two. The rows were not sealed as findings because each row passes the log-ratio check when read alone.

Alternative 4 for the diabetes statement is that the diabetes comparison is drawn from a dataset or table not printed here. The Table 1 rows print no diabetes data, so the statement remains unverified.

The Methods list subgroup factors that do not appear in Tables 3 to 5: diabetes, hypertension, chronic kidney disease, and history of cardiovascular disease or cancer. The Methods also describe Kaplan-Meier estimates "within each tertile," while the analyses use quartiles. Table 1 prints the sex row without a category label. The text describes the 54 percent as female, which is consistent with the printed row.

The sealed checks use the Model 4 cells, which the source labels as the most fully adjusted model. The Methods state that the Cox models were weighted, and that is the condition under which Wald intervals on the log scale are expected to be symmetric. No alternative denominator, degrees of freedom or correction is required to explain the four sealed checks.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN rests on the four sealed log-ratio checks, which test printed hazard ratios and their bounds for internal arithmetic. The sealed checks do not test the Cox model, the covariate selection, the survey weights, the proportional-hazards assumption or the causal interpretation. The 273-cell pass is reported as a hand computation and is not part of the sealed evidence.

Supplemental Tables 1 to 4 were not retrieved. The sensitivity analyses that depend on them, and the Model 1 to 4 results for the sensitivity samples, are therefore not verified. Figures 1 to 4, including the spline and cumulative incidence curves, were not retrieved, and no value was read from them. The NHANES public-use data and the weights were not used, so the survey design cannot be tested directly.

The printed p values in Table 1 and the trend and interaction p values in Tables 2 to 5 were not recomputed, because the test names and statistics are not printed. The follow-up gap, the repeated subgroup rows and the diabetes statement are reported as observations. They are not sealed as findings, because no kernel check fails on them and the printed material does not settle them.
