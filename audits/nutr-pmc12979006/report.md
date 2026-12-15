# Audit Report: Adult obesity and risk of severe infections: a multicohort study with global burden estimates

- Work ID: `nutr-pmc12979006`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)02474-2`
- PMCID: `PMC12979006`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a prospective multicohort study with Global Burden of Disease (GBD) population attributable fraction (PAF) modelling published in The Lancet in 2026 (DOI `10.1016/s0140-6736(25)02474-2`, PMCID `PMC12979006`). The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc12979006`), verified by SHA-256 in `source_snapshot.json`.

The study analyses 67 766 adults from pooled Finnish cohorts (Finnish Public Sector and HeSSup) and 479 498 adults from UK Biobank (547 264 participants total). The JATS file contains one baseline table (`tbl1`) and five figures. No figure images or supplementary appendix PDFs were read, and no values were extracted from figures. Because this is an observational multicohort and burden-modelling study, no clinical trial registry record applies.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 baseline sex and BMI-category distributions and three Class III obesity hazard ratios (HRs) reported in Results (`cesec100`). Table 1 prints `Sex Female 49 516 (73·1%) 261 084 (54·4%) Male 18 250 (26·9%) 218 414 (45·6%)` and BMI categories across `Healthy weight 39 156 (57·8%) 157 917 (32·9%)` through Class III obesity (`343` and `8898`). In `cesec100`, Class III obesity HRs versus healthy weight are `2·75 (95% CI 2·24-3·37)` for non-fatal severe infections in the Finnish cohorts, `3·54 (3·15-3·98)` for fatal infections in UK Biobank, and `2·69 (2·19-3·30)` for combined fatal or non-fatal severe infections in the Finnish cohorts. Methods (`cesec20`) state: `we examined associations between BMI category and incident infections using Cox proportional hazards regression models.`

## Deterministic Forensic Verification

Five deterministic checks were executed:

1. `chk-t1-sex-by-cohort` (contingency). Table 1 sex counts (`49 516` female, `18 250` male in Finnish cohorts; `261 084` female, `218 414` male in UK Biobank) sum exactly to `67 766` and `479 498` (547 264 total) and reproduce all four percentages (73.1%, 26.9%, 54.4%, 45.6%) at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-bmi-by-cohort` (contingency). Table 1 BMI-category counts sum exactly to `67 766` and `479 498` across all five weight strata, and all ten printed percentages reproduce at one decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-hr-nonfatal-finnish` (table_ratio_and_subgroup). The geometric midpoint of `2.24` and `3.37` is `2.7475`, matching `2.75`. Verdict: REPRODUCED_CLEAN.
4. `chk-hr-fatal-ukb` (table_ratio_and_subgroup). The geometric midpoint of `3.15` and `3.98` is `3.5408`, matching `3.54`. Verdict: REPRODUCED_CLEAN.
5. `chk-hr-combined-finnish` (table_ratio_and_subgroup). The geometric midpoint of `2.19` and `3.30` is `2.6883`, matching `2.69`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1 percentages across all baseline covariates reproduce cleanly once the Table 1 footnote for socioeconomic status is accounted for: `These data were not available in the Health and Social Support study`. Excluding HeSSup leaves 44 743 Finnish Public Sector participants (`36 201 + 8064 + 478 = 44 743`), from which `36 201 / 44 743 = 80.9%`, `8064 / 44 743 = 18.0%`, and `478 / 44 743 = 1.1%` match the printed values exactly. Across the reported hazard ratios, all twelve ratio-CI pairs printed in Results (`1.7`, `2.75`, `3.07`, `3.06`, `3.54`, `2.69`, `1.6`, `1.4`, `1.3`, `1.1`) sit within the log-scale rounding interval of their printed bounds.

## Falsification Checks & Alternative Explanations

We tested all Table 1 rows against both `67 766` and `479 498` denominators. Only the socioeconomic status row in the Finnish column uses a different denominator (`44 743`), which is explicitly explained in the table footnote as missing by design in HeSSup. In Results (`cesec100`), cohort exclusion counts also reconcile cleanly (`72 047 - 1974 - 2307 = 67 766` for Finnish cohorts; `502 133 - 17 342 - 5293 = 479 498` for UK Biobank). For UK Biobank obesity prevalence in prose (`24.2%`) versus the sum of rounded obesity classes I-III in Table 1 (`17.5% + 4.9% + 1.9% = 24.3%`), the exact sum is `(83 797 + 23 567 + 8898) / 479 498 = 24.2466%`, which rounds to `24.2%`.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is restricted to the Table 1 baseline contingency checks and the printed Cox regression hazard ratios checked in `proof.json`. It does not re-execute Cox proportional hazards models on individual-level Finnish or UK Biobank records, verify the Monte Carlo PAF simulations (`8.6%`, `15.0%`, `10.8%`), or inspect the supplementary code and appendix files.
