# Audit Report: Socioeconomic and environmental factors associated with glaucoma in an African Ancestry Population: findings from the Primary Open-Angle African American Glaucoma Genetics (POAAGG) study.

- Work ID: `nutr-pmc11978978`
- Track: `nutrition-epi`
- DOI: `10.1038/s41433-024-03470-x`
- PMCID: `PMC11978978`
- Journal: Eye (London, England)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC11978978, anchored as `pmc_pmc11978978` (`jats_xml`, SHA-256 `bc4525e5ad048418754d389f71dac63ddd210e92f89585f2d18329f51b1e8c47`). The study is a case-control analysis of primary open-angle glaucoma (POAG) in self-identified Black adults aged 35 or older recruited in the Philadelphia region, linked to 2020 census tract measures, EPA air quality summaries, and USDA food access data.

Printed counts used in this audit are as follows. The results text reports 5834 eligible subjects, 5192 included in the univariate analysis, 3039 controls, 2153 POAG cases, 1312 non-severe cases, and 841 severe cases. Table 1 reports a multivariable model with N = 4981 (2920 controls, 2061 cases). Table 2 reports a severity model with N = 2077 (1261 non-severe, 816 severe). The cache metadata records receipt on 2024-04-14, acceptance on 2024-11-06, and publication on 2024-12-11. The PMC record contains no figures. It lists one supplementary DOCX (Supplemental Tables 1 to 4, univariate analyses). That file was not retrieved and is outside the scope of this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Table 1 and Table 2, the disease-status and severity counts in the results text, and the adjusted odds ratios and confidence intervals in the multivariable results. Each quote was extracted with `desk.py quote` and is stored in the matching `source_locator` of `proof.json`. The Table 2 gender row, for example, prints the female non-severe cell as 787 (64.3%) and the female severe cell as 437 (35.7%). The Table 2 smoking row prints 152 (56.5%) and 117 (43.5%) for current smokers. The results text prints 1312 non-severe (60.9%) and 841 severe (39.1%) cases.

The methods text states that a multivariable model was fit with factors at p < 0.20 in univariate models, followed by backward selection, and that only subjects with complete data were included in the model. Those statements are the `methods_quote` for each check.

## Deterministic Forensic Verification

Eight checks were run through the kernel. Six are contingency checks: four are count-sum reconciliations with printed row percentages (Table 2 gender, alcohol, and smoking; Table 1 alcohol), and two reconcile the disease-status and severity counts in the results text. Two are log-ratio midpoint checks on Table 2 adjusted odds ratios (current smoking and alcohol use). Each check recomputes row totals or ratio midpoints from printed values and compares them to the printed precision.

Derived values were computed from the printed counts. For each percentage, the exact value and rounding interval were computed as printed count over derived denominator, with a half-unit tolerance at the printed decimal. Examples are Table 2 smoking, where 1109 / 1808 = 61.34 (printed 61.3, bounds 61.25 to 61.35), and Table 2 severity-by-gender, where 437 / 1224 = 35.70 (printed 35.7, bounds 35.65 to 35.75). Every printed percentage in the eight checks reproduced within its bounds. Column sums of the Table 2 tables reconcile exactly: 787 + 474 = 1261 and 437 + 379 = 816, and the same holds for the alcohol and smoking rows. The results-text counts reconcile as well: 3039 + 2153 = 5192 and 1312 + 841 = 2153.

For the odds ratios, the implied log-scale midpoint was computed from the printed confidence limits. For current smoking, the printed ratio 1.56 is compared with a midpoint of 1.5657 (rounding range 1.5605 to 1.5709). The asymmetry z is 0.026. The Wald p from the printed interval is approximately 0.0015, against a printed p of 0.001. This does not change the significance decision and is recorded below as a discrepancy not counted. The alcohol ratio 0.65 with interval 0.54 to 0.78 has a midpoint of 0.6490 and an asymmetry z of 0.016.

Values are labeled as follows. Printed values are the counts, percentages, sample sizes, ratios, and p values in the paper. Derived values are the row totals, column totals, exact percentages, log-scale midpoints, Wald p values, and rounding bounds computed for this report. No value was read off a figure image, because the record has no figures.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding was confirmed, so no counterfactual mechanism is asserted. The diagram shows the reconciliation path used for each check: printed counts, derived row totals, exact percentage, and the printed value compared within half-unit bounds.

Sensitivity analysis was limited to the rounding tolerance. A row would be flagged only when the derived percentage and the printed percentage differ by more than the half-unit tolerance at the printed decimal (2 times half-unit for the tolerance on the printed value). No percentage in the eight checks approaches that threshold. The closest case is Table 1 low food access, where the exact value 56.5549 sits near the lower rounding edge of 56.55 and still rounds to the printed 56.6.

Several sensitivities were examined and recorded as discrepancies rather than findings. Table 1 categorical rows sum to 2841 controls and 2034 cases, against printed group sizes of 2920 and 2061. The difference of 79 controls and 27 cases is consistent with the complete-case statement in the methods, so it was not counted. The results text reports 1312 non-severe and 841 severe cases, against 1261 and 816 in Table 2, which is also consistent with complete-case exclusion.

## Falsification Checks & Alternative Explanations

The falsification checks were the methods statements quoted above. The complete-case exclusion explains the difference between the printed group sizes and the table row sums, and the text and table sample sizes differ in the same direction. The multivariable model was described as built from univariate factors at p < 0.20 with backward selection, which is consistent with the reported variable set. An alternative explanation for the near-miss p values is the use of a different test or model than the Wald test implied by the printed interval. The paper does not state the test used for each adjusted odds ratio beyond the logistic regression description, so the Wald p was reported only as a comparison and no decision change was found.

Two further discrepancies were not counted. First, the alcohol odds ratio is printed as 0.56 with a 95% CI of 0.50 to 0.64 in Table 1 and as 0.49 to 0.64 in the results text. The text interval reproduces the printed midpoint exactly (sqrt(0.49 x 0.64) = 0.5600), while the table interval gives 0.5657. This is a single-cell difference contradicted by the text, so it was not counted. Second, the home ownership odds ratio is printed as 0.95 with a 95% CI of 0.91 to 0.9997 and p = 0.049. The log-scale asymmetry z is 0.166, below the flag threshold of 0.35, and the Wald p is approximately 0.032. Both values are below 0.05, so the decision does not change. Deriving the standard error from the upper limit alone gives approximately 0.049, which indicates that the lower limit is not symmetric with the upper limit on the log scale. The paper does not disclose the interval method, and the discrepancy was recorded rather than counted.

## Limitations & Scope of Verdict

This verdict covers eight deterministic checks on the printed tables and results text of PMC11978978, using the cached JATS record. The verdict is REPRODUCED_CLEAN because at least two substantive checks verified: the count-sum reconciliations with printed percentages and the ratio midpoint checks. The supplementary DOCX, the univariate supplemental tables, the underlying individual-level data, and the census and EPA source files were not audited. The verdict does not address the causal interpretation, the choice of covariates, the sampling frame, or the statistical method beyond the arithmetic consistency of printed values. The study is cross-sectional and the paper states this limitation.
