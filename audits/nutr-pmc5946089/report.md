# Audit Report: Effect of generalised access to early diagnosis and treatment and targeted mass drug administration on Plasmodium falciparum malaria in Eastern Myanmar: an observational study of a regional elimination programme

- Work ID: `nutr-pmc5946089`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30792-x`
- PMCID: `PMC5946089`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the observational evaluation by Landier et al. published in The Lancet on May 12, 2018 (DOI 10.1016/s0140-6736(18)30792-x) of community-based malaria posts and targeted mass drug administration (MDA) across four townships in Kayin State, eastern Myanmar (1222 malaria posts, 50 hotspot MDAs). The sole canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc5946089`), whose SHA-256 hash is recorded in `source_snapshot.json`.

All values checked come from the JATS XML text and Tables 1 to 4. This is an observational programme evaluation without clinical trial registration; no appendix PDF or figure images were read.

## Audited Claims & Verbatim Quotes

Four claims across Tables 2, 3, and 4 were tested:

1. Table 2 Myawaddy *P. falciparum* cumulative incidence (`table-wrap[@id='tbl2']`): "Myawaddy 520/35 163 14·8 (13·5–16·1) 117/50 717 2·3 (1·9–2·8) 18/56 679 0·3 (1·2–0·5) 98%"
2. Table 3 *P. falciparum* Hotspot before MDA IRR (`table-wrap[@id='tbl3']`): "Hotspot before MDA * 2·69 1·80–4·04 <0·0001 1·87 1·32–2·67 <0·0001 Hotspot after MDA *"
3. Table 3 *P. falciparum* Hotspot after MDA IRR (`table-wrap[@id='tbl3']`): "Hotspot after MDA * 0·50 0·31–0·80 <0·0001 0·48 0·32–0·73 <0·0001 Duration of malaria"
4. Table 4 K13 molecular resistance counts (`table-wrap[@id='tbl4']`): "K13 wild type 101/258 39% (33–45) 29/81 36% (25–47) 119/292 41% (35–47) 249/631 39% (36–43) K13 propeller mutants 157/258 61% (55–67) 52/81 64% (53–75) 173/292 59% (53–65) 382/631 61% (57–64)"

The Statistical analysis section (`sec[@id='cesec90']`) specifies Poisson 95% CIs for incidence rates ("Incidence rates (cases per 1000 population per unit of time) and Poisson 95% CIs were calculated from weekly malaria post reports.") and a generalised additive multilevel mixed negative binomial model for IRRs ("A generalised, additive, multilevel, mixed negative binomial model was used to measure the effect on village-level incidence of P falciparum of early diagnosis and treatment, mass drug administration, and the coverage of early diagnosis").

## Deterministic Forensic Verification

Four kernel checks were run:

1. `chk-t2-myawaddy-ci-inversion` (table_ratio_and_subgroup). In Table 2, Myawaddy's May 2016 to April 2017 *P. falciparum* row reports `18/56 679` cases per person-years and an incidence rate of `0.3 (95% CI 1.2-0.5)` per 1000/year. The lower bound `1.2` is greater than both the point estimate `0.3` and the upper bound `0.5`. Recomputing the exact Poisson 95% CI for 18 events over 56.679 thousand person-years gives `0.188-0.502` (`0.2-0.5`), confirming `1.2` is a typographical error for `0.2`. Verdict: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.
2. `chk-t3-irr-pf-hotspot-before` (table_ratio_and_subgroup). Table 3 *P. falciparum* Hotspot before MDA prints `IRR 2.69 (95% CI 1.80-4.04)`, yielding geometric midpoint `2.6967`, consistent with `2.69`. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-irr-pf-hotspot-after` (table_ratio_and_subgroup). Table 3 *P. falciparum* Hotspot after MDA prints `IRR 0.50 (95% CI 0.31-0.80)`, yielding geometric midpoint `0.4980`, matching `0.50`. Verdict: REPRODUCED_CLEAN.
4. `chk-t4-k13-mutants-by-year` (contingency). Table 4 K13 wild-type and propeller-mutant counts (`101/258`, `157/258`; `29/81`, `52/81`; `119/292`, `173/292`) sum exactly to `249 + 382 = 631` and reproduce all eight percentages (`39%`, `61%`, `36%`, `64%`, `41%`, `59%`, `39%`, `61%`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Replacing `1.2` with `0.2` in Table 2 restores monotonicity (`0.2 <= 0.3 <= 0.5`) and matches the exact Garwood Poisson bounds (`0.188-0.502`) as well as the `98%` crude decrease from Year 1 (`14.8` to `0.3`, exact `97.85%`). Across all 17 IRRs in Table 3 and text, every geometric midpoint lies within `0.0073` of the printed IRR.

Three uncounted minor discrepancies were also observed: (a) in the Abstract Findings, Hotspot before MDA is summarised as `IRR 2.7, 95% CI 1.8-4.4`, whereas Table 3 prints `2.69 (1.80-4.04)` (`4.4` instead of `4.0`); (b) in Table 4, 2014 *R539T* `1/258` (`0.388%`) is printed as `0.3%` (truncation rather than rounding to `0.4%`); and (c) Table 2 township cases sum to `9442` *P. falciparum* and `16 207` *P. vivax* versus `10 791` and `17 490` in Results prose, which cannot be resolved without the supplementary appendix because Methods state missing weekly reports were omitted from incidence tables.

## Falsification Checks & Alternative Explanations

In Table 3, `Hotspot after MDA` duration of malaria post activity shows `IRR 0.99 (0.92-1.06)` with `p < 0.0001`. Table 3's footnote explicitly states that "p values correspond to the inclusion of the three-category variable," explaining why a null-spanning subgroup slope shares the omnibus category p value. For Myawaddy `0.3 (1.2-0.5)`, no statistical method or rounding convention can produce a lower confidence limit above both the point estimate and upper limit.

## Limitations & Scope of Verdict

This audit verified Table 2 incidence rates, Table 3 IRRs, and Table 4 resistance counts. It did not re-fit the negative binomial GAM from village-level weekly records or examine the supplementary appendix. Because the confirmed error is a single-cell typographical inversion in Table 2, the core conclusions on malaria post scale-up and hotspot MDA remain supported.
