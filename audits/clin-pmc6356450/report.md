# Audit Report: Enteral lactoferrin supplementation for very preterm infants: a randomised placebo-controlled trial

- Work ID: `clin-pmc6356450`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32221-9`
- PMCID: `PMC6356450`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the ELFIN multicentre randomised placebo-controlled trial of enteral bovine lactoferrin versus sucrose in very preterm infants across 37 UK neonatal units, published in The Lancet in February 2019 (DOI `10.1016/s0140-6736(18)32221-9`, PMCID `PMC6356450`). The canonical source anchored in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc6356450`). Between May 7, 2014, and Sept 28, 2017, 2203 infants were recruited; after excluding four infants with unconfirmed or withdrawn consent, 1098 infants in the lactoferrin group and 1101 in the control group were retained in modified intention-to-treat analyses, with primary outcome data available for 2182 infants (1093 lactoferrin, 1089 control). The trial was prospectively registered with ISRCTN (`ISRCTN88261002`, registered June 13, 2013, prior to May 2014 enrollment).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact spans in the JATS XML:

1. Table 1 baseline continuous variables (`.//table-wrap[@id='tbl1']`): birthweight, mother's age, infant admission temperature, and worst base excess across `1098` lactoferrin and `1101` control infants.
2. Table 2 primary outcome counts (`.//table-wrap[@id='tbl2']`): `"Microbiologically confirmed or clinically suspected late-onset infection 316/1093 (29%) 334/1089 (31%)"`.
3. Table 2 primary adjusted risk ratio (`.//table-wrap[@id='tbl2']`): `"0·95 (0·86 to 1·04) 0·233"`.
4. Table 2 all-cause mortality adjusted risk ratio (`.//table-wrap[@id='tbl2']`): `"All-cause mortality 71/1076 (7%) 68/1076 (6%) 1·04 (0·69 to 1·59) 1·05 (0·66 to 1·68) 0·782"`.

## Deterministic Forensic Verification

All four deterministic checks reproduced cleanly:

1. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across four baseline continuous variables, the correlation-adjusted Carlisle-Stouffer statistic is `z = 1.0011` (`p = 0.3168`), showing no baseline distribution anomaly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-primary-infection` (`contingency`): Primary outcome counts (`316/1093 = 28.91%`, printed `29%` in Table 2 and `28.9%` in Results; `334/1089 = 30.67%`, printed `31%` in Table 2 and `30.7%` in Results) sum to `2182` and reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-primary-rr` (`table_ratio_and_subgroup`): The adjusted primary risk ratio `0.95 (95% CI 0.86 to 1.04)` matches its log-scale geometric midpoint (`0.946`, asymmetry `z = 0.0928`) and is consistent with `p = 0.233`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-mortality-rr` (`table_ratio_and_subgroup`): The adjusted all-cause mortality risk ratio `1.05 (99% CI 0.66 to 1.68)` matches its log-scale geometric midpoint (`1.053`, asymmetry `z = 0.0157`) and is consistent with `p = 0.782`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 1, birthweight strata sum cleanly to the full modified intention-to-treat denominators (`8 + 172 + 254 + 268 + 199 + 197 = 1098` in lactoferrin; `7 + 172 + 244 + 255 + 199 + 224 = 1101` in control), and gestational age strata likewise sum to `1098` and `1101`. Across Table 2, every adjusted binary risk ratio (microbiologically confirmed infection `1.05 [0.87 to 1.26]`, necrotising enterocolitis `1.13 [0.68 to 1.89]`, severe ROP `0.89 [0.62 to 1.28]`, BPD `1.01 [0.90 to 1.13]`, and composite morbidity/mortality `1.01 [0.94 to 1.08]`) exhibits clean log-scale symmetry around its reported 99% confidence bounds.

## Falsification Checks & Alternative Explanations

We scanned all `n/N (%)` cells across Tables 1–3 and verified missingness denominators. Footnotes in Tables 1–3 explicitly explain that whenever `N` differs from `1098` or `1101`, values were missing for those infants (for example, `1076` evaluated for all-cause mortality and `1023/1027` for BPD at 36 weeks' postmenstrual age, with `64` and `60` deaths before 36 weeks accounting for `1087` total). In the Summary (Abstract), `1089 [99.0]` of `1101` is printed where `1089/1101 = 98.91%`, a minor 0.09-percentage-point rounding discrepancy that does not recur in the Results or tables.

## Limitations & Scope of Verdict

This audit verifies published baseline distributions, categorical margin sums, and Poisson-regression risk-ratio confidence intervals in the JATS XML; individual participant feeding logs, probiotic post-hoc models, and quantile regressions for length of stay were not re-executed from raw case report forms. Within this scope, all checked values reproduce cleanly.
