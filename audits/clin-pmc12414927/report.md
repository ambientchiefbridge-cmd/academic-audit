# Audit Report: Retinal progenitor cells (jCell) for retinitis pigmentosa.

- Work ID: `clin-pmc12414927`
- Track: `clinical-trials`
- DOI: `10.3389/fncel.2025.1646156`
- PMCID: `PMC12414927`
- Journal: Frontiers in cellular neuroscience

## Target Work & Canonical Source Anchors

The target is a prospective, multicenter, open-label, single-arm Phase I/IIa safety study of a single intravitreal injection of allogeneic retinal progenitor cells (jCell) in adults with non-syndromic retinitis pigmentosa. The paper reports 28 subjects allocated to four doses (0.5, 1.0, 2.0 and 3.0 x 10^6 cells, with 8, 8, 6 and 6 subjects) across two baseline-vision cohorts. The registry record NCT02320812 lists 28 actual enrollments.

The canonical sources are the PMC JATS full text (`pmc_pmc12414927`, SHA-256 `3ec1889ae8bd00e0d6d570ff30fc585f3e8a27988500d1cc2eda26cc5b2bb9f4`) and the ClinicalTrials.gov v2 record (`ctgov_nct02320812`, SHA-256 `18974162bb414f1acc3169a18f0ccd85a4c95ac12efb9a0b1e7b0b23ecec5449`). Both were read from the local cache in `.desk/cache/clin-pmc12414927/`. Figure 2 (bar histograms) was not used for any value in this report.

## Audited Claims & Verbatim Quotes

The abstract and Results state that the mean BCVA change from pre-treatment to Month 12, treated minus untreated eye, was "1.4 letters for the 0.5 × 10 6 dose group, 1.0 letters for the 1.0 × 10 6 group, 4.8 letters for the 2.0 × 10 6 group, and 9.0 letters for the 3.0 × 10 6 group". These four values are the claims tested by the BCVA checks in this report.

The safety claim is that "89.3% of patients experienced at least one treatment-emergent adverse event", with the eye-disorder subset given as "45/99". The registry primary outcome is the number of subjects with adverse events, and the paper states that "The primary objective of this study was to evaluate the safety of jCell injection in adult patients with non-syndromic RP."

The OCT results state that "Two study subjects had CME present in the study eye at baseline and at several other study time points." The corresponding table rows (Table 3) give 2/27 (7.4%) at baseline and 2/28 (7.1%) at Month 12, and these are the two OCT claims checked here.

## Deterministic Forensic Verification

Eleven checks were run. All returned REPRODUCED_CLEAN, with no arithmetic impossibility and no registry divergence.

Check chk-1 (registry_diff) compared the registry record against the paper's primary outcome, the analyzed enrollment of 28, and the disclosure of registration timing. The registry lists the adverse-event primary outcome and an actual enrollment of 28. The registration date of 2014-12-16 precedes the study start date of 2015-06, so the registry gives no sign of retrospective registration.

Checks chk-2 through chk-9 (table_ratio_and_subgroup, mode subgroup_weighted_mean_conservation) recomputed the pooled 12-month BCVA change for treated and untreated eyes at each dose from the two printed cohort rows, using the printed means and SDs with each cohort's n (4 or 3). Each pooled mean and pooled SD was compared with the printed "All subjects" row. All eight passed. The printed cohort values and the printed pooled values are both printed in Table 6; the pooled means and SD ranges are derived.

Checks chk-10 and chk-11 (contingency) tested the OCT cystoid macular edema counts. The cohort rows (1 of 13 and 1 of 14 at baseline; 0 of 14 and 2 of 14 at Month 12) sum to the printed totals of 2 of 27 and 2 of 28, and the printed percentages 7.4% and 7.1% match those totals.

Two further arithmetic observations were made and not counted as checks. The per-dose denominators in the ERG tables sum to the printed totals, and the OCT denominators sum to the printed totals. The GRIM test was run on all printed BCVA means using the row n values; every mean is arithmetically possible, but with n of 3 or 4 the test has little power, so it was not counted as substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that produces the abstract values is the pooling of the two cohorts followed by a subtraction of untreated from treated change. Each pooled mean was reconstructed as the n-weighted mean of the two printed cohort means, and each printed cohort mean was given a rounding bound of plus or minus 0.05 letters. These values are derived, and the printed abstract values are printed.

| Dose (x 10^6 cells) | Pooled treated change (derived) | Pooled untreated change (derived) | Difference (derived) | Difference bounds (derived) | Abstract value (printed) |
|---|---|---|---|---|---|
| 0.5 | 2.65 | 1.25 | 1.40 | 1.30 to 1.50 | 1.4 |
| 1.0 | 3.15 | 2.15 | 1.00 | 0.90 to 1.10 | 1.0 |
| 2.0 | 3.00 | -1.85 | 4.85 | 4.75 to 4.95 | 4.8 |
| 3.0 | 6.35 | -2.65 | 9.00 | 8.90 to 9.10 | 9.0 |

Each printed abstract value lies inside its derived bounds. The sensitivity is set by the rounding of the printed cohort means. For the 0.5 dose, a treated pooled mean anywhere in 2.60 to 2.70 combined with an untreated pooled mean in 1.20 to 1.30 still yields a difference that rounds to 1.4, so the claim is insensitive to rounding at the one-decimal level. The cohort-level differences in Table 6 are also reproduced within bounds, although the cohort 1, 0.5-dose printed difference of 4.50 is at the lower edge of the recomputed range of 4.50 to 4.70.

The counterfactual analysis asks which values would have reproduced the printed numbers. For the 2.0 dose, a printed difference of 4.8 requires a treated-minus-untreated pooled difference between 4.75 and 4.95, and the cohort rows give a central value of 4.85. No alternative pooling was needed to reproduce any of the four abstract values.

## Falsification Checks & Alternative Explanations

The methods text supplies the basis for each check. The Methods state that "Therapeutic response was primarily assessed with measurements of best corrected visual acuity (BCVA)," and that the "untreated eye serving as an informal control." The registry primary outcome matches the paper's stated safety objective.

Alternative explanations were considered. Rounding of printed means and SDs can move a pooled value by a few tenths of a letter, and every reported value stayed inside the derived bounds, so rounding does not explain a mismatch. The untreated fellow eye is described as an informal control in an uncontrolled study, so the treated-minus-untreated difference is a descriptive contrast and not a randomized effect estimate. The n of 3 or 4 per dose-cohort cell means that a single subject can move a mean by several letters, so the BCVA contrasts are unstable even though they reproduce arithmetically.

Two discrepancies were observed and not counted. First, ERG Table 4 gives n = 1 for cohort 2 at the 1.0 dose at Month 12, while OCT Table 3 gives n = 4 for the same cell; the ERG Month 12 total is 25 and the OCT total is 28. This may reflect missing or early-terminated visits, but the paper does not say so for each modality. Second, the Results give subgroup differences at 12 months of 1.8, 0.2, 7.5 and 11.3 letters after excluding eight subjects without measurable baseline BCVA. These cannot be recomputed from the aggregate tables, because the exclusion requires per-subject data that the paper refers to as Supplementary Table 1, which was not read.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the arithmetic consistency of the printed tables, the printed OCT counts, and the registry fields that were compared. It does not assess whether the treatment produces visual improvement, whether the adverse-event rates are accurate, or whether the subgroup results are robust. The study is a small single-arm safety study with no control group, so no efficacy claim is tested here.

The adverse-event count of 45 of 99 and the 89.3% figure were not recomputed beyond the arithmetic 25 of 28 = 89.3%, because the per-event tables were not in the cached full text. The Results statement on the eight excluded subjects was not recomputed. The supplementary per-subject BCVA table was not examined. The GRIM and GRIMMER tests were not counted as substantive because the n values are 3 or 4.

All values in this report are either printed in the paper and checked against each other, or derived by the arithmetic described above. None were read from a figure image. The verdict is limited to the scope of these checks.
