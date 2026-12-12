# Audit Report: Sex Disparities in the Use and Outcomes of Temporary Mechanical Circulatory Support for Acute Myocardial Infarction-Cardiogenic Shock.

- Work ID: `nutr-pmc7710954`
- Track: `nutrition-epi`
- DOI: `10.1016/j.cjco.2020.06.001`
- PMCID: `PMC7710954`
- Journal: CJC open

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of acute myocardial infarction admissions complicated by cardiogenic shock that received temporary mechanical circulatory support (MCS). It uses the National Inpatient Sample (NIS) for 2005 to 2016, as the methods state, and reports outcomes stratified by sex. The article is titled "Sex Disparities in the Use and Outcomes of Temporary Mechanical Circulatory Support for Acute Myocardial Infarction-Cardiogenic Shock". Printed subgroup denominators are N = 118,557 for men and N = 54,916 for women, which sum to N = 173,473.

The canonical source is the PMC JATS XML record listed below, with its SHA-256 digest taken from the snapshot file. The cached full text contains four tables. Precheck counted four figures and one supplement file. The figure images were not read, and no value in this audit comes from a figure. The supplement file was not opened. Precheck found no retracted references and no linked code repositories.

- Source `pmc_pmc7710954` (jats_xml): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7710954&retmode=xml, SHA-256 `4dbcdbb27320008691528399bee512824291f56fd84fb3dcfda695887dc4ca48`

## Audited Claims & Verbatim Quotes

The audit covers the in-hospital mortality row of Table 4 and the Table 3 summary values, the age rows of Table 2, and the sentence in the results that reports unadjusted mortality and an unadjusted odds ratio. The results sentence is quoted from the article as: "All-cause in-hospital mortality was higher in women compared with men (34.3% vs 29.3%; unadjusted OR: 1.26 [95% CI: 1.24-1.29]; P < 0.001)". The methods sentence used as the methods quote for every check is: "survey procedures using discharge weights provided with the HCUP-NIS database were used to generate national estimates". Source locators for each quote are recorded in `proof.json`.

## Deterministic Forensic Verification

Five checks were run. Four used the `table_ratio_and_subgroup` kernel in `subgroup_weighted_mean_conservation` mode, and one used the same kernel in `log_ratio_ci_midpoint` mode. All five returned REPRODUCED_CLEAN with no anomalies. The values below are printed unless marked as derived. Weighted means and rounding ranges are derived by the audit from printed subgroup values and printed subgroup denominators.

- Men in-hospital mortality (Table 3 printed 29.3): the N-weighted mean of the four Table 4 subgroup values is 29.293 (derived). Allowing each subgroup value to move by 0.05, the feasible range is 29.243 to 29.343, which contains 29.3.
- Women in-hospital mortality (Table 3 printed 34.3): the N-weighted mean is 34.319 (derived). The feasible range is 34.269 to 34.369, which contains 34.3.
- Men age (Table 1 printed 64.4 with SD 12.0): the N-weighted mean of the four Table 2 subgroup means is 64.422 (derived), with feasible range 64.372 to 64.472. The pooled SD identity gives a feasible range of 11.93 to 12.03, which contains the printed 12.0.
- Women age (Table 1 printed 68.9 with SD 12.5): the N-weighted mean is 68.959 (derived), with feasible range 68.909 to 69.009. The pooled SD range is 12.49 to 12.59, which contains the printed 12.5.
- Unadjusted odds ratio (printed 1.26, 95% CI 1.24 to 1.29): the odds ratio implied by the printed mortality percentages is 1.2597 (derived), and its rounding range is 1.2539 to 1.2656. The kernel's geometric midpoint of the printed interval is 1.2648 (derived), and the kernel's implied Wald check is clean.

The subgroup denominators reconcile exactly. The four MCS-type denominators for men sum to 118,557, for women to 54,916, and the sums of the MCS-type totals (159,240, 7,516, 1,469, 5,248) sum to 173,473, which matches the printed overall denominator.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two reconstruction paths. The first path takes subgroup denominators and subgroup values, forms an N-weighted mean, and compares it with the printed total. The second path takes the printed odds ratio and interval, forms a geometric midpoint on the log scale, and compares it with the printed odds ratio.

No counterfactual value was needed. The sensitivity test for each check is the rounding range. A printed total would be treated as inconsistent only if it fell outside the range that rounding of the subgroup values allows. Every printed total in these checks falls inside that range.

The unadjusted odds ratio is the one value that a naive calculation touches. Treating the subgroup denominators as sample sizes gives a standard error of 0.01102 and a 95% interval of 1.2328 to 1.2873. Those denominators are weighted national counts, not analytic sample sizes, so this calculation is not a valid test of the printed interval. The printed interval implies a standard error of 0.01008 from its width. The audit does not treat the difference between the two as a defect and does not count it.

## Falsification Checks & Alternative Explanations

Each check cites the methods sentence on discharge weights as its methods quote. Because the subgroup denominators are described as national estimates produced with discharge weights, the N-weighted means use those denominators as weights. If the denominators were not the weights used for the printed percentages, the reconstructed means would differ from the printed ones. The reconstruction agrees with the printed values in all four mean checks, which is consistent with the denominators and percentages sharing one weighting basis.

The pooled SD identity assumes unweighted sample variance. Survey-weighted variances are not generally equal to the sample-variance identity, so the SD checks are consistency tests within tolerance and not replications of the article's SDs.

Several labeling and typographic issues were recorded but not counted. The block of Table 4 that lists the disposition categories (home, transfer, skilled nursing facility, home with home health care, and against medical advice) is labeled "Race". The quartile labels "51st-75th" and "75th-100th" in Tables 1 and 2 overlap at 75. None of these changes a printed number that this audit reproduced. The same label issues do not affect the checks above.

## Limitations & Scope of Verdict

The verdict covers five printed values: the sex-specific in-hospital mortality means and the age means and pooled SDs in the subgroup tables, plus the unadjusted odds ratio stated in the results text. It does not cover the adjusted odds ratios, the p-values, the chi-square and t-tests, the supplement file, or the figures. The figures were not read. The hospital-level and cost outcomes were not checked.

Every number in this report is printed in the article, derived by the audit from printed values, or a rounding bound computed by the audit. The subgroup means are treated as N-weighted percentages or means, and the verdict depends on the assumption that the printed denominators carry the same weights as the printed percentages. The REPRODUCED_CLEAN verdict is limited to these checked values and does not extend to the remaining analyses in the article.
