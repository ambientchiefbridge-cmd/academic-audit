# Audit Report: Aging measures and cancer in the Health and Retirement Study (HRS).

- Work ID: `nutr-pmc12215566`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-025-60913-z`
- PMCID: `PMC12215566`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc12215566` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12215566&retmode=xml` (SHA-256: `bbf7a846e3708421011d7dd60e9e59822937a7ef2aba6617b7d702f33029893c`)

The target is a 2025 Nature Communications article by Shuo Wang and co-authors, titled "Aging measures and cancer in the Health and Retirement Study (HRS)". It compares nine aging constructs (KDM-BA, PhenoAge, subjective age, and six epigenetic clocks) between cancer survivors and cancer-free controls in HRS. The canonical source is the PMC JATS XML cached under the anchor above. The editorial metadata in the cached file give a received date of 2024-05-17, an acceptance date of 2025-06-04, and a publication date of 2025-07-01. Sample A contains 5501 participants (946 cancer survivors and 4555 controls) and Sample B contains 3387 participants (582 survivors and 2805 controls). The article names a public GitHub repository for code and data; that repository was not executed. The precheck found five supplementary files and no clinical trial identifiers; its reference-level check did not complete (see below).

## Audited Claims & Verbatim Quotes

Four printed values were selected for recomputation. Each is a table row copied from the canonical source with `desk.py quote`.

1. Table 5, Model 2, GrimAge acceleration in cancer survivors: "GrimAgeAccel (SD = 4.68 years) 2.08 (1.60, 2.70), p < 0.001 1.80 (1.37, 2.39), p < 0.001". The abstract repeats the claim as HR per 1 SD = 1.80, p < 0.001.
2. Table 4, Model 2, PhenoAge acceleration in cancer survivors: "PhenoAgeAccel (SD = 7.22 years) 1.47 (1.17, 1.88), p = 0.002 1.37 (1.05, 1.78), p = 0.019".
3. Table 3, Model 2, KDM-BA acceleration for prevalent cancer in Sample A: "0.99 (0.89, 1.10), p = 0.781".
4. Table 1, chronological age by cancer status in Sample A: "Chronological age (CA), years (SD) 67.43 (0.23) 71.01 (0.44) <0.001".

The methods state that "We applied weighted Cox proportional hazards regression" for the mortality analyses and that "In our main analysis, we conducted two models and both of them accounted for survey weights" for the prevalence analyses. The Table 1 footnote states that "P-values were calculated from two-sided chi-square test for categorical variables and two-sided t-test for continuous variables."

## Deterministic Forensic Verification

Four checks were run and all four returned REPRODUCED_CLEAN.

- chk-1 (`table_ratio_and_subgroup`, log-ratio midpoint, HR 1.80 with CI 1.37 to 2.39 and printed p < 0.001): clean.
- chk-2 (`table_ratio_and_subgroup`, HR 1.37 with CI 1.05 to 1.78 and printed p = 0.019): clean.
- chk-3 (`table_ratio_and_subgroup`, OR 0.99 with CI 0.89 to 1.10 and printed p = 0.781): clean. The interval includes 1.0 and the printed p is above 0.05, so the decision agrees.
- chk-4 (`nhst`, t-test recomputed from the printed Table 1 means and parentheticals, df 5499): clean. The recomputed two-sided p is about 6e-13, consistent with the printed p < 0.001.

Two further internal consistency checks were computed in a script and also agree. Every categorical block in Tables 1 and 2 sums to 100.00 percent for both cancer status groups. The printed GrimAge interval also yields a Wald p near 3.5e-5, consistent with the printed p < 0.001.

The precheck produced one lead that was not counted. Its `baseline_carlisle` run labelled Table 1 as BASELINE_DISTRIBUTION_ANOMALY with an "imbalanced_randomization" direction. That test assumes random allocation to groups, and this analysis compares observed survivors with observed controls in a cohort study, so the lead is not applicable to the design. The citation-integrity pass returned HTTP 429 and checked zero references, so no reference-level verdict was produced.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the ratios, interval bounds, p-values, means, and parentheticals as they appear in the tables. Derived values are computed from those printed values. No value was read off a figure, and the paper contains no figure images in the cached source.

For chk-1, the geometric midpoint of the printed interval is 1.8095 (derived). Allowing each printed bound its half-unit rounding step gives a midpoint range of 1.8043 to 1.8147, which overlaps the rounding interval of the printed point 1.80. The point lies 0.0095 below the midpoint, and that asymmetry is 0.037 standard errors on the log scale, well under the verifier's threshold of 0.35. For chk-2, the midpoint is 1.3671 with a rounding range of 1.3619 to 1.3723, which contains the printed 1.37. For chk-3, the midpoint is 0.9894 with a rounding range of 0.9844 to 0.9945, which contains the printed 0.99.

Two discrepancies were seen and were not counted toward the verdict. First, the Model 1 odds ratio for SA acceleration in Table 3 is printed as 1.16 (1.07, 1.25) with p = 0.0008. A Wald p computed from the printed interval is about 0.0002, and across the rounding range of the printed bounds it reaches at most 0.0006, which does not overlap the rounding interval of the printed 0.0008. The decision is the same in both cases. The paper does not name the variance estimator for the survey-weighted logistic model, so the gap may reflect the weighting. Second, the Table 1 PhenoAgeAccel row reports means of -0.60 and 0.21 with parentheticals 0.15 and 0.27 and p = 0.020. Under a t-test with 5499 degrees of freedom the recomputed p is 0.0088 (derived). The stated degrees of freedom are not disclosed for the survey design, and the header labels the parentheticals as SD while their size suggests standard errors, so this gap cannot be attributed to a specific cause.

Sensitivity to the survey weights cannot be assessed from the printed values because the weighted counts are not reported.

## Falsification Checks & Alternative Explanations

Each check cites the methods sentence that describes its test. For the Cox-based rows (chk-1 and chk-2) the relevant sentence is "We applied weighted Cox proportional hazards regression to examine the association between each aging construct and all-cause mortality". For the logistic row (chk-3) it is "In our main analysis, we conducted two models and both of them accounted for survey weights". For the Table 1 row (chk-4) it is the footnote on two-sided t-tests.

The alternative explanations for the small p-value gaps are reasonable and specific. Survey-weighted models use design-based variance estimates, so a p-value and a confidence interval can disagree in magnitude while agreeing in decision, which the verifier does not treat as a defect. Rounding of printed p-values and interval bounds can account for some gaps, although not for the SA Model 1 gap. The proportional hazards assumption was reported as not violated in any model, and that statement was not re-tested because the interaction terms were not printed.

The precheck lead on baseline balance is explained by design rather than by the numbers. A randomization-based test applied to observed group differences in a cohort will flag ordinary imbalance, so the lead does not indicate a reporting defect.

## Limitations & Scope of Verdict

The verdict covers four recomputations from printed values in the canonical XML. It does not cover re-analysis of the HRS microdata, which are restricted-access, and it does not cover execution of the linked GitHub repository. The supplementary tables and supplementary data files were listed by the precheck but not recomputed. No figure-level checks were run because the cached source has no figure images. The citation-integrity pass did not complete, so the reference list was not verified. The verdict does not assess whether the chosen samples, covariates, or causal framing are appropriate for the question. Under the stated scope, the printed values that were recomputed reproduce, and the discrepancies listed above are reported without a finding.
