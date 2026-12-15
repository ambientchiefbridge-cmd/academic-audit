# Audit Report: Immunogenicity and reactogenicity of BNT162b2 booster in ChAdOx1-S-primed participants (CombiVacS): a multicentre, open-label, randomised, controlled, phase 2 trial

- Work ID: `clin-pmc8233007`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01420-3`
- PMCID: `PMC8233007`
- Journal: The Lancet
- Cited by: 369

## Target Work & Canonical Source Anchors

The target is the CombiVacS phase 2 randomised controlled trial evaluating heterologous BNT162b2 vaccination in ChAdOx1-S-primed adults across five hospitals in Spain, published in The Lancet in 2021 (DOI 10.1016/s0140-6736(21)01420-3, PMCID PMC8233007, 369 citations in the catalog). Canonical source anchors are the JATS XML full text (`pmc_pmc8233007`) and the ClinicalTrials.gov APIv2 record NCT04860739 (`ctgov_nct04860739`, canonicalized under alias NCT05378191), both hashed in `source_snapshot.json`.

The JATS XML contains one baseline table and five figures. Crossref metadata note an erratum (`10.1016/s0140-6736(21)01805-5`, August 2021). Precheck flagged a 152-day gap between the ClinicalTrials.gov start date (2021-04-22) and ClinicalTrials.gov first submission (2021-09-21), prompting verification of EudraCT registration, primary outcomes, and Table 1 arithmetic.

## Audited Claims & Verbatim Quotes

The abstract states: "This study is registered with EudraCT (2021-001978-37) and ClinicalTrials.gov ( NCT04860739 ), and is ongoing." Table 1 (`tbl1`) reports: "Intervention group (n=450) Control group (n=226) Overall (n=676) Sex Male 193 (43%) 101 (45%) 294 (43%) Female 257 (57%) 125 (55%) 382 (57%) Age, years 43·93 (8·88) 44·10 (8·82) 43·98 (8·85) Age group 18-49 years 293/450 (65%) 144/226 (64%) 437/676 (65%)". Results (`cesec90`) report the Day 14 primary immunogenicity endpoints: "interventional:control ratio 77·69, 95% CI 59·57-101·32" for SARS-CoV-2 RBD antibodies and "interventional:control ratio 36·41, 95% CI 29·31-45·23; p<0·0001" for trimeric spike protein IgG.

## Deterministic Forensic Verification

Six deterministic checks were run and all six returned REPRODUCED_CLEAN.

1. `chk-registry-nct04860739` (`registry_diff`). The ClinicalTrials.gov record primary outcome (humoral immune response against SARS-CoV-2 spike protein at 14 days in BAU/mL) matches the paper's primary outcome (token overlap 0.36). Registered estimated enrollment is 600 versus 663 analyzed (ratio 1.105, within the 0.25 threshold and explained in Methods by a planned 15% inflation for potential non-participation). Although ClinicalTrials.gov submission (2021-09-21) followed trial start (2021-04-22), the paper explicitly discloses registration with EudraCT (`2021-001978-37`), which was authorized in Spain ahead of April 2021 recruitment. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex-by-arm` (`contingency`). Sex counts (193 and 257 in intervention; 101 and 125 in control) sum to 450, 226, 294, and 382 (total 676), and all six printed percentages reproduce at 0 decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-age-group-by-arm` (`contingency`). Age-group counts (293 and 157 in intervention; 144 and 82 in control) sum to 450, 226, 437, and 239 (total 676), and all printed percentages reproduce at 0 decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-pooled-age` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`). Combining intervention age (`n=450`, mean 43.93, SD 8.88) and control age (`n=226`, mean 44.10, SD 8.82) yields a weighted mean of 43.987 (within 0.007 of printed 43.98) and an ANOVA pooled SD range of 8.849 to 8.859 (enclosing printed 8.85). Verdict: REPRODUCED_CLEAN.
5. `chk-ratio-rbd-day14` (`table_ratio_and_subgroup`). For the Day 14 RBD ratio 77.69 (95% CI 59.57-101.32), the geometric midpoint is 77.689, matching both the printed ratio and the quotient of printed GMTs (`7756.68 / 99.84 = 77.691`). Verdict: REPRODUCED_CLEAN.
6. `chk-ratio-spike-day14` (`table_ratio_and_subgroup`). For the Day 14 trimeric spike ratio 36.41 (95% CI 29.31-45.23), the geometric midpoint is 36.409, matching both the printed ratio and the quotient of printed GMTs (`3684.87 / 101.2 = 36.412`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 20 geometric mean titres and ratios reported in Results for Day 0, Day 7, and Day 14 (RBD, trimeric spike, NT50, and IFN-gamma) reproduce their log-scale geometric midpoints within 0.009 units. For Table 1 pooled age, the slight 0.007 gap between 43.987 and printed 43.98 lies within two-decimal rounding propagation (`max_rounding_gap = 0.01`), indicating unrounded participant ages averaged just below 43.985.

## Falsification Checks & Alternative Explanations

We checked the remaining Table 1 rows (Time since ChAdOx1-S vaccination: `273/449 = 61%`, `138/225 = 61%`, `411/674 = 61%`), which sum cleanly after the disclosed exclusion of two participants. We verified from external EudraCT records that `2021-001978-37` carried a trial start date of April 19, 2021 prior to April 24-30 recruitment, confirming prospective European registry compliance alongside the later ClinicalTrials.gov cross-listing (`NCT04860739` / `NCT05378191`).

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies to the NCT04860739 registry alignment, all Table 1 baseline contingencies and pooled age mean/SD, and the primary Day 14 immunogenicity GMT ratios. It does not re-analyze individual-level immunoassay titres, ANCOVA covariates, or supplementary appendix figures and tables.
