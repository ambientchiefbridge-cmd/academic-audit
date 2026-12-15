# Audit Report: Effects, equity, and cost of school-based and community-wide treatment strategies for soil-transmitted helminths in Kenya: a cluster-randomised controlled trial

- Work ID: `clin-pmc6525786`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32591-1`
- PMCID: `PMC6525786`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the TUMIKIA cluster-randomised controlled trial in Kwale County, Kenya, comparing annual school-based deworming against annual and biannual community-wide albendazole treatment across 120 community clusters (40 per arm), published in The Lancet (DOI 10.1016/s0140-6736(18)32591-1). Canonical sources are the JATS XML full text (`pmc_pmc6525786`) and ClinicalTrials.gov record NCT02397772 (`ctgov_nct02397772`), SHA-256 verified in `source_snapshot.json`.

The primary outcome was community hookworm prevalence assessed via repeat cross-sectional surveys at 12 and 24 months using generalised estimating equations with Huber-White robust standard errors.

## Audited Claims & Verbatim Quotes

Audited items cover Table 1 baseline survey participant sex counts (`n=22 788`), Table 3 24-month hookworm prevalence counts (`972 of 7058`, `597 of 7446`, `453 of 7281`) and percentages (`13·8%`, `8·0%`, `6·2%`), three primary 24-month hookworm risk ratios (`0·59 (0·42 to 0·83)`, `0·46 (0·33 to 0·63)`, and adjusted `0·48 (0·41 to 0·57)`), and NCT02397772 trial registration alignment.

## Deterministic Forensic Verification

Six deterministic checks were executed:

1. `chk-t1-participants-sex` (contingency). Male and female participant counts sum to 7433, 7583, and 7772 across the three arms (grand total 22 788), and all six one-decimal percentages (40.6%, 59.4%, 40.5%, 59.5%, 39.9%, 60.1%) reproduce exactly. Verdict: REPRODUCED_CLEAN.
2. `chk-t3-hookworm-24m-counts` (contingency). 24-month hookworm positive counts (972 of 7058, 597 of 7446, 453 of 7281; total 21 785) reproduce the printed community prevalence percentages (13.8%, 8.0%, 6.2%) at one decimal. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-hookworm-24m-annual-rr` (table_ratio_and_subgroup). Unadjusted 24-month annual community-wide RR 0.59 (95% CI 0.42 to 0.83) yields geometric midpoint 0.5904, matching 0.59 at two decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-hookworm-24m-biannual-rr` (table_ratio_and_subgroup). Unadjusted 24-month biannual community-wide RR 0.46 (95% CI 0.33 to 0.63) yields geometric midpoint 0.4560, inside rounding bounds. Verdict: REPRODUCED_CLEAN.
5. `chk-t3-hookworm-24m-biannual-adj-rr` (table_ratio_and_subgroup). Adjusted 24-month biannual community-wide RR 0.48 (95% CI 0.41 to 0.57) yields geometric midpoint 0.4834, inside rounding bounds. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct02397772` (registry_diff). NCT02397772 was submitted on 2015-03-19 (concurrent with the March 18, 2015 baseline survey start), registers Prevalence of hookworm in community members at 24 months, and records ACTUAL enrollment 21 761 versus 21 785 respondents at 24 months (ratio 1.0011). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All six checks verify exact arithmetic conservation on printed margins, log-scale CI midpoints, and registry records. Screening all 12 prevalence entries and all 16 unadjusted and adjusted risk ratios in Table 3 confirmed exact percentage rounding and symmetric log-scale confidence bounds throughout.

## Falsification Checks & Alternative Explanations

In Table 1, baseline hookworm prevalence counts (`1187/6396 = 18.6%`, `1168/6523 = 17.9%`, `1396/6765 = 20.6%`; total `19 684`) also match Table 1 percentages. In NCT02397772, the enrollment figure of 21 761 reflects the cross-sectional endline survey sample (`21 785` in Table 3, ratio `1.0011`), while the baseline survey included `22 788` participants (`19 684` with stool data).

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict is restricted to the six verified checks and does not re-estimate GEE or zero-inflated negative binomial models from cluster microdata or audit the economic cost ingredients. One minor typographical error was observed in Table 2 but not counted: Round 3 school-aged children treated at home in the annual community-wide arm prints `21·4% (18·6–84·2)`, where the upper confidence limit `84·2` appears to be a digit transposition of `24·2`.
