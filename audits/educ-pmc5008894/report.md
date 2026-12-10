# Audit Report: Scientist Spotlight Homework Assignments Shift Students' Stereotypes of Scientists and Enhance Science Identity in a Diverse Introductory Science Class

- Work ID: `educ-pmc5008894`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-01-0002`
- PMCID: `PMC5008894`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc5008894` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5008894&retmode=xml` (SHA-256: `af2c3e8a2afdc63629868d9f2a7ec8c60084f97e07bc7f6d28083a83c561e481`)

Schinske et al. (2016) evaluated weekly Scientist Spotlight homework assignments against Course Reader metacognitive assignments in a quasi-experimental, nonequivalent-groups study across seven sections of an introductory Human Biology course at a California community college (Fall 2013–Fall 2015; five treatment sections, two comparison sections). Among students submitting paired beginning- and end-of-course responses, 245 treatment and 84 comparison students completed the stereotypes prompt, and 208 treatment and 86 comparison students completed the relatability prompt. Six-month longitudinal follow-up surveys included 47 treatment respondents with all three stereotype time points and 27 with all three relatability time points. Editorial metadata records receipt on 2016-01-15, acceptance on 2016-06-14 (151-day review turnaround), and publication in *CBE—Life Sciences Education* (2016), handled by editor Pat Marsteller. All primary checks anchor to the canonical PMC JATS full-text XML (`pmc_pmc5008894`), cross-checked against the publisher's public Supplemental Material PDF (`supp_15.3.ar47_CombinedSupMats.pdf`, SHA-256 `13ec2ee6b764fa09a7b546c450763c20125f7a92e0ea9c9b5aebecf9aedacfa1`).

## Audited Claims & Verbatim Quotes

All statistical analyses were performed in SPSS using ANCOVA and RM-ANCOVA models:

> "controlled for gender, race/ethnicity, course section, and past science class experience. All statistical analyses were performed in SPSS (SPSS for Windows, 19.0.0, IBM, Armonk, NY). To enhance clarity and readability, we present"

Key Hypothesis 1, Hypothesis 2, and Hypothesis 4 focal statistics verified in `proof.json` include:

> "revealed significant interactions between treatment and the use of Stereotypes , F (1,311) = 13.39, p < 0.001, η 2 = 0.04, and Nonstereotypes , F (1,311) = 16.51, p < 0.001, η 2 = 0.05. When"

> "treatment × time for relatability Likert-scale ratings on the relatability prompt, F (1,276) = 8.49, p = 0.004, η 2 = 0.03. Course Reader Homework students’ end-of-course relatability Likert"

> "students earned significantly higher grades than Course Reader Homework students, F (1,279) = 6.68, p = 0.018, η 2 = 0.02 ( Figure 5a and Supplemental Material, parts E and F). Figure 5. Average course"

> "p = 0.085, η 2 = 0.01, but there was a significant effect of Nonstereotypes , F (1,211) = 6.68, p = 0.010, η 2 = 0.03. Students whose use of Nonstereotypes increased earned significantly higher course"

> "Material, parts E and F). To test the relationship between relatability and course grade, we compared students whose relatability ratings increased, those whose relatability ratings decreased, and those whose ratings held steady."

> "3.01, SE = 0.10). However, the difference between groups was not significant, F (1,171) = 1.65, p = 0.195, η 2 = 0.02. The finding of a correlation between an increase in Nonstereotypes and course"

In addition, two descriptive text items were inspected outside the formal kernel checks: Hypothesis 3 (`Science Interest`) describes students whose Science Interest increased as reporting "more STEM major interest at posttest (x = 3.34, SE = 0.16) than at pretest (x = 3.74, SE = 0.18)," which swaps the pretest and posttest numbers relative to the stated direction, and Tables 1 and 2 are embedded raster images (`ar47ufig1.jpg`, `ar47ufig2.jpg`) reporting top-15 open-ended theme prevalences rather than mutually exclusive partitions.

## Deterministic Forensic Verification

Across the entire paper, 16 inline NHST statistics (14 F-tests and 2 Welch/Student t-tests) were extracted from the canonical JATS XML and recomputed analytically:

1. **`chk_nhst_treatment_grade_drift` (`MINOR_NHST_DRIFT`)**: For `F(1, 279) = 6.68, p = 0.018`, the exact upper-tail F p-value is `0.01025826` (`abs_p_delta = 0.00774174`, exceeding the 0.005 drift bound without crossing `alpha = 0.05`). Partial `eta^2 = 6.68 / (6.68 + 279) = 0.02338` rounds to `0.02`.
2. **`chk_nhst_relatability_grade_df1_drift` (`MINOR_NHST_DRIFT`)**: For `F(1, 171) = 1.65, p = 0.195`, the exact upper-tail F p-value at printed `df = (1, 171)` is `0.20069635` (`abs_p_delta = 0.00569635`, non-significant under both `0.195` and `0.201`). Partial `eta^2 = 1.65 / (1.65 + 171) = 0.00956` rounds to `0.01`, whereas the paper reports `0.02`.
3. **`chk_nhst_stereotypes_interaction_clean` (`REPRODUCED_CLEAN`)**: `F(1, 311) = 13.39` yields `p = 0.00029707` (`< 0.001`) and partial `eta^2 = 0.0413` (`0.04`).
4. **`chk_nhst_relatability_interaction_clean` (`REPRODUCED_CLEAN`)**: `F(1, 276) = 8.49` yields `p = 0.00386337` (`0.004`) and partial `eta^2 = 0.0298` (`0.03`).
5. **`chk_nhst_nonstereotypes_grade_clean` (`REPRODUCED_CLEAN`)**: `F(1, 211) = 6.68` yields `p = 0.01042428` (`0.010`) and partial `eta^2 = 0.0307` (`0.03`).
6. **`chk_evidential_fragility_p_curve_clean` (`REPRODUCED_CLEAN`)**: Simonsohn p-curve evaluation across all 9 significant focal F-tests (`median exact p = 0.003863`, 5 below `0.001`, 1 in `[0.025, 0.050]`) shows significant right-skew (`fisher_chi2 = 50.2115`, `p_right_skew = 0.000070`), no left-skew (`p_left_skew = 0.999309`), and no evidence of inadequate 33% power (`p_inadequate_33 = 0.947266`).

The remaining 11 inline NHST tests (`F(1,311)=16.51`, `t(279)=-0.655`, `t(69.87)=0.908`, `F(2,78)=4.36`, `F(2,80)=5.97`, `F(2,46)=2.63`, `F(1,216)=10.39`, `F(1,182)=4.46`, `F(1,182)=3.32`, `F(1,184)=2.10`, and `F(1,211)=3.00`) also reproduced exact analytical p-values within `0.0005`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies sit inside Hypothesis 4 (course grades) and arise from distinct numerical mechanisms:

- **Treatment × Grade (`F(1, 279) = 6.68, p = 0.018`)**: Reproducing `p = 0.018` under `F(1, 279)` requires `F = 5.6629` (interval `[5.573, 5.754]` for rounded 3-decimal `p = 0.018`). Inspection of Supplemental Material Part F (p. 11) shows the entry `Treatment x Grade (1,279) F = 6.682, eta = .02, p = .018` alongside `Nonstereotypes x Grade (1,211) F = 6.68, eta = .03, p = .010` two rows below. At `F(1, 279) = 5.682` (differing by one leading digit from `6.682`), `p = 0.017809` rounds to `0.018` and partial `eta^2 = 5.682 / (5.682 + 279) = 0.01996` rounds to `0.02`. Alternatively, if `F = 6.682` was exact, the corresponding p-value is `0.010247` (`0.010`).
- **Relatability × Grade (`F(1, 171) = 1.65, p = 0.195`)**: The text states that this one-way ANCOVA compared three groups ("increased", "decreased", and "held steady"). A three-level factor requires numerator `df1 = 3 - 1 = 2`. Recomputing `F(2, 171) = 1.65` gives `p = 0.195093` (exact match to `0.195`) and partial `eta^2 = (2 * 1.65) / (2 * 1.65 + 171) = 0.01893` (exact match to `0.02`). Printing `df1 = 1` instead of `df1 = 2` (in both the main text and Supplemental Material Part F) accounts for both the `0.0057` p-value gap (`0.2007` vs `0.195`) and the `eta^2` discrepancy (`0.01` vs `0.02`).

## Falsification Checks & Alternative Explanations

Adversarial falsification checks were applied to both flagged F-tests to rule out benign software or notation artifacts:

- **One-sided vs. two-sided testing (`tailedness_verified`)**: F-statistics in SPSS ANCOVA are upper-tail ratio tests; halving or doubling `p = 0.010258` yields `0.00513` or `0.02052` (neither equals `0.018`), and for `F(1, 171) = 1.65`, halving `0.2007` yields `0.1003` (not `0.195`).
- **Covariate adjustment (`model_adjustment_checked`)**: While ANCOVA covariates (gender, race/ethnicity, course section, prior science experience) affect `df2` and the F-ratio itself, SPSS computes `p` directly from the reported `(F, df1, df2)` tuple; covariates cannot alter the analytical map `F(1, 279) = 6.68 -> p = 0.010258`. Supplemental Material Part F confirms the identical `(1, 279), 6.682, .018` and `(1, 171), 1.65, .195` tuples in the source output table.
- **GRIM/GRIMMER exclusion**: Reported means and standard errors in the Results and Supplemental Material Part E (`x = 2.59, SE = 0.24`; `x = 3.287, SE = 0.076`) are covariate-adjusted estimated marginal means (`weighted means` and `SE`), not raw unweighted integer-sum means with `SD`, so GRIM/GRIMMER granularity tests do not apply.

## Limitations & Scope of Verdict

This audit verified all 16 inline NHST tests, the 9-test focal p-curve, and the Supplemental Material ANCOVA tables and demographic percentage sums. Neither flagged discrepancy changes statistical significance at `alpha = 0.05` (`0.010` vs `0.018` both remain `< 0.05`; `0.201` vs `0.195` both remain `> 0.05`), and the study's core conclusions regarding stereotype shifts, relatability gains, and right-skewed p-curve evidential value remain intact. Unexamined layers include raw student-level survey and grade microdata (not deposited in an open repository), clinical-trial registry records (not applicable to this quasi-experimental classroom study), and automated pixel digitization of Figures 1–5.
