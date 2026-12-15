# Audit Report: Three-dimensional visualisation of the fetal heart using prenatal MRI with motion-corrected slice-volume registration: a prospective, single-centre cohort study

- Work ID: `nutr-pmc6484696`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32490-5`
- PMCID: `PMC6484696`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a prospective, single-centre cohort study evaluating motion-corrected 3D slice-volume registration of prenatal fetal cardiac MRI compared against 2D source MRI and paired fetal echocardiography, published in *The Lancet* (Lloyd et al., 2019; DOI `10.1016/s0140-6736(18)32490-5`). The canonical source anchors recorded in `source_snapshot.json` are the PMC JATS XML (`pmc_pmc6484696`) and the Supplementary Appendix PDF (`supp_pmc6484696_mmc5`), both pinned by SHA-256 hash.

The study recruited pregnant women carrying a fetus with known or suspected congenital heart disease at Evelina London Children's Hospital between October 8, 2015, and June 30, 2017. Crossref metadata links two 2022 Department of Error notices (`10.1016/s0140-6736(22)00702-4` and `10.1016/s0140-6736(22)00913-8`) updating a co-author's institutional affiliation; neither notice alters any patient count, measurement, or statistical result.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to verbatim passages in the Results section (`cesec70`) of the canonical JATS XML:

1. Referral-to-scan cohort conservation (`para190`): "Between Oct 8, 2015, and June 30, 2017, 101 patients were referred for MRI." followed by the enumeration of 3 exclusion-criteria cases, 4 premature deliveries, 2 medical terminations, 2 inpatient medical treatments, and 5 non-attendances, leaving 85 scanned patients.
2. Postnatal confirmation accounting (`para220`): "Definitive postnatal diagnosis was available in 83 cases, via cardiac surgery (n=35), echocardiography (n=32), CT (n=12), MRI (n=2), or cardiac catheterisation (n=2). Two babies died soon after birth without definitive postnatal imaging".
3. Structured anatomical area identification (`para210`): "these were identified in 358 (53%) of 680 instances in the 2D datasets, and 657 (97%) out of 680 instances in 3D data (p<0·0001)."
4. Paired diagnostic quality comparison (`para210`): "When the structure of interest was visualised in both 2D and 3D data (n=358), observers gave a higher score for 3D data in 321 (90%) of cases, with 37 (10%) scores tied with 2D data, and no lower scores than for 2D data".
5. Bland-Altman inter-modality bias (`para200`): "The mean difference between MRI and echocardiographic measurements was -0·33 mm (95% CI -0·46 mm to -0·20 mm; p<0·0001)".

## Deterministic Forensic Verification

All five deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-cohort-conservation` (`supplement_conservation`): The 85 scanned fetuses plus the 16 non-scanned referrals (`3 + 4 + 2 + 2 + 5`) sum to `101`, conserving total referrals with zero unexplained loss.
2. `chk-postnatal-diagnosis-sum` (`supplement_conservation`): Postnatal diagnosis modalities (`35 + 32 + 12 + 2 + 2`) sum to `83`, and adding the 2 neonatal deaths without postnatal imaging equals `85`.
3. `chk-2d-vs-3d-identification` (`contingency`): Across `680` assessment instances per modality (`85` fetuses × `4` areas × `2` observers), `358/680 = 52.65%` rounds to `53%`, `657/680 = 96.62%` rounds to `97%`, and exact chi-square and Fisher tests return `p < 1e-70`, matching `p < 0.0001`.
4. `chk-quality-score-comparison` (`contingency`): Among the 358 structures visualised in both modalities, `321 + 37 + 0 = 358`, and `321/358 = 89.66%` (`90%`) and `37/358 = 10.34%` (`10%`) reproduce the printed percentages.
5. `chk-bland-altman-bias` (`regression_consistency`): The printed mean bias `-0.33 mm` equals the exact arithmetic midpoint of `[-0.46 mm, -0.20 mm]`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All participant flows, contingency counts, percentages, and linear-difference confidence intervals are arithmetically tight. In `para210`, changing the denominator of `358` or `657` away from `680` (`85 * 4 * 2`) would break the `53%` and `97%` rounded proportions, and the supplementary flowchart (`supp_pmc6484696_mmc5`, page 5) independently confirms `101` referrals, `16` excluded, `85` MRI scans, `34 + 27 + 15 + 9 = 85` diagnostic categories, and `10 + 75 = 85` additional-feature counts (`72 + 10 = 82` confirmed prenatally plus `1` new postnatal finding plus `2` deaths = `85`).

## Falsification Checks & Alternative Explanations

We checked whether any intra-class correlation (ICC) confidence interval exhibited parametric anomalies. The printed ICCs (`0.92 [0.89 to 0.95]`, `0.94 [0.92 to 0.96]`, and `0.78 [0.68 to 0.84]`) are slightly asymmetric toward `1.0`, which is mathematically expected under Fisher z or F-distribution ICC intervals and therefore not flagged. We also confirmed that Wilcoxon signed-rank p-values (`p < 0.0001` for `321` positive vs `0` negative differences with `37` ties) are strongly below `0.0001`.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict applies to cohort conservation, postnatal accounting, structured anatomical identification percentages, quality-score comparisons, and Bland-Altman CI symmetry as printed in the JATS XML and corroborated by Supplementary Figure 4. Individual patient-level DICOM reconstructions, segmentation meshes, and the 85-row case table (`mmc5.pdf` pages 6-12) were not re-measured from raw MRI image stacks.
