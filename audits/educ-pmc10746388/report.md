# Audit Report: Structure and factorial invariance of a brief version of the Eating Attitudes Test in Peruvian university students

- Work ID: `educ-pmc10746388`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2023.1238211`
- PMCID: `PMC10746388`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC10746388, retrieved from the NCBI E-utilities endpoint and pinned by SHA-256 in `source_snapshot.json` (`980b80f86db85c9fa58f40be17dd2c690aa18c8e45f06bc81f8faa9265b04e9d`). The study is a cross-sectional psychometric analysis of an 8-item Eating Attitudes Test (EAT-8) in 610 students from Metropolitan Lima (61.5% female, aged 19 to 31 years). It reports a single-factor confirmatory factor analysis (CFA), internal-consistency reliability, a gender and age multigroup invariance analysis, a network analysis and Bayesian Mann-Whitney comparisons. The printed material is three tables (Table 1 item descriptives, Table 2 loadings, Table 3 invariance fit indices) and the Results text. Figures 1 and 2 are network plots. No supplementary file was listed in the source record, and the raw data are described as available on request, so they were not retrieved.

## Audited Claims & Verbatim Quotes

1. Age groups (Participants): "Age was grouped as follows: 19-24 years (48.6%) and 25 to 31 years (51.5%)." The 48.6% does not reproduce on the stated N of 610 (see the deterministic section).
2. Scalar invariance, gender (Results): "scalar invariance (ΔCFI = 0.004, ΔRMSEA = 0.002, and ΔSRMR = 0.000)". Table 3 prints 0.006 for the gender scalar delta-CFI.
3. Item means (Results): "items 3 ( M = 1.184 and SD = 0.948) and 5 ( M = 1.174 and SD = 0.880)". Table 1 prints 1.131 and 0.876 for item 5, and 1.174 and 0.880 for item 6.
4. Item-test correlation (Results): "The item - test correlation was 0.446-0.638". Table 1 prints 0.375 (item 7) and 0.343 (item 8).
5. Normality (Results): skewness and kurtosis "within the criteria of +1.5 to -1.5". Table 1 prints a kurtosis of 1.525 for item 2.
6. Reliability (Results): alpha 0.833 and omega 0.838.
7. Invariance conclusions (Results): scalar and residual steps pass the paper's criteria for both gender and age.

## Deterministic Forensic Verification

Rows run, passed and sealed are counted from the final `proof.json` after the last seal. Kernel rows run: 4. Passed: 0. Sealed: 4. All four were sealed as discrepancies: one `grim` check on the 48.6% age percentage, and three `claim_consistency` (matched) checks comparing a text value with a table value. Every sealed check is a FINDING_CONFIRMED item, and the overall verdict is FINDING_CONFIRMED.

Passing rows were checked by hand, not sealed, because no kernel mode applies to them. The EAT-8 total mean of 6.822 equals the sum of the eight item means in Table 1 (derived). The 18 delta values in Table 3 (CFI, RMSEA and SRMR differences between consecutive models, for gender and for age) each reproduce from the printed fit indices at three decimals (derived, 18 of 18). The gender sample sizes by career, 430 + 61 + 63 + 56, sum to the 610 participants (derived). The 51.5% and 61.5% age and sex percentages equal 314/610 and 375/610 (derived). The Table 2 loading range (0.384 to 0.779) matches the text. Cronbach's alpha, recomputed from the printed item SDs and total SD, is 0.8334 (derived), which rounds to 0.833. McDonald's omega, recomputed from the eight Table 2 loadings with a single-factor formula, is 0.8376 (derived), which rounds to 0.838. Both reliability results assume a one-factor model with standardized loadings. The Bayes factors are consistent with their reciprocals under rounding: 1/0.101 lies between 9.852 and 9.950 and contains the printed 9.934, and 1/0.275 lies between 3.6298 and 3.6430 and contains the printed 3.643 (derived).

The sealed discrepancies are:

- `chk-grim-48-6pct-age-19-24`: printed 48.6% of N = 610 gives 296 = 48.52% or 297 = 48.69%. Neither rounds to 48.6 (derived). Printed 51.5% is 314/610 (derived), and 610 - 314 = 296 gives 48.5%. No denominator from 1 to 610 reproduces both age percentages at one decimal while summing to the denominator (derived, exhaustive search).
- `chk-claim-scalar-dcfi-gender`: text 0.004 against table 0.006, a difference of 0.002 against a tolerance of 0.001 at three decimals (derived).
- `chk-claim-item5-mean`: text 1.174 against table 1.131 for item 5, a difference of 0.043 (derived). The text values equal the Item 6 row exactly.
- `chk-claim-item-test-lower-bound`: text lower bound 0.446 against the table minimum 0.343 (item 8), a difference of 0.103 (derived). Item 7 (0.375) is also below 0.446.

Items not sealed, with reasons:

- Table 1 item 2 kurtosis is 1.525, outside the stated +1.5 to -1.5 range. The stated range is a threshold and no kernel mode compares a threshold with a table value, so this is reported here with its printed values and not sealed.
- The text label "residual invariance (CFI = 0.000 ...)" presumably means the delta-CFI, which Table 3 prints as 0.000. This is a labelling difference with no numeric effect and is not sealed.
- The single-factor CFA fit in the text (X2/df = 3.23, CFI = 0.984, TLI = 0.977, RMSEA = 0.061, SRMR = 0.049) appears in no table, so it cannot be recomputed.
- The network edge and centrality values appear only in the text and Figures 1 and 2. The figure images were not read.
- Table 2 gives p < 0.001 without a z value or standard error, so no p value can be recomputed from the printed loadings.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the age percentage, the only denominator that fits the paper's other printed percentages is 610. A value of 296 in the 19-24 group would give 48.5%, which with 51.5% sums to 100.0 (derived). The printed 48.6 therefore differs from 48.5 in the last digit. No rounding convention makes 296/610 equal 48.6, since 48.52 would have to round up by 0.08 points. If the 19-24 count were 297, the group would be 48.7%, and the two printed percentages would sum to 100.2 (derived). No count of 296 or 297 gives 48.6 exactly, so the printed percentage cannot be produced from the stated sample.

For the scalar delta-CFI, the table value 0.006 is the difference of the printed metric CFI (0.991) and scalar CFI (0.985) (derived). Reproducing the text's 0.004 would need a scalar CFI of 0.987. Under either printed value the change is below the paper's 0.01 threshold, so the invariance decision is the same.

For the item 5 mean, the text value 1.174 equals the printed Item 6 mean exactly (derived). Under a row-label shift in Table 1, the text would describe item 6, and the paper's statement that items 3 and 5 have the highest means would then need item 6 in place of item 5 (the printed means are 1.184, 1.174 and 1.131 for items 3, 6 and 5). The printed SD of 0.880 in the text also equals the Item 6 row.

For the item-test range, the stated lower bound 0.446 equals the item 1 value (derived). With items 7 and 8 included, the lower bound is 0.343, which is still above the paper's stated minimum of 0.30. The claim that all items meet the threshold therefore holds.

## Falsification Checks & Alternative Explanations

For the age percentage, the benign alternatives tested were: other denominators, the rounding and truncation conventions, and a missing-age exclusion. The exhaustive search found no denominator from 1 to 610 at which both 48.6% and 51.5% reproduce and sum to the denominator (derived). A missing-age exclusion is not reported, and the paper describes the ten removed candidates as removed before the 610 analysed, so that alternative was not supported by the text. The check stands.

For the scalar delta-CFI, the other printed contrasts were tested: configural to metric gives 0.003, scalar to residual gives 0.000, and the age contrasts give 0.003, 0.006 and 0.006 (all derived). None gives 0.004. The check stands.

For the item 5 mean, the alternative that the text uses a different numbering of items was considered. The paper does not state which numbering is correct. Either way the printed text value does not equal the Item 5 row. The printed SD gap (0.880 against 0.876) is within tolerance, and only the mean is sealed. The check stands.

For the item-test range, the alternative that items 7 and 8 were excluded from the range was considered. The sentence describes the range without exclusion, and the printed maximum (0.638, item 5) matches the full set. The check stands.

The discrepancies do not change the paper's stated conclusions: the invariance decisions under the paper's 0.01 and 0.015 thresholds, the reliability values (both reproduce) and the unidimensional model. The headline impact of each sealed check is recorded as does_not_affect_headline.

## Limitations & Scope of Verdict

The verdict covers only the printed text and tables of the cached JATS XML record. Figure images were not read, supplementary material was not retrieved, and the raw data were not retrieved. Recomputed reliability coefficients depend on the assumption that the printed loadings and SDs are standardized and describe the same sample. The chi-square for the single-factor CFA is not printed, so the fit indices of that model were not recomputed. The Bayes factors were checked only for consistency with their reciprocals under rounding; the effect sizes and intervals were not recomputed. Statements about the reference studies (for example the EAT-8 validation of Richter et al. and the Asl et al. study) were not checked against those sources. The verdict states what the printed numbers show and does not assess the study design, the sampling method or the validity of the instrument.
