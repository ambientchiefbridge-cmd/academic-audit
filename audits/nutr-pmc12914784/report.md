# Audit Report: Factors associated with protection from MASLD in type 2 diabetes: A prospective study integrating longitudinal MRI/MRE and stable isotope tracing.

- Work ID: `nutr-pmc12914784`
- Track: `nutrition-epi`
- DOI: `10.1016/j.jhepr.2026.101733`
- PMCID: `PMC12914784`
- Journal: JHEP reports : innovation in hepatology

## Target Work & Canonical Source Anchors

- `pmc_pmc12914784` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12914784&retmode=xml` (SHA-256: `73da2d9bb519c3641718d2c936a398c7b7d50bc41462b24dccc5005881421db1`)

The target is a prospective cohort of 148 adults with type 2 diabetes from the Type 2 Diabetes Observational Study, each with paired MRI-PDFF and MRE at baseline and at a median of 2 (IQR 1.5 to 2.4) years. Participants were classed as MASLD (n = 121, with steatosis or significant fibrosis at one or both visits) or protected (n = 27, free of steatosis and significant fibrosis at both visits). The cached JATS XML contains one main table (Table 1, baseline characteristics) and six figures. The precheck flagged four supplement references. Those supplements were not fetched, and no value below depends on them. The figures were not used for any value. A small exploratory analysis of hepatic de novo lipogenesis in 11 participants comes from a separate study.

## Audited Claims & Verbatim Quotes

The methods state the comparison method for Table 1: "were compared using ANOVA, the Kruskal-Wallis test, Chi-squared test, or Fisher's exact test as appropriate." They also state the imputation step: "Missing data were imputed using weighted k-nearest neighbors using the VIM package in R."

The Results describe the follow-up split as "27 (18%) remained free from liver disease at both baseline and 2-year follow-up and were classified as protected, while 10 (7%) developed liver disease over time and 111 (75%) had sustained liver disease."

The Table 1 row for the SGLT2 inhibitor comparison prints "SGLT2 inhibitors, n (%) 7 (5%) 6 (5%) 1 (4%) 0.739." This row is the single printed p-value that the audit did not reproduce. It is disclosed as an uncounted discrepancy rather than a finding, for the reasons given under falsification.

Four further Table 1 rows were checked and reproduced: women (91 overall, 75 and 16), age 65 or older (83, 67 and 16), statin use (104, 86 and 18), and GLP-1 receptor agonist use (16, 16 and 0).

## Deterministic Forensic Verification

Each categorical row was tested as a 2 by 2 table with the MASLD column (n = 121) against the Non-MASLD column (n = 27). The complementary counts were derived by subtraction from the printed column totals. Each recomputed p-value was compared with the printed p-value at three decimals, using the Yates-corrected chi-square, the uncorrected Pearson chi-square, and the two-sided Fisher exact test as candidate tests.

Uncounted comparison, SGLT2 inhibitors. The printed percentages fix the counts uniquely: 6 of 121 rounds to 5 percent only at 6, and 1 of 27 rounds to 4 percent only at 1. The table is therefore [[6, 115], [1, 26]]. The two-sided Fisher p is 1.000, the Yates-corrected chi-square p is 1.000, and the uncorrected chi-square p is 0.781. The one-sided Fisher values are 0.764 and 0.625. None of these equals the printed 0.739. The expected count in the non-MASLD column is 1.28, below the usual threshold, so the paper's stated rule would select Fisher's test, which gives 1.000. The margins of the table agree with the printed totals, so this is a p-value mismatch only, and both the printed and the recomputed values are far from any significance threshold. It is not counted, for the reasons given under falsification.

Counted checks 1 to 4, women, age 65 or older, statins, and GLP-1 receptor agonists. The Yates-corrected p-values are 0.9646, 0.8779 and 0.8257, which round to the printed 0.965, 0.878 and 0.826. The Fisher p for GLP-1 receptor agonists is 0.0441, which rounds to the printed 0.044. Each of these four checks was verified clean.

The remaining categorical p-values in Table 1 that were recomputed by hand, including the Freeman-Halton exact p for the BMI categories (0.0102, printed 0.010), the PNPLA3 genotype distribution (0.128, printed 0.128) and the HSD17B13 distribution (0.071, printed 0.071), agree with the printed values. The small-count medication rows also reproduce under the two-sided Fisher test: fibrates (5 of 121 against 2 of 27) give 0.612, thiazolidinediones (3 and 1) give 0.557, and DPP-4 inhibitors (12 and 4) give 0.494, each matching the printed value. Those rows are not separate checks because the kernel's R by C routine applies only the uncorrected chi-square and would mislabel them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the factors that the paper examines, with protection from MASLD as the outcome. The printed associations are cross-sectional comparisons, and the diagram does not assert causal direction.

For the SGLT2 row, no counterfactual count reproduces 0.739 under the three standard tests, because the counts are pinned by the printed percentages. The only remaining explanation within the paper's description is that the p-value was computed on a different dataset from the printed counts. The methods state that missing data were imputed by weighted k-nearest neighbors, and the Table 1 footnote does not say which dataset each p-value used. If the imputed counts differed in the SGLT2 row, the printed p-value could differ from the one reproduced here. The paper does not report the imputed counts, so the audit cannot test this explanation.

For the four clean checks, a shift of one count in either column changes the Yates p-value by more than the rounding tolerance, so the agreement is informative about the printed counts.

## Falsification Checks & Alternative Explanations

The SGLT2 discrepancy has two benign alternative explanations that the audit could not exclude, which is why it is not counted as a finding. The first is the imputation explanation above: the p-value may have been computed on imputed data while the printed counts are observed counts. The second is a transcription error in one of the printed cells, which cannot be distinguished from a true test difference without the source data. Both explanations are stated neutrally, and neither is treated as established. The required falsification fields were run: the table footnote was checked, and the methods imputation sentence was located as the missing-data statement.

Several further observations were derived from the printed text and table and were not counted. First, the text states that "the majority of protected individuals carrying either the PNPLA3 CC (wild type) or CG genotype had a BMI <25 kg/m2 (50% and 33.3%, respectively)." The protected group has 9 CC and 11 CG participants, so 50 percent of CC is 4.5 and 33.3 percent of CG is 3.7, neither an integer count. The denominators are not printed, and 50 percent is not a majority. Second, the Firth logistic results are given as odds ratios with confidence intervals and p-values (BMI OR 0.81, 0.64 to 0.98, p = 0.029; HOMA-IR OR 0.59, 0.39 to 0.83, p = 8.6e-4; triglycerides OR 0.986, 0.973 to 0.997, p = 0.011). The methods do not state whether the intervals are profile-penalized likelihood intervals or Wald intervals. Under a Wald convention the printed pairs do not agree (the Wald p implied by the BMI interval is about 0.053, and by the HOMA-IR interval about 0.006), so these pairs were not counted. Third, the hepatic lipogenesis comparison (25 percent against 37 percent, p = 0.032) gives no group sizes beyond the total of 11, so no test could be recomputed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on the four counted Table 1 checks. One printed p-value, for SGLT2 inhibitors, could not be reproduced from the printed counts under the three standard tests; because every neighbouring small-count row reproduces under Fisher's test, a transcription slip or an imputed-data computation are plausible benign explanations, and the value is disclosed rather than counted. The audit did not refit any regression, did not recompute the LASSO, ridge or elastic net models, and did not have the individual data, so the regression results and the sensitivity analyses were not verified. The supplements were not fetched, and the figures were not read. The reference retraction lookup returned an HTTP 400 error, so no reference retraction status was checked. The verdict says nothing about whether the factors identified are causal, nor about the representativeness of the cohort.
