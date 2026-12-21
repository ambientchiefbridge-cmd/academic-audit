# Audit Report: An Unsupervised Machine Learning Approach to Evaluating the Association of Symptom Clusters With Adverse Outcomes Among Older Adults With Advanced Cancer: A Secondary Analysis of a Randomized Clinical Trial

- Work ID: `clin-pmc10034574`
- Track: `clinical-trials`
- DOI: `10.1001/jamanetworkopen.2023.4198`
- PMCID: `PMC10034574`
- Journal: JAMA Network Open

## Target Work & Canonical Source Anchors

The target is a secondary analysis of the GAP70+ cluster randomized trial of geriatric assessment information for older adults with advanced cancer, published in JAMA Network Open with PMCID PMC10034574 and DOI 10.1001/jamanetworkopen.2023.4198. The canonical source is the JATS XML for PMC10034574, listed in the snapshot with its SHA-256 hash. The analysis sample is 706 participants who completed the Patient-Reported Outcomes version of the CTCAE questionnaire at baseline. The paper groups them into three severity clusters of 310 (low), 295 (moderate), and 101 (high) using k-means on 24 severity items.

Table 1 prints counts and percentages for each cluster, with a p-value for each row. The footnote to Table 1 names analysis of variance for continuous variables and chi-square tests for binary variables. Table 1 also prints the cluster sizes in its header row, which the checks use as row totals.

## Audited Claims & Verbatim Quotes

Six categorical rows of Table 1 were selected for recomputation because each prints every category count for all three clusters and a p-value, so the full contingency table is available from the printed source. The six rows are sex, education, marital status, cancer stage, cancer treatment, and cancer type.

The methods footnote states that chi-square tests were used for binary variables. Five of the six selected rows have more than two categories. The check therefore treats the printed p-values as chi-square tests on the full category table, and this assumption is stated in each check's falsification field. The sex row is the only binary row among the six. The two-category rows and the multi-category rows reproduce with the same statistic, which supports that reading, but the paper does not state the test for multi-category rows explicitly.

The sex row is the clearest case. The printed row reads: "Male 401 (56.8) 190 (61.3) 159 (53.9) 52 (51.5) .09". The cancer treatment row reads: "Single chemotherapy agent 145 (20.5) 68 (21.9) 64 (21.7) 13 (12.9) .045".

## Deterministic Forensic Verification

Rows run: six contingency checks on Table 1, each a full cluster-by-category table. Rows sealed: six. Each sealed check reproduces its printed p-value at the printed precision.

| Check | Table (cluster rows x category columns) | Recomputed chi-square, df | Recomputed p | Printed p |
|---|---|---|---|---|
| chk-1 sex | 3 x 2 | 4.72, 2 | 0.094 | .09 |
| chk-2 education | 3 x 3 | 7.39, 4 | 0.117 | .12 |
| chk-3 marital status | 3 x 3 | 7.03, 4 | 0.134 | .13 |
| chk-4 cancer stage | 3 x 3 | 6.84, 4 | 0.145 | .14 |
| chk-5 cancer treatment | 3 x 4 | 12.91, 6 | 0.0446 | .045 |
| chk-6 cancer type | 3 x 7 | 20.82, 12 | 0.0531 | .05 |

Each category row sums across the three clusters to its printed total (for example 40 + 46 + 23 = 109 for education, and 33 + 33 + 10 = 76 for cancer stage), and each cluster column sums to its printed cluster size (310, 295, and 101). These reconciliations were run as part of each check's construction.

Three binary outcome rows of Table 1 were also recomputed and not sealed. The printed event counts reproduce their percentages: 56 of 310 is 18.1%, 87 of 295 is 29.5%, and 35 of 101 is 34.7% for hospitalization; 117 of 310 is 37.7%, 153 of 295 is 51.9%, and 67 of 101 is 66.3% for death at one year; 185 of 310 is 59.7%, 184 of 295 is 62.4%, and 67 of 101 is 66.3% for grade 3 to 5 toxic effects. The chi-square p-values computed from the cluster sizes and event counts are about 0.0003 for hospitalization (printed below .001), about 6.7 x 10^-7 for death (printed below .001), and about 0.47 for toxic effects (printed .47). These rows were not sealed because the non-event count in each cell is derived by subtraction from the cluster size, and the kernel binds only printed values.

Two rows have denominators that differ from the cluster sizes by one participant, as the Table 1 footnote explains (race and ethnicity, and Karnofsky performance status). Those rows were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Yates continuity correction applies only to two-by-two tables, and no sealed row is two by two, so the correction does not change any sealed value.

Rounding sensitivity: the six sealed checks compare recomputed p-values with printed p-values at the printed precision. Each recomputed value sits at a distance from its nearest rounding boundary. Sex (0.09431) is 0.00069 below the .095 boundary; education (0.11676) is 0.00176 above the .115 boundary; marital status (0.13435) is 0.00065 below the .135 boundary; cancer stage (0.14458) is 0.00042 below the .145 boundary; cancer treatment (0.04456) is 0.00006 above the .0445 boundary, the closest of the six; and cancer type (0.05313) is 0.00187 below the .055 boundary. Every value rounds to its printed figure, but the cancer treatment and cancer stage matches sit within half a thousandth of a boundary, so they depend on the exact test variant. The uncorrected Pearson statistic was used because it reproduces all six printed values.

The counterfactual for the hospitalization text is based on the table value. The text says 59 patients were hospitalized in the low-severity cluster. A count of 59 out of 310 is 19.0%, while the printed 18.1% corresponds to 56. The table count of 56 is the value consistent with the printed percentage.

## Falsification Checks & Alternative Explanations

The main alternative reading is that the paper used a different test for the multi-category rows. The footnote names chi-square tests for binary variables, which covers the sex row directly. The multi-category rows reproduce their printed p-values under the uncorrected Pearson chi-square on the full table, and that agreement is the only evidence for the test used on those rows. The paper does not state the test for multi-category rows explicitly, and that limitation is recorded.

Discrepancies recorded outside the checks list, with reasons:

1. The text reports 59 hospitalized patients in the low-severity cluster. The table prints 56, which matches the printed 18.1% of 310. This is a single text-table mismatch and is not sealed as a check.
2. Table 3 prints a P value of .02 for the moderate-cluster hospitalization risk ratio of 1.61 with a 95% CI of 1.20 to 2.17. Computed on the log scale, the CI gives a standard error of about 0.151, a z of about 3.15, and a two-sided p of about 0.002. The significance decision is unchanged. The model in the paper is a generalized linear mixed model with random practice effects, so the CI-derived p is only an approximation and was not sealed.
3. Table 3 prints the hazard ratio for the moderate cluster as 1.59 (1.25 to 22.03). The estimate and lower bound imply an upper bound near 2.02 on the log scale, so the printed upper bound looks like a single-value mismatch.

The Table 1 p-values for the binary outcome rows could not be checked against the printed p-values as sealed contingency checks, for the reason given above.

## Limitations & Scope of Verdict

The verdict covers six Table 1 contingency checks on category counts that are fully printed. It does not cover the Table 3 risk ratios and hazard ratios, the Kaplan-Meier analysis, the k-means clustering, or the adjusted models, because those require participant-level data or the fitted model. The binary outcome rows were recomputed for transparency but not sealed. Supplement 1 (the trial protocol) was not used for any number. No figure image was used. Each number in this report is either printed in the source, derived from printed counts by subtraction or summation as stated, or computed as described above.
