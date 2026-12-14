# Audit Report: Gut microbiome pattern reflects healthy ageing and predicts survival in humans.

- Work ID: `nutr-pmc8169080`
- Track: `nutrition-epi`
- DOI: `10.1038/s42255-021-00348-0`
- PMCID: `PMC8169080`
- Journal: Nature metabolism

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC8169080, retrieved from the NCBI efetch endpoint and recorded in the source snapshot (`pmc_pmc8169080`, SHA-256 `d336d66be97e51840917007667356d9104137632fc765f69a388deb132b73d05`). Precheck found two tables, thirteen figure images, no supplement files, and no clinical trial identifiers.

The study analyzes gut microbiome measures across three populations. The Arivale cohort (ages 18 to 87) is split into Group A (N=2539) and Group B (N=1114) by stool-sample vendor. The MrOS cohort (ages 78 to 98) is split into a discovery set (N=599) and a validation set (N=308, after 12 of 320 validation samples were excluded for low read depth). An external American Gut Project dataset (N=4575) is used as a further comparison. The printed population sizes sum to 9135 participants, which is consistent with the paper's description of "over 9000" individuals. These sums are derived from the printed numbers.

The statistics that can be recomputed from the printed text and tables are the Spearman and Pearson correlations reported for the healthy, highly medicated MrOS subgroup, and the hazard ratios with 95% confidence intervals in Table 2 for mortality. Table 2 reports 706 community-dwelling MrOS participants and 256 participants aged 85 and older. Table 1 defines the health stratifications and contains no recomputable statistics.

## Audited Claims & Verbatim Quotes

The results text for the healthy, highly medicated MrOS subgroup states: "still significant in healthy, highly medicated individuals (Pearson's r=0.26, P-Value =0.047, Spearman Rho =0.27, P-Value =0.01, n=81)." This sentence is the source for check chk-1.

The Table 2 caption states: "Associations between gut microbiome measures and mortality in the MrOS cohort." The table reports unadjusted, age, clinical site and batch adjusted, and multivariable adjusted hazard ratios for relative Bacteroides abundance and for genus-level and ASV-level Bray-Curtis and weighted UniFrac uniqueness. The footnote states that the reported hazard ratios and confidence intervals "have not been corrected for multiple hypothesis testing." Checks chk-2 through chk-10 take their hazard ratio and interval values from this table.

The model description in the Table 2 caption reads: "from Cox Proportional Hazard Regression models evaluating mortality risk." The methods section states: "Depending on the statistical approach, analysis was conducted using either R (v 3.6) or Python (v 3.7)." Checks chk-2 through chk-10 cite the Table 2 model description as their methods quote, and chk-1 cites the methods sentence.

## Deterministic Forensic Verification

Ten checks were run, and each is listed in `proof.json` with its exact parameters. Printed values come from the paper. Derived values were computed by the kernels in `tools/forensics`.

Check chk-1 (`nhst`, test type r) takes the printed Spearman rho of 0.27 with n=81, so df=79, and the printed P of 0.01. The derived two-sided p from the r-to-t transform is 0.0148, which rounds to the printed 0.01. The result is REPRODUCED_CLEAN. This check applies the Pearson-type transform to a rank correlation, so it reproduces the printed p only under that approximation. It does not confirm that an exact Spearman test was used.

Checks chk-2 through chk-10 (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`) test whether each printed hazard ratio equals the geometric midpoint of its printed confidence interval, which is the log-scale midpoint for a ratio estimate. The derived midpoints are:

| Check | Table 2 model | Printed HR | Printed 95% CI | Derived log-scale midpoint |
|---|---|---|---|---|
| chk-2 | Bacteroides, all, unadjusted | 1.21 | 0.95 to 1.54 | 1.2095 |
| chk-3 | Bacteroides, all, age/site/batch | 1.31 | 1.02 to 1.68 | 1.3090 |
| chk-4 | Bacteroides, all, multivariable | 1.28 | 1.00 to 1.65 | 1.2845 |
| chk-5 | Bacteroides, 85+, unadjusted | 1.74 | 1.27 to 2.37 | 1.7349 |
| chk-6 | Bacteroides, 85+, age/site/batch | 1.89 | 1.36 to 2.63 | 1.8912 |
| chk-7 | Bacteroides, 85+, multivariable | 1.91 | 1.38 to 2.66 | 1.9159 |
| chk-8 | Bray-Curtis uniqueness, 85+, unadjusted | 0.76 | 0.54 to 1.07 | 0.7601 |
| chk-9 | Bray-Curtis uniqueness, 85+, age/site/batch | 0.70 | 0.49 to 0.99 | 0.6965 |
| chk-10 | Bray-Curtis uniqueness, 85+, multivariable | 0.70 | 0.50 to 0.99 | 0.7036 |

Every row in this set has an asymmetry z-score of 0.0291 or less, and the kernel flags a row only when its intervals fail to overlap and the z-score is at least 0.35. No row was flagged, so all nine checks are REPRODUCED_CLEAN. Two rows differ from the printed hazard ratio by slightly more than half a unit in the second decimal (chk-5 by 0.0001 and chk-7 by 0.0059). Each printed interval bound is itself rounded to two decimals, so the derived midpoint carries roughly 0.005 of uncertainty. Across that range, each of these two midpoints overlaps the printed hazard ratio, and the rows are treated as consistent.

Of the nine intervals, six exclude 1.0 (chk-3, chk-5, chk-6, chk-7, chk-9, and chk-10). Intervals for chk-2 and chk-8 include 1.0, and the lower bound of chk-4 is printed as 1.00. The bold and red significance formatting does not survive the text extraction, so it was not checked. No values were read off any figure image. Every value in this section is printed in the paper or derived from printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding is asserted in this report, so no counterfactual value is proposed for a defect. The sensitivity analysis instead shows how far each printed value sits from its rounding bound.

For chk-5, the printed interval (1.27, 2.37) gives a midpoint of 1.7349. Rounding each bound by plus or minus 0.005 gives a range of 1.7297 to 1.7402, which contains the printed 1.74. For chk-7, the printed interval (1.38, 2.66) gives a midpoint of 1.9159. Rounding each bound by plus or minus 0.005 gives a range of 1.9107 to 1.9212, which overlaps the printed interval 1.905 to 1.915. The printed 1.91 sits inside that envelope but just outside the midpoint's own half-unit bound, so this row is recorded at the edge of the rounding tolerance.

For chk-1, the printed rho of 0.27 gives a derived p of 0.0148. Across rho values from 0.265 to 0.275, the derived p ranges from 0.0130 to 0.0168. The printed 0.01 is reproduced at the nominal rho, and the upper end of the range would round to 0.02. The printed p of 0.047 for the Pearson correlation of 0.26 is not reproduced under the same rounding (see the falsification section).

## Falsification Checks & Alternative Explanations

The checks in this report were chosen to test whether the printed statistics agree with one another. They do not test whether the models were appropriate for the data. Three alternative explanations were considered for each discrepancy.

The Pearson correlation for the healthy, highly medicated subgroup is printed as r=0.26 with P=0.047 and n=81. The derived two-sided p is 0.0191. Across the rounding range of r from 0.255 to 0.265, the derived p ranges from 0.0168 to 0.0216, and the printed 0.047 lies outside that range. A printed p of 0.047 at n=81 would require r of about 0.221. The printed p would also be reproduced at n of about 59 (the derived p is 0.0508 at n=57 and 0.0487 at n=58). Neither difference changes the significance decision, since both values fall below 0.05. This is recorded as a discrepancy and is not counted as a finding. The paper does not state which test variant or sample size produced the printed p.

The less-healthy correlations do not show a mismatch within rounding. For the Pearson r of -0.05 with n=223 and printed P=0.50, the derived p is 0.458 at the nominal r. Across the rounding range of r from -0.055 to -0.045, the derived p ranges from 0.414 to 0.504, which contains the printed value. For the Spearman rho of 0.02 with n=223 and printed P=0.76, the derived p is 0.766, and across rho from 0.015 to 0.025 it ranges from 0.710 to 0.824, which also contains the printed value.

The Results text also reports a Spearman rho of 0.11 with P=0.0097 for genus-level Bray-Curtis uniqueness and age in the MrOS cohort. No sample size is printed for that statistic, so it cannot be recomputed. It is recorded here as unverified.

The Table 2 sample size of 706 is not derived in the text. The discovery and validation sets sum to 907, and the community-dwelling subset is not defined by a printed count, so the figure was not reconciled. No whole-row duplication was found in Table 2, so no cloned-tuple finding was considered.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers ten checks: one rank-correlation p-value and nine hazard ratio midpoints from Table 2. It states that these printed values agree with one another on their own terms. It does not state that the underlying data or the Cox models were re-run, and no such re-run was performed.

The deposited code and data are listed in the precheck output as two GitHub repositories (PriceLab/AgingMicrobiome and gibbons-lab/mbtools). They were not retrieved, so no code-to-paper or data-to-paper comparison was made. Precheck extracted 60 reference DOIs but recorded an HTTP 429 error during the citation lookup, so none of them were checked for retraction. The Arivale OLS regressions, the metabolite regressions, and the figure-level p-values were not recomputed.

Any value quoted in this report that is not in a table or the results text is a derived value, and the method that produced it is stated where it appears. The discrepancy for the healthy-subgroup Pearson p is recorded in this report and was not counted as a finding. The scope of this verdict is limited to the printed numbers listed above.
