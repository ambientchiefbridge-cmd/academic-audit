# Audit Report: Development and validation of an interpretable deep learning framework for Alzheimer's disease classification.

- Work ID: `ml-pmc7296847`
- Track: `ml-compbio`
- DOI: `10.1093/brain/awaa137`
- PMCID: `PMC7296847`
- Journal: Brain (2020)

## Target Work & Canonical Source Anchors

- `pmc_pmc7296847` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7296847&retmode=xml` (cached JATS full text; the abstract, Materials and methods, Table 1 and Table 2 were read from this source).

The paper develops a deep learning framework for classifying Alzheimer's disease against normal cognition. It trains on ADNI (n = 417 in the abstract and Methods) and reports validation on AIBL (n = 382), the Framingham Heart Study (n = 102) and the National Alzheimer's Coordinating Center (NACC). The abstract gives NACC as n = 582; the Methods give 565. Table 1 reports the study population for each dataset, with median and range for age, education and MMSE, and counts with percentages for sex and APOE4. Table 2 reports accuracy, sensitivity, specificity, F1-score and MCC as means and standard deviations over five model runs. The supplementary figures and tables were not retrieved, so no statement here relies on them.

The verdict is limited to the arithmetic and numerical statements that appear in the main text and in the two printed tables.

## Audited Claims & Verbatim Quotes

The audited claims are the sex and APOE4 percentages in Table 1, the NACC sample size in the Abstract and in Materials and methods, and the p-values attached to those rows. The Table 1 sex row reads "Gender, male (%) 119 (51.96) 101 (53.72) 0.7677 144 (45.00) 24 (38.71) 0.40 37 (50.68) 12 (41.38) 0.51 126 (35.39) 95 (45.45)". The APOE4 row reads "APOE4, positive (%) 61 (26.65) 124 (65.97) <0.0001 11 (3.44) 12 (19.35) <0.0001 13 (17.81) 11 d (40.74) 0.035 102 (28.65) 112 (53.59) <0.0001". The Abstract reads "National Alzheimer's Coordinating Center (NACC) ( n = 582)", and the Methods read "565 individuals from the NACC cohort". Table 1 column headers give the group sizes: ADNI normal cognition 229 and Alzheimer's disease 188, AIBL 320 and 62, FHS 73 and 29, NACC 356 and 209. Footnote d reads "APOE4 (genetic) information not available for some subjects in the study cohort." and is attached to the FHS Alzheimer's disease APOE4 cell only.

The Abstract's cohort sizes for ADNI (417), AIBL (382) and FHS (102) match the Methods and the Table 1 group sums (229 + 188, 320 + 62, 73 + 29). Those three agreements were checked by arithmetic and are not counted as sealed checks.

## Deterministic Forensic Verification

Sixteen Table 1 percentages were recomputed from their own printed count and printed group size (eight sex cells, eight APOE4 cells). Twelve reproduce at the printed two decimals from a printed denominator. One, the FHS Alzheimer's disease APOE4 cell, reproduces only with a denominator that is not printed. Three do not:

- ADNI normal cognition, sex: 119 / 229 = 51.965066 %, which rounds to 51.97 %, not the printed 51.96 %.
- ADNI normal cognition, APOE4: 61 / 229 = 26.637555 %, which rounds to 26.64 %, not the printed 26.65 %.
- ADNI Alzheimer's disease, APOE4: 124 / 188 = 65.957447 %, which rounds to 65.96 %, not the printed 65.97 %.

The FHS Alzheimer's disease APOE4 cell is printed as "11 d (40.74)". The only integer denominator for which 11/n rounds to 40.74 is 27, and footnote d describes missing APOE4 data, but 27 is not printed anywhere in the source. A check needs every number bound to a printed token, so this cell is not sealed and is listed as inconclusive.

Six contingency and claim-consistency checks were sealed. Two are REPRODUCED_CLEAN: seven sex cells (table counts 101, 144, 24, 37, 12, 126, 95) and five APOE4 cells (11, 12, 13, 102, 112). Three are percentage misses: the ADNI sex cell, and the two ADNI APOE4 cells. One is a claim-consistency mismatch: Abstract n = 582 for NACC against Methods n = 565. The Table 1 NACC group sizes sum to 565 (356 + 209), so the Methods figure agrees with the table and the Abstract figure does not. The gap is 17 individuals, which is 2.92 % of 582 (17/582 = 0.029209).

Values in this section are of three kinds. Printed values are the counts, group sizes, percentages and abstract numbers in the source. Derived values are the recomputed percentages, the NACC sum (565), the gap (17) and the implied counts. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each percentage miss, the counterfactual test was whether any benign denominator reproduces the printed value. For the ADNI sex cell, the printed 51.96 % implies a count of 118.99 at n = 229. No integer denominator near 229 gives 51.96 from count 119 (119/228 = 52.19 %, 119/230 = 51.74 %). For the ADNI APOE4 normal cognition cell, the printed 26.65 % implies 61.03 at n = 229; from count 61 no integer denominator gives 26.65 % (61/228 = 26.75 %, 61/230 = 26.52 %). For the ADNI Alzheimer's disease APOE4 cell, the printed 65.97 % implies 124.02 at n = 188; from count 124 no integer denominator gives 65.97 % (124/187 = 66.31 %, 124/189 = 65.61 %). In all three cases the printed value sits within about 0.013 percentage points of the exact value, and no benign denominator closes the gap.

Each miss is a single-cell rounding-scale discrepancy: 0.0051, 0.0124 and 0.0126 percentage points. The kernel's half-unit at two decimals is 0.005. The sex cell lies just above that tolerance (its exact value 51.965066 is within 0.000066 of the rounding boundary 51.965), so it is reported as a near-threshold miss rather than as a clear one.

The NACC sample-size gap is 17 individuals. If the Abstract figure (582) were correct and the Table 1 group sizes were incomplete, the missing 17 individuals would have to be absent from the printed group sizes; the paper does not state this. If the Methods figure (565) were correct, the Abstract figure is the outlier. The effect on the reported NACC AUC (0.954) depends on which sample it was computed on, and the paper does not state this.

## Falsification Checks & Alternative Explanations

Missing data. Footnote d states that APOE4 information is missing for some subjects, but gives no count and attaches only to the FHS Alzheimer's disease cell. If APOE4 were missing for some ADNI subjects, the ADNI APOE4 denominators would be smaller than 229 and 188. No integer denominator below 229 or 188 reproduces the printed ADNI APOE4 values, so footnote d does not account for those two misses. No footnote addresses the ADNI sex cell, which is a complete count in a column whose n is printed.

P-values. The Methods state that a two-sample t-test and a chi-square test were used for continuous and categorical variables. The continuity correction is not stated. For the sex row, Pearson chi-square gives p = 0.7204 (ADNI), 0.3611 (AIBL), 0.3961 (FHS) and 0.0180 (NACC), and Yates-corrected chi-square gives 0.7954, 0.4392, 0.5294 and 0.0228. Fisher's exact test gives 0.7677, 0.4031, 0.5105 and 0.0203, which match the printed values 0.7677, 0.40, 0.51 and 0.0203. The printed p-values therefore reproduce under Fisher's exact test, which the Methods do not name. For the APOE4 row, the printed values for ADNI, AIBL and NACC (all below 0.0001) are consistent with every variant. The FHS APOE4 value (printed 0.035) does not match Pearson (0.0171), Yates-corrected (0.0340, closest, still 0.001 away from the printed value, twice the 0.0005 half-unit) or Fisher (0.0325). Because the test is not fully specified, these p-values are not sealed as findings. They are listed as inconclusive in the inventory, and the Fisher agreement is noted here so that a reviewer can check the test used.

Performance numbers. The Table 2 values are means over five runs. Per-run counts and test-set sizes are not printed, so the accuracy, sensitivity and specificity values cannot be reconciled with integer counts. For example, the AIBL MRI sensitivity 0.594 is not k/62 for any integer k, which is consistent with a mean over runs. The AUC values in the Abstract (0.996, 0.974, 0.876, 0.954) are not printed in either table and were not recomputed.

Other rows. The median and range rows in Table 1 contain no counts, and their p-values come from t-tests on the individual values, which are not printed. These rows were not checked.

Leads. The automated lead screen returned no count or percentage leads, no estimate versus interval leads, and no retraction or prior-scrutiny flags for this paper. Those results were not relied on in place of the row-by-row checks above.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED, with headline impact marked unclear. It rests on three percentage misses in Table 1 and one sample-size mismatch between the Abstract and the Methods and Table 1. The percentage misses are small, sit at the rounding scale, and do not affect the classification results reported in Table 2. The sample-size mismatch is a 17-individual difference in one validation cohort, and the paper does not say which NACC sample its AUC was computed on, so its effect on the headline value is unclear.

Of the sixteen Table 1 percentage cells, twelve were checked as reproducing, one was left unsealed because its denominator is not printed, and three were checked as missing. Six checks were sealed in total: two clean and four findings. Five groups of values were not sealed: the FHS Alzheimer's disease APOE4 cell (denominator not printed), the p-value rows (inconclusive, test variant not stated), the Table 2 means over runs (no integer counts), the Table 1 median and range rows (no counts), and the abstract's AUC values (not printed in any table).

The audit did not retrieve the supplementary figures or tables, the NACC or ADNI source data, or the classifier code. No claim about the model's performance beyond the printed numbers is made here, and no conclusion is drawn about how the analysed samples were selected. The findings concern printed values only.
