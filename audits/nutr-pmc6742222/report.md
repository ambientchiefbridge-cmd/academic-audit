# Audit Report: Mother's dietary quality during pregnancy and offspring's dietary quality in adolescence: Follow-up from a national birth cohort study of 19,582 mother-offspring pairs.

- Work ID: `nutr-pmc6742222`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1002911`
- PMCID: `PMC6742222`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The target is a 2019 PLoS Medicine report from the Danish National Birth Cohort on the association between maternal Healthy Eating Index (HEI) quartiles during pregnancy and offspring HEI quartiles at age 14. The canonical source is the PMC JATS XML record `pmc_pmc6742222`, retrieved as `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6742222&retmode=xml` with SHA-256 `1a3c8b2cf5f2f3259e5f627c008f1a98bddc5d4440245974c0f81b5ecca97c44`. The analysed sample is stated as 19,582 mother-offspring pairs (Table 3 header). The paper prints six tables: the HEI component definitions (Table 1), maternal and offspring characteristics (Table 2), quartile-level dietary intake (Table 3), correlation coefficients (Table 4), and log-linear binomial risk ratios (Tables 5 and 6, the second stratified by prepregnancy BMI).

No figure image and no supplementary file was used in this audit. Every value below is classed as one of three kinds. Printed values appear verbatim in the paper. Derived values were computed in this audit from printed values by the arithmetic stated beside them. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The audit covers five printed statements. Each is quoted from the JATS record through the verified quote tool.

- Table 2 summary of the HEI distribution: `Overall (23.5 ± 7.4 points)`, with quartile means and standard deviations `Q1 (14.7 ± 2.6 points)`, `Q2 (20.6 ± 1.6 points)`, `Q3 (25.4 ± 1.5 points)`, and `Q4 (33.4 ± 4.5 points)`. These values are printed.
- Table 3 quartile sizes: `Q1 ( n = 4,879)`, `Q2 ( n = 4,948)`, `Q3 ( n = 4,898)`, and `Q4 ( n = 4,857)`. These values are printed.
- Table 5 highest-quartile row: `Q4 1,726/4,857 2.14 (1.98, 2.30)`. The case count, denominator, relative risk, and interval are printed.
- Table 6 normal-weight stratum, highest-quartile row: `Q4 1,232/3,471 2.17 (1.99, 2.39)`. These values are printed.
- Results text: `Pearson r = 0.22, p < 0.001`, describing the maternal and offspring HEI correlation. These values are printed.

## Deterministic Forensic Verification

Five checks were run with the desk kernels. All five returned REPRODUCED_CLEAN.

1. Subgroup mean and pooled SD conservation (table_ratio_and_subgroup, subgroup_weighted_mean_conservation). The four quartile means, SDs, and sizes from Tables 2 and 3 were supplied with total_n 19,582, total mean 23.5, and total SD 7.4, at one decimal place. The weighted mean of the quartile means is derived as 23.5054. Under half-unit rounding of each input the derived pooled mean lies between 23.4554 and 23.5554, which contains the printed 23.5. The derived pooled SD range is 7.3287 to 7.4428, which contains the printed 7.4.
2. Log-scale interval midpoint, Table 5 highest quartile (table_ratio_and_subgroup, log_ratio_ci_midpoint). Printed RR 2.14 with interval 1.98 to 2.30. The implied log midpoint is 2.134 (tool output) and the asymmetry z is 0.0733. The tool recorded no anomaly. The crude ratio computed directly from the printed counts is 2.1352 (derived: (1,726/4,857)/(812/4,879)). A Wald interval on the log scale from the same counts is 1.984 to 2.298 (derived), which matches the printed bounds at two decimals.
3. Log-scale interval midpoint, Table 6 normal-weight highest quartile (table_ratio_and_subgroup, log_ratio_ci_midpoint). Printed RR 2.17 with interval 1.99 to 2.39. The tool's implied midpoint is 2.181 and the asymmetry z is 0.1067. The tool recorded no anomaly because the deviation is inside its tolerance. The crude ratio computed directly from the printed counts is 2.1793 (derived), which is not the printed 2.17. This observation is discussed in the counterfactual section and is not counted as a finding.
4. Contingency margins, Table 5 (contingency). The case and non-case cells were supplied as 2 by 4 counts. The non-case cells are derived by subtracting printed cases from printed denominators (4,067; 3,868; 3,606; 3,131). The row totals reproduce the printed denominators 4,879; 4,948; 4,898; and 4,857, and the grand total 19,582 matches the stated sample size. Separately, the case column sums to 4,910 (derived), which equals the printed offspring Q4 count `Q4 ( n = 4,910)` in the Table 3 offspring block.
5. Pearson correlation significance (nhst, test type r). The printed r of 0.22 was tested with df1 = 19,580 and two-sided tails. The tool recorded no decision or precision mismatch. The derived t statistic is 31.56 and the derived two-sided p is 3.0e-213, which is below the printed bound of 0.001.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The relative risks in Tables 5 and 6 are crude ratios of two proportions, each proportion being offspring in the highest quartile divided by the mother's quartile denominator. Printed counts are integers, so the ratio computed from them carries no rounding uncertainty of its own. Printed ratios are reported to two decimals, so an exact computed ratio is consistent with a printed value when it lies in the interval [printed - 0.005, printed + 0.005).

Applying that test to all fifteen crude ratios printed in Tables 5 and 6 (three in Table 5, twelve across the four BMI strata), fourteen agree with the printed two-decimal value. The Table 5 highest quartile is 2.1352 (derived), which rounds to 2.14 but lies only 0.00024 above the rounding boundary of 2.135. The one cell that does not agree is the normal-weight highest quartile in Table 6. The printed value is 2.17, while the ratio computed from its printed counts (1,232/3,471 divided by 500/3,070) is 2.1793 (derived). The computed value is 0.0093 above the printed value and rounds to 2.18.

As a counterfactual, holding the printed numerator and the printed Q1 count fixed, the printed 2.17 would be reproduced if the normal-weight Q4 case count were between 1,224 and 1,229 (derived), instead of the printed 1,232. Holding the printed counts fixed, it would be reproduced if the normal-weight Q1 denominator were between 3,050 and 3,063 (derived), instead of the printed 3,070. Neither value is printed anywhere in the paper, and this audit does not assert which, if either, is correct. The printed confidence interval (1.99, 2.39) agrees with the Wald interval computed from the printed counts (1.988 to 2.389, derived).

## Falsification Checks & Alternative Explanations

Each clean check records a methods quote. For the subgroup check the quote is the Table 2 footnote that names the one-way ANOVA. For the ratio checks it is the Methods sentence `A log-linear binomial model was used to estimate the relative risk`. For the contingency check it is the Table 5 footnote defining cases. For the correlation check it is the Methods sentence about correlations between maternal and offspring HEI.

Alternative explanations for the Table 6 cell were considered. A different denominator or case count in an analysis not printed in the paper would produce the printed 2.17, and that cannot be tested from the source. The printed normal-weight stratum is also a subset of the full sample, and the stratum totals in Table 6 sum to 18,661 rather than 19,582 because the missing-BMI category is not printed in that table; this difference does not change the printed normal-weight counts used in the computation.

Three further textual statements were compared with the printed tables and were not counted as checks. First, the Results text gives the highest-quartile RR as `RR: 2.1; 95% CI: 1.9, 2.3`, whereas Table 5 gives 2.14 (1.98, 2.30). At one decimal place the lower bound 1.98 rounds to 2.0, not 1.9. Second, the Results text gives the fully adjusted model B as `RR: 1.9; 95% CI: 1.8, 2.1`, whereas Table 5 gives 1.97 (1.81, 2.15), which rounds to 2.0 (1.8, 2.2). Third, the Table 4 footnote states `* p < 0.001 for all correlations tested`. At n = 19,582 the coefficients 0.004 (sodium, offspring) and -0.02 (energy, mothers) correspond to derived two-sided p values of about 0.58 and 0.005. The footnote's scope is not stated clearly enough to decide whether those coefficients fall under it, so no check was run on them.

## Limitations & Scope of Verdict

The verdict covers five deterministic checks on the printed tables and text of the JATS record. It does not assess the adjusted model specifications, the covariate selection, the sensitivity analyses described in the Methods, the supplementary appendix tables, or the figures. The underlying Danish National Birth Cohort data are not public, so no recomputation from individual-level data was possible. The discrepancy in the normal-weight highest quartile of Table 6 is recorded as an observation and is not a confirmed finding. The three textual rounding differences and the Table 4 footnote scope question are also outside the counted checks. The REPRODUCED_CLEAN verdict is limited to the printed values that were checked and does not state that the analyses as a whole are correct.
