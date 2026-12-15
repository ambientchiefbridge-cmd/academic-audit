# Audit Report: Severe COVID-19 outcomes after full vaccination of primary schedule and initial boosters: pooled analysis of national prospective cohort studies of 30 million individuals in England, Northern Ireland, Scotland, and Wales

- Work ID: `nutr-pmc9560746`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)01656-7`
- PMCID: `PMC9560746`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the pooled national prospective cohort analysis of severe COVID-19 outcomes across England, Northern Ireland, Scotland, and Wales after primary vaccination (`n = 16,208,600`) and first booster vaccination (`n = 13,836,390`), published in The Lancet (DOI 10.1016/s0140-6736(22)01656-7). The canonical source anchor is the PubMed Central JATS full text (`pmc_pmc9560746`), recorded with its SHA-256 hash in `source_snapshot.json`. No clinical trial registration applies to this observational linked electronic-health-record study.

The JATS XML contains three tables (Table 1, Table 2, and Table 3) and three figure entries. Linked GitHub repositories (`EAVE-II/EAVE-II-data-dictionary` and `EAVE-II/Covid-breakthrough-post-first-booster`) are cited for code and metadata, while patient-level health records remain inside national Trusted Research Environments. All verification checks below use printed JATS tables and Results text.

## Audited Claims & Verbatim Quotes

Four deterministic checks were conducted on Table 1 (primary-schedule sex distribution and severe outcomes), Table 2 (booster-cohort sex distribution and severe outcomes), and Table 3 (headline Poisson-adjusted rate ratios for age `≥80 years` and `≥5` risk groups).

In Table 1, the Results state `16 208 600` vaccinated individuals and `59 510` severe outcomes, and Table 1 reads "Male 7 740 320 (47·8%) 29 230 (9·1)" and "Female 8 468 280 (52·2%)" alongside `30 280` severe outcomes. In Table 2, the Results state `13 836 390` boosted individuals and `26 100` severe outcomes, and Table 2 reads "Male 6 529 700 (47·2%) 12 650 (7·9)" and "Female 7 306 690 (52·8%)" alongside `13 450` severe outcomes.

In Table 3, the pooled booster adjusted rate ratios for both vaccines read "≥80 years 3·60 (3·45-3·75)" and "≥5 9·51 (9·07-9·97)".

## Deterministic Forensic Verification

1. `chk-t1-primary-sex` (contingency). Summing the Table 1 sex rows (`[29230, 7711090]` and `[30280, 8438000]`) gives `7,740,320 + 8,468,280 = 16,208,600` total individuals and `29,230 + 30,280 = 59,510` severe outcomes, reproducing `47.8%` (`47.754%`) and `52.2%` (`52.246%`) at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-booster-sex` (contingency). Summing the Table 2 sex rows (`[12650, 6517050]` and `[13450, 7293240]`) gives `6,529,700 + 7,306,690 = 13,836,390` total individuals and `12,650 + 13,450 = 26,100` severe outcomes, reproducing `47.2%` (`47.192%`) and `52.8%` (`52.808%`) at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-arr-age80` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of `3.45` and `3.75` is `3.5969`, matching the printed `3.60` at 2 decimal places. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-arr-risk5` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of `9.07` and `9.97` is `9.5094`, matching the printed `9.51` at 2 decimal places. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1 and Table 2 counts are rounded to the nearest 10 in accordance with Trusted Research Environment statistical disclosure control. For sex rows, those rounded counts still sum exactly to the stated cohort and event totals (`16,208,600` / `59,510` and `13,836,390` / `26,100`). Across 57 Table 3 adjusted rate ratios (`Time since vaccination`, `Sex`, `Age`, `Ethnicity`, `BMI`, and `History of SARS-CoV-2 infection`), independent log-scale midpoint checks confirmed agreement within `0.02` across every printed estimate.

## Falsification Checks & Alternative Explanations

Other Table 1 and Table 2 marginal sums (such as the eight age strata and six deprivation strata) were checked for disclosure-rounding drift. In Table 1, the eight age categories sum to `16,208,620` (`+20` vs `16,208,600`) and `59,490` events (`-20` vs `59,510`), and in Table 2 the eight age categories sum to `13,836,390` and `26,090` events (`-10` vs `26,100`). These small `±10` to `±20` differences across 8-category sums are expected arithmetic consequences of rounding each individual cell to the nearest 10 (`±5` per cell) rather than data errors.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four verified checks in Table 1, Table 2, and Table 3 plus the cross-table sum and log-CI checks noted above. Individual-nation Poisson regressions, fixed-effect inverse-variance meta-analyses, and person-year rate denominators rely on restricted TRE electronic health records that cannot be accessed or re-executed publicly.
