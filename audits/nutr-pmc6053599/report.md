# Audit Report: Causes and incidence of community-acquired serious infections among young children in south Asia (ANISA): an observational cohort study

- Work ID: `nutr-pmc6053599`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31127-9`
- PMCID: `PMC6053599`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Aetiology of Neonatal Infection in South Asia (ANISA) observational cohort study published in The Lancet (DOI `10.1016/s0140-6736(18)31127-9`, PMCID `PMC6053599`), tracking `63 114` registered livebirths across five sites in Bangladesh, India, and Pakistan. Because ANISA is an observational surveillance cohort study rather than an interventional trial, no clinical trial registration applies. The canonical anchor is the PMC JATS XML full text (`pmc_pmc6053599`), whose SHA-256 hash is recorded in `source_snapshot.json`.

The JATS XML contains five tables (Tables 1–5) and three figures. All audited values derive from the printed XML tables and Results text; no figure image or external appendix PDF was read. Credible intervals (`95% CrI`) in Table 5 and Results come from a Bayesian partially latent class model and were not subjected to frequentist symmetry assumptions.

## Audited Claims & Verbatim Quotes

Four checks were anchored with exact verbatim locators in `proof.json`:

1. Table 3 (`tbl3`) Group B streptococcus row: `No. = 6`, `Died = 2 (66%)`.
2. Table 3 (`tbl3`) *Klebsiella* spp row: `No. = 17`, `Age <72 h at culture (%) = 6 (86%)`.
3. Table 3 (`tbl3`) Gram-positive and Gram-negative summary rows: `Gram positive All 36 ... 7 (19%)` and `Gram negative All 66 ... 23 (35%)`.
4. Table 4 (`tbl4`) respiratory syncytial virus nasopharyngeal/oropharyngeal detection: `402 (8%)` of `5209` symptomatic vs `25 (1%)` of `1893` healthy babies, odds ratio `6·3 (4·2–9·4)`.

## Deterministic Forensic Verification

Four checks were executed using `contingency` and `table_ratio_and_subgroup`:

1. `chk-t3-gbs-died-pct` (`contingency`): Group B streptococcus lists `6` isolates and `2` deaths, printed as `2 (66%)`. Across the six Gram-positive rows (`1 + 11 + 6 + 12 + 1 + 5 = 36`), deaths sum to `1 + 0 + 2 + 1 + 1 + 2 = 7`, matching the Gram-positive `All` row `7 (19%)`. Thus all `6` Group B streptococcus isolates belong to the mortality denominator, giving `2/6 = 33.33%` (`33%`) rather than `66%` (a 33 percentage-point discrepancy). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t3-klebsiella-age-pct` (`contingency`): *Klebsiella* spp lists `17` isolates and `6` early-onset (`<72 h`) cultures, printed as `6 (86%)`. Across all 13 Gram-negative rows (`6 + 2 + 1 + 1 + 3 + 21 + 17 + 1 + 5 + 1 + 3 + 2 + 3 = 66`), `<72 h` counts sum to `3 + 1 + 1 + 0 + 0 + 9 + 6 + 0 + 0 + 1 + 1 + 0 + 2 = 24`, matching the Gram-negative `All` row `24 (36%)`. Thus all `17` *Klebsiella* spp isolates belong to the `<72 h` denominator, giving `6/17 = 35.29%` (`35%`) rather than `86%` (a 51 percentage-point discrepancy, consistent with dividing `6` by `7`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t3-gram-pos-neg-died` (`contingency`): Comparing Gram-positive (`7/36 = 19%`) and Gram-negative (`23/66 = 35%`) mortality totals reproduces the printed `102` total isolates, `30` deaths (`29%`), and both percentages cleanly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t4-rsv-or` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): The geometric midpoint of `4.2` and `9.4` is `6.283`, matching `6·3` within rounding. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 3, the only disclosed missing-data footnote (`* Two babies had missing values for gestational age`) applies exclusively to gestational age (`Gestational age <37 weeks*`), not to `Age <72 h` or `Died`. Furthermore, if any denominator smaller than `6` were used for Group B streptococcus deaths, `2/3` is `66.7%` (which rounds to `67%`, or truncates to `66%`) and `2/4` is `50%`, whereas the subtotal row `7 (19%)` requires all `36` Gram-positive isolates in the denominator. Similarly, for *Klebsiella* spp, `6/7 = 85.7%` (`86%`), whereas the Gram-negative subtotal `24 (36%)` confirms `66` isolates (`17` *Klebsiella*) in the `<72 h` denominator.

Three additional uncounted narrative discrepancies were observed in the Results text. First, Results paragraph 2 reports that pSBI incidence "was notably higher in the first 3 days of life than in the remaining follow-up period (`55·8 per 1000 livebirths vs 39·6 per 1000 livebirths`), which is equivalent to an increase in incidence density rate of roughly `13·5` times." In Table 1 and Table 2, however, early onset (`<3` days) is `2498` episodes (`39·6` per 1000 livebirths) and late onset (`3–59` days) is `3524` episodes (`55·8` per 1000 livebirths); the text transposed the two cumulative incidence values while computing the daily rate ratio (`(39.6/3) / (55.8/57) = 13.5`) from the correct ordering. Second, Results paragraph 5 prints `1302 (47%)` respiratory samples positive for multiple targets out of `5209` tested (`25.0%`) or `3907` positive (`33.3%`). Third, Results paragraph 10 writes that the RSV-attributed proportion was "greater among babies who died than among those who survived (`2·1% ... vs 6·7%`)", reversing the inequality direction.

## Falsification Checks & Alternative Explanations

We checked Table 3 footnotes for missing-outcome exclusions, antibiotic-susceptibility sub-denominators, and polymicrobial counts (`‡`, `¶`, `‖`, `**`), confirming that none affect `Group B streptococcus` mortality or `Klebsiella` spp `<72 h` counts. Notably, Table 3's susceptibility column prints `75%` for `50/66` (`75.8%`), `16/21` (`76.2%`), and `13/17` (`76.5%`), consistent with truncation or untested isolates and not counted as an error. All Table 4 odds ratios pass log-scale CI midpoint checks.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict is strictly scoped to the two confirmed Table 3 percentage discrepancies (`2 [66%]` out of `6` and `6 [86%]` out of `17`). As stated in `what_still_stands`, the primary Bayesian partially latent class estimates in Table 5 and overall culture-confirmed incidence and antibiotic susceptibility (`85/102`, `83%`) are unaffected.
