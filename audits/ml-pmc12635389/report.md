# Audit Report: Relationships among host genetics, gut microbiota, and asthma in US Hispanic/Latino adults.

- Work ID: `ml-pmc12635389`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-025-65028-z`
- PMCID: `PMC12635389`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc12635389` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12635389&retmode=xml` (SHA-256: `31137c08999b53c350e56389bbdd577315ff176be0d28bded405ce4707207c97`)

The target is a cross-sectional analysis of 2404 Hispanic/Latino adults in the US, examining gut microbiota composition, an asthma polygenic risk score (PRS) and current asthma, with obesity as a stratifying factor. The paper reports 191 current asthma cases (7.9 percent). Table 1 stratifies the cohort into four groups: non-obese asthma (n = 86), obese asthma (n = 105), non-asthmatic obesity (n = 920) and non-obese non-asthmatic (n = 1293). Each group count sums to the printed N of 2404, and the 191 asthma cases equal 86 plus 105 (derived). The 1025 obese participants equal 105 plus 920, and the 1379 non-obese participants equal 86 plus 1293, which matches the counts printed in the Figure 1 legend (derived). The canonical source is the PMC JATS full text, the only source in the bundle.

The paper's main reported statistics are the beta-diversity test for asthma (p = 0.001), the alpha-diversity coefficients for obesity (evenness beta -0.14, 95% CI -0.22 to -0.06, p = 0.0005; Shannon beta -0.12, 95% CI -0.20 to -0.04, p = 0.003), and classification AUCs for the PRS and microbiome models. This audit checked the Table 1 arithmetic and one set of alpha-diversity coefficients. The AUC and beta-diversity statistics were not recomputed, because the underlying individual-level data are not in the bundle.

## Audited Claims & Verbatim Quotes

The audited printed values are the subgroup means and SDs for BMI and age in Table 1, the education p value in Table 1, and the obesity coefficients for evenness and Shannon diversity in the Results.

- Table 1, age: "Age (mean (SD)) 58.3 (11.0) 63.0 (7.4) 57.9 (11.6) 57.5 (10.8) 58.5 (11.2)".
- Table 1, BMI: "BMI (mean (SD)) 29.8 (5.6) 25.9 (3.4) 36.2 (5.8) 34.6 (4.4) 26.2 (2.7)".
- Table 1, education: "Education (%) 0.97 Less than high school 923 (38.4) 35 (40.7) 43 (41.0) 353 (38.4) 492 (38.1)".
- Results: "Obesity was associated with lower evenness and Shannon diversity ( β = -0.14; 95% confidence interval (CI): -0.22, -0.06; p = 0.0005); ( β = -0.12; 95% CI: -0.20, -0.04; p = 0.003, respectively)."
- Table 1 footnote: "Statistical comparisons and p values are based on chi-squared tests for categorical variables and ANOVA for continuous variables."

## Deterministic Forensic Verification

Four checks were run. All values are printed except where marked derived.

1. `table_ratio_and_subgroup` (subgroup weighted mean and SD conservation) on Table 1 BMI, using the four subgroup means, SDs and counts. The count-weighted pooled mean is 29.84 (derived), which rounds to the printed 29.8. The pooled sample SD is 5.596 (derived), which rounds to the printed 5.6. Result: REPRODUCED_CLEAN.
2. The same check on Table 1 age. The pooled mean is 58.2521 (derived), which rounds to the printed 58.3, and the pooled sample SD is 10.994 (derived), which rounds to the printed 11.0. Result: REPRODUCED_CLEAN.
3. `contingency` on the education rows of Table 1, as a 3 by 4 table of counts across the four groups. The Pearson chi-square is 1.331 on 6 df (derived), giving p = 0.970 (derived), matching the printed 0.97. Result: REPRODUCED_CLEAN.
4. `regression_consistency` on the evenness coefficient (beta -0.14, 95% CI -0.22 to -0.06). The implied SE is 0.0408 (derived), giving z = -3.43 and p = 0.0006 (derived). Result: REPRODUCED_CLEAN, because the printed p of 0.0005 lies inside the range 0.00015 to 0.0019 that the rounding bounds allow (derived).

Outside the four counted checks, I also computed the chi-square tests for female sex (40.62 on 3 df, p about 8e-9, printed below 0.001) and for generation in mainland US (24.70 on 3 df, p about 2e-5, printed below 0.001), and the Shannon coefficient (SE 0.0408, z = -2.94, p = 0.0033, printed 0.003). All are derived and consistent with the printed values, and none is counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the 2 by 2 asthma and obesity grouping of Table 1 and the four recomputed checks. No printed statistic failed reconciliation, so no counterfactual value is required. The sensitivity bounds are the printed rounding bounds. Two are close to their boundaries and are stated for transparency. The pooled age mean of 58.2521 (derived) sits 0.0021 above the 58.25 boundary that separates a printed 58.2 from 58.3, so a small change in a subgroup mean or count could move the reconciled value to the other side of rounding. The printed value is consistent as it stands. The education chi-square p of 0.970 (derived) rounds to 0.97 with margin on both sides.

The evenness p value shows the widest sensitivity. Its point value is 0.0006 (derived), while the printed 0.0005 is reproduced only within the rounding bounds of the beta and CI values. An exact p of 0.0005 at beta -0.14 would require an SE of about 0.0402 (derived). The rounding bounds of the printed beta and CI values allow SE values from 0.0383 to 0.0434 (derived), and both the CI-implied SE of 0.0408 and the 0.0402 value lie inside that range.

## Falsification Checks & Alternative Explanations

- Subgroup arithmetic: the subgroup counts sum to the printed N, so no exclusion or missing-data adjustment is needed to reconcile the BMI and age rows. The SD check uses the sample-SD decomposition and assumes no missing data; the paper does not state missing data for these rows, and the reconciliation holds under that assumption.
- Test choice: the Table 1 footnote states chi-squared and ANOVA tests. The education p value was reproduced with a Pearson chi-square and no continuity correction, which is the appropriate form for a table with more than two rows or columns.
- Model adjustment: the evenness and Shannon coefficients come from adjusted models (the Figure 1 legend lists age, sex, smoking, income, education, Hispanic background and other covariates). The adjusted model was not re-fitted. Only the arithmetic relating the printed estimate, interval and p value was tested, so the check does not test the adjustment itself.
- Benign alternatives: rounding (sufficient for all tested mismatches), a different df (the p values are consistent with normal approximation at these sample sizes), and an undisclosed exclusion (the Table 1 counts reconcile without one).

Discrepancies seen but not counted. (a) The interaction between asthma and obesity for beta diversity is reported as p = 0.30 in one Results sentence (R-squared 0.04 percent) and as p = 0.31 in a later Results sentence and in the abstract. Both values are non-significant, so the decision is unchanged and this is not a finding. (b) The abstract states that asthma is not associated with alpha-diversity metrics at p > 0.17, while the Results state p >= 0.12 for the same four metrics. Both describe non-significance, so this is not counted.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1, the two alpha-diversity coefficients in the Results text, and the printed p values that depend on them. The bundle contains no individual-level data, no supplementary tables (the paper cites Table S1 and source-data files), and no analysis code, so the beta-diversity regression tests, the PRS and microbiome AUCs, and the taxon-level models were not recomputed. No value in this report was read from a figure image; figure panels were not used. Printed values are reported as printed; values marked derived are the outputs of the stated arithmetic.

The verdict is REPRODUCED_CLEAN. Four checks were verified, and no printed value was found to be inconsistent beyond rounding. The verdict does not extend to the classification or taxonomic claims of the paper.
