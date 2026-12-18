# Audit Report: The impact of badminton participation on attention control in college students: the mediating role of flow experience

- Work ID: `educ-pmc12823905`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1738888`
- PMCID: `PMC12823905`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc12823905` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12823905&retmode=xml` (SHA-256: `5cd39e9ee1f8ccacee2a04f760b007994ffbec25f230130cd8c177557ea819c5`)

The target is a 2025 Frontiers in Psychology cross-sectional survey of 762 college students in China who play badminton. It tests whether sport participation predicts attention control and whether three flow-experience dimensions (perceived control, perceived enjoyment, mental concentration) mediate that link, using structural equation modelling with a 5,000-resample bootstrap. The canonical source is the PMC JATS full text listed above, cached locally. The JATS prints six tables and two figures. The sample size of 762 is printed in the Results and in Table 1. The 900 questionnaires distributed is printed in the Methods. Figure 1 and Figure 2 were not used for any count. The JATS lists no supplementary files, and none were cached.

## Audited Claims & Verbatim Quotes

Table 1 reports the gender, academic-year and major counts for the N = 762 sample. The verbatim table anchor used for the gender rows reads: "Table 1 Demographic characteristics of the sample ( N = 762). Variable Category Frequency Percentage (%) Gender Male 400 52.49% Female 362 47.51%". The anchor for the academic-year rows reads: "Academic year Freshman 168 22.05% Sophomore 296 38.85% Junior 149 19.55% Senior 149 19.55%". The anchor for the major rows reads: "Major Sports-related 370 48.56% Non-sports-related 392 51.44%". The sample-size sentence used as the methods anchor reads: "A total of 762 valid responses were obtained."

The Results sentence on sample composition reads: "Among the respondents, 400 (52.49%) were male and 362 (47.51%) were female". The Table 6 indirect effects that the abstract reports as shares of the total effect are not sealed checks. Their verbatim anchors were located but the mediation estimates are not recomputable from printed values, as explained below.

## Deterministic Forensic Verification

Precheck ran on the cached source and reported six tables and two figures. Its statistical-test scan covered zero tests, its reference lookup recorded no retracted references, and it found no correlation-matrix or figure-clone flags. Rows run: 3. Rows sealed: 3. Each row is a contingency check on a one-row partition from Table 1, using the printed sample total of 762 as the row total and the printed percentages as the reported comparator. The kernel reproduced every printed percentage at its printed decimal precision with no anomalies: gender 52.49 and 47.51; academic year 22.05, 38.85, 19.55 and 19.55; major 48.56 and 51.44. Each printed percentage equals the printed count divided by 762, which is a derived value. Derived partition sums are 400 + 362 = 762, 168 + 296 + 149 + 149 = 762, and 370 + 392 = 762. Each printed percentage row sums to 100.00 within rounding.

Sibling variables: Table 1 contains three partitions (gender, academic year, major). All three were run, and none failed. The Table 1 rows are the only printed frequency counts in the paper.

Arithmetic reproduced by hand but not sealed as kernel checks, because no kernel mode applies to them:

1. Table 6 ratios. Derived ratios are 0.39 / 0.69 = 56.52%, 0.12 / 0.69 = 17.39%, 0.08 / 0.69 = 11.59%, and 0.10 / 0.69 = 14.49%. These match the printed ratios. The four printed ratios sum to 99.99 at two decimals, against 100% printed, a gap inside rounding of four values. The indirect effects sum to 0.30 and the direct plus indirect effects sum to 0.69, which matches the printed total effect.

2. Path products from the SEM. The derived products of the standardized paths are 0.68 x 0.18 = 0.1224 for perceived control, 0.61 x 0.13 = 0.0793 for perceived enjoyment, and 0.66 x 0.15 = 0.0990 for mental concentration. Each matches the printed Table 6 indirect effect (0.12, 0.08, 0.10) within the rounding of the path values.

3. CFA RMSEA values. Derived RMSEA = sqrt((chi2/df - 1)/(N - 1)) with N = 762 gives 0.1124, 0.1092, 0.0973, 0.0668, 0.0211 for the one- to five-factor models, and 0.0533 for the SEM. These match the printed 0.112, 0.109, 0.097, 0.067, 0.021 and 0.053.

4. Table 5 model summary. Derived R-squared from each printed F, with k predictors and N - k - 1 degrees of freedom, gives 0.0178, 0.1716 and 0.3248 for Models 1 to 3, matching the printed 0.02, 0.17 and 0.32. The derived changes in R-squared are 0.1538 and 0.1532, matching the printed 0.15 for both.

5. Table 4 diagonal. Derived square roots of the Table 2 AVE values are 0.748 (sport participation), 0.748 (perceived control), 0.781 (perceived enjoyment), 0.812 (mental concentration) and 0.728 (attentional control). These match the printed diagonal values 0.75, 0.75, 0.78, 0.81 and 0.73. The Results statement that each square root exceeds the corresponding inter-construct correlations also holds for every printed correlation.

6. Sample arithmetic. The response rate is 762 / 900 = 84.67%, matching the printed rate. The 50-item scale at 10 to 15 respondents per item gives 500 to 750, matching the printed range.

Discrepancies observed and not sealed as checks:

1. Table 6 bootstrap intervals are asymmetric about the printed estimates. The direct effect of 0.39 has interval (0.19, 0.71), midpoint 0.45. The indirect effect through perceived control of 0.12 has interval (0.10, 0.22), midpoint 0.16. These are consistent with the stated bias-corrected percentile bootstrap, which does not produce symmetric intervals, so they are recorded here and not treated as a defect.

2. The SEM paragraph states the direct effect as p < 0.01, while Table 6 reports p < 0.001 for the same path. Both statements are true at their stated thresholds, so this is a difference in reporting precision only.

3. The Table 2 composite reliability for sport participation (0.79) is lower than its Cronbach alpha (0.92). The two statistics are computed differently, and no item loadings are printed to recompute the composite reliability, so this was not tested.

Figure 1 and Figure 2 are not used for any value in this report.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual mechanism in this bundle is limited to the partition and percentage arithmetic. Each Table 1 partition sums to the printed sample total of 762. Changing one count by one unit would break the row-total check for that partition, since the total is fixed at 762. At N = 762 a one-unit change in a count moves its percentage by about 0.13 points, which is larger than the two-decimal rounding bound of 0.005. For the gender row, the percentage 52.49 would reproduce only for the count 400, since 401 gives 52.62 and 399 gives 52.36 (derived). The kernel flags a row only when derived and printed values differ beyond rounding, so the printed counts are the only values that reproduce the printed percentages.

For the mediation estimates, the sensitivity question concerns the interval width. The total-effect interval (0.60, 0.79) has a bootstrap standard error of 0.05 printed in Table 6. Those values are printed, and no re-estimation with raw data was possible, so the mediation estimates were not varied in this bundle.

## Falsification Checks & Alternative Explanations

Benign alternative for the Table 1 percentages: rounding of an exact percentage with a different denominator. The kernel tested each printed percentage against the printed sample total of 762. Each one reproduced at its printed decimal precision, so no alternative denominator is needed to pass.

Benign alternative for the Table 1 partitions: a missing category excluded from the total. The printed categories are exhaustive within each variable and each sums to 762, so no omitted category is implied.

Benign alternative for the Table 6 ratios: ratios computed on unrounded indirect effects. The four printed ratios differ from 100 in total by 0.01, which is inside the rounding of four two-decimal values, so this alternative is not needed.

Benign alternative for the Table 6 interval asymmetry: the percentile bootstrap. This is the method the paper states, so the asymmetry is expected and is not treated as a defect.

Alternative for the mediation claim itself: the cross-sectional, self-report design cannot establish the direction of the paths. The paper acknowledges this limitation in its discussion. This report does not test causal direction, which cannot be checked from printed values.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the basis of three substantive contingency checks on the Table 1 sample composition. It covers the gender, academic-year and major partitions and the printed percentages. It does not cover the structural equation estimates, the bootstrap intervals, the regression results in Table 5, or the factor-loading and reliability statistics in Table 2, because the covariance matrix, raw data and item-level loadings are not printed. The derived arithmetic in the deterministic section was checked by hand and is reported as consistent, but it is not a sealed kernel check and does not add to the verdict count. No supplementary material was available. The report makes no statement about the intent of the authors or the reasons for any printed value.
