# Audit Report: Gender diversity and cholesterol in early adolescence: Findings from the Adolescent Brain Cognitive Development Study.

- Work ID: `nutr-pmc13625891`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ijcrp.2026.200707`
- PMCID: `PMC13625891`
- Journal: International Journal of Cardiology Cardiovascular Risk and Prevention

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record, `pmc_pmc13625891` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13625891&retmode=xml` (SHA-256: `df3bd610348b6c7a77914c144b0a24ebd0781d4f94095784700844499bc968a1`). The paper is a cross-sectional analysis of the ABCD Study, release 5.0, with an analytic sample of N = 1511 early adolescents. Gender diversity was measured at Year 3, and cholesterol at Year 2 (78.3 percent of measurements) or Year 3 (21.7 percent), as printed in the Methods. Associations were estimated with 21 multivariable linear regression models for continuous lipids and 21 modified Poisson models for binary lipid outcomes, using ACS sampling weights. The journal metadata record no received, accepted, or published dates, so no timeline check was run.

Three printed tables were audited: Table 1 (descriptives), Table 2 (linear regression, with standardized beta, 95 percent CI, p, and Benjamini-Hochberg q), and Table 3 (modified Poisson, with prevalence ratio, 95 percent CI, p, and q). One supplement is listed in the precheck, and the supplementary tables S1 to S6 were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the prevalence ratios in Table 3 and their agreement with the printed confidence intervals and p-values. The four rows checked are the transgender row for low HDL cholesterol (PR 5.96, 95 percent CI 2.75 to 12.90, p below 0.001), the minority felt-gender row for low HDL cholesterol (PR 3.56, 95 percent CI 1.74 to 7.28, p = 0.001), the gender expression row for high non-HDL cholesterol (PR 1.67, 95 percent CI 1.18 to 2.35, p = 0.004), and the gender non-contentedness row for high total cholesterol (PR 1.52, 95 percent CI 1.11 to 2.08, p = 0.010). The Results text reports these same rows, for example "Transgender ... had a higher prevalence of low HDL cholesterol (PR = 5.96, 95% CI [2.75, 12.90], q < 0.001)". The Methods sentence governing the binary models reads: "Multivariable modified Poisson regression with robust variance estimation similarly examined cross-sectional associations with binary outcomes (low HDL, high total, and high non-HDL cholesterol)."

The table-level claims were also tested for the linear rows and the q-values. The Results text reports, for example, "gender expression (β = −0.14, 95% CI [−0.21, −0.07], q = 0.001)", which matches the printed Table 2 entry.

## Deterministic Forensic Verification

Four checks were run with the `table_ratio_and_subgroup` kernel, mode `log_ratio_ci_midpoint`, using two-decimal rounding and the PR label. Each returned REPRODUCED_CLEAN with no anomalies. For the transgender low-HDL row, the geometric midpoint of the printed interval is 5.956 (derived), and the Wald-implied p is 5.98e-06 (derived), consistent with the printed p below 0.001. For the minority low-HDL row, the midpoint is 3.559 and the implied p is 5.06e-04, consistent with the printed 0.001 under its rounding interval. For the expression high non-HDL row, the midpoint is 1.665 and the implied p is 0.00352, consistent with the printed 0.004. For the non-contentedness high total row, the midpoint is 1.519 and the implied p is 0.00896, consistent with the printed 0.010.

Values are classified as follows. Printed values are the PR, confidence limits, p-values, q-values, betas, Table 1 percentages and means, and N = 1511. Derived values are geometric midpoints, Wald-implied p-values, rounding intervals, and recomputed q-values. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four printed rows and the kernel output for each. No counterfactual value is asserted, because no check was counted as a finding.

Rounding sensitivity was computed by treating each printed interval endpoint as rounded to two decimals. For the four PR rows, the geometric midpoint of the interval ranges as follows: 5.9495 to 5.9627 for the transgender low-HDL row, 3.5528 to 3.5654 for the minority low-HDL row, 1.6599 to 1.6705 for the expression high non-HDL row, and 1.5142 to 1.5247 for the non-contentedness high total row (all derived). Each printed PR falls inside its range, so the printed values are feasible under rounding. For the linear rows, the same grid over the CI endpoints was used to recompute the Wald p-value of each printed beta. Every one of the 21 linear rows admits a p inside its printed rounding interval, and every one of the 21 PR rows does as well (derived). No printed p changes its side of 0.05 under any feasible rounding.

The Benjamini-Hochberg q-values were recomputed from the printed p-values within the 21 linear rows and within the 21 PR rows. Both recalculations are described in the falsification section.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries the required `methods_quote` field, which is the Methods sentence on the modified Poisson models quoted above.

Several discrepancies were observed and are recorded here without being counted, under the rules for sub-threshold or decision-neutral mismatches.

First, the q-values of the linear family do not all reproduce. Recomputing BH over the 21 printed linear p-values gives q = 0.348 for the HDL 2-STEP row (printed 0.302), 0.873 for the non-HDL 2-STEP row (printed 0.863), 0.328 for the non-HDL felt-gender row (printed 0.302), and 0.333 for the non-HDL expression row (printed 0.302). Most other rows reproduce to three decimals. None of the four differing rows crosses the q < 0.05 threshold, so the significance decisions are unchanged.

Second, within the 21 PR rows, the printed q for the non-contentedness high-total row is 0.026 and the recomputed value is 0.030. The printed q for the expression low-HDL row is 0.021 and the recomputed value is 0.025. The printed q for the minority high-non-HDL row is 0.755 and the recomputed value is 0.795. The decisions at 0.05 are unchanged for all three.

Third, the Results text states q = 0.026 for the high-total non-contentedness association, which matches the table and differs from the recomputed value above. Both values are below 0.05.

Fourth, the Table 1 percentages are weighted to population estimates, as the footnote states. Integer-count tests such as GRIM are therefore not applicable to those cells. The category sums reproduce to 100.0 percent for race, income, parental education, felt-gender categories, and the three cholesterol status splits (derived). The total-cholesterol and HDL means reproduce the non-HDL mean as the difference 157.1 minus 55.9 = 101.2 (derived).

Alternative explanations for the q-value differences include a different family size for the Benjamini-Hochberg procedure, or the use of unrounded p-values. The paper does not state the family used, so the discrepancy was recorded rather than classified.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four checks on printed prevalence ratios and their intervals and p-values, with the methods sentence as the required falsification field. It does not assess the regression models themselves, the covariate adjustment, the sampling-weight construction, the sensitivity analyses in Tables S3 to S6, or the inverse-probability weighting. Those supplementary materials were not retrieved.

The raw ABCD data are restricted-access and were not used. The percentages in Table 1 are weighted, so the cell counts cannot be recovered, and no test on cell counts was run. The verdict does not address the causal interpretation in the Discussion, which the paper itself describes as cross-sectional. The verdict also makes no statement about the clinical significance of the reported associations.
