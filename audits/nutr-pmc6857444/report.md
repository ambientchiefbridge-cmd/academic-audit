# Audit Report: Medium and long-term risks of specific cardiovascular diseases in survivors of 20 adult cancers: a population-based cohort study using multiple linked UK electronic health records databases

- Work ID: `nutr-pmc6857444`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)31674-5`
- PMCID: `PMC6857444`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a 2019 population-based cohort study in The Lancet comparing cardiovascular disease outcomes among 1-year survivors of 20 adult cancers and matched cancer-free controls using linked UK electronic health records (CPRD GOLD, HES APC, NCRAS, and ONS mortality data, 1990–2015). The canonical anchor is the JATS XML full text (`pmc_pmc6857444`, PMCID PMC6857444), recorded with its SHA-256 hash in `source_snapshot.json`. Because this is an observational linked-registry cohort study rather than an interventional trial, no clinical trial registry number applies.

## Audited Claims & Verbatim Quotes

Six sets of printed claims from the Abstract, Results (`cesec70`), and Table 1 (`tbl1`) were audited against the JATS XML. In Table 1, age groups are reported as `18–59 31 057 (28·7%) 150 257 (28·7%) 60–79 60 347 (55·8%) 293 080 (56·0%) ≥80 16 811 (15·5%) 80 204 (15·3%)`, and the footnote enumerates exact counts for all 20 cancer sites summing to `108 215`. In Results, cohort exclusions read `126 120 individuals ... matched to 630 144 controls ... 17 905 (14·2%) cancer survivors and 106 603 (16·9%) controls were then excluded ... leaving 631 756 individuals in the final analysis cohort`. For Cox models, the Abstract prints venous thromboembolism adjusted hazard ratios `1·72 (95% CI 1·57–1·89)` for prostate cancer and `9·72 (5·50–17·18)` for pancreatic cancer, and Results prints post-hoc >10-year venous thromboembolism `HR 1·61, 95% CI 1·10–2·35; p=0·014` for colorectal cancer.

## Deterministic Forensic Verification

1. `chk-t1-age-bands` (`contingency`): Table 1 age-band counts sum to `108 215` cancer survivors and `523 541` controls (`631 756` total), and all six 1-decimal percentages (`28.7%, 55.8%, 15.5%` and `28.7%, 56.0%, 15.3%`) reproduce exactly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-cohort-exclusion-flow` (`contingency`): Included plus excluded subjects equal `126 120` cancer survivors and `630 144` matched controls (`756 264` total), and `17 905/126 120 = 14.20%` and `106 603/630 144 = 16.92%` match the printed `14.2%` and `16.9%`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-20-cancer-sites` (`supplement_conservation`, `denominator_conservation`): All 20 site-specific cancer survivor counts listed in the Table 1 footnote sum to exactly `108 215` with zero missing. Verdict: `REPRODUCED_CLEAN`.
4. `chk-hr-prostate-vte` (`table_ratio_and_subgroup`): Geometric midpoint of `1.57–1.89` is `1.723`, matching `1.72`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-hr-pancreas-vte` (`table_ratio_and_subgroup`): Geometric midpoint of `5.50–17.18` is `9.721`, matching `9.72`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-hr-colorectal-10yr-vte` (`table_ratio_and_subgroup`): Geometric midpoint of `1.10–2.35` is `1.608` and implied Wald `p = 0.0140`, matching `1.61` and `p = 0.014`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All audited cohort counts, exclusion proportions, site-level sums, and Cox hazard ratios satisfy exact conservation and log-scale Wald symmetry within printed rounding tolerances. As an independent cross-check outside the six formal kernel checks, all remaining Table 1 percentages (sex, IMD quintiles, diagnosis year, smoking, BMI, and comorbidities), all Table 2 excess incidence differences (`Observed minus Expected`), and the remaining post-hoc >10-year VTE hazard ratios (`3.94 [1.65–9.43], p=0.0020` for non-Hodgkin lymphoma and `2.00 [1.14–3.49], p=0.015` for melanoma) were verified and showed no discrepancies.

## Falsification Checks & Alternative Explanations

We checked Table 1 footnote `‖`, which notes `34%` of cancer survivors and `31%` of controls had previous cardiovascular disease at the index date (`1 year after diagnosis`) compared with `30·3%` and `28·9%` at diagnosis date in the main rows. This difference is explicitly explained by cardiovascular events occurring during the 1-year interval between cancer diagnosis and the index date.

## Limitations & Scope of Verdict

This audit verified printed counts, percentages, exclusions, and ratio-interval pairs present in the JATS XML full text and Tables 1–2. Figure-only hazard ratios in Figures 1 and 3, flexible parametric spline models, and appendix sensitivity tables (`pp 8–44`) were not independently re-estimated from underlying CPRD/HES/NCRAS records.
