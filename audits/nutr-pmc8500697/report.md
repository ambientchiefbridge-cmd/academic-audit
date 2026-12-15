# Audit Report: Global prevalence and burden of depressive and anxiety disorders in 204 countries and territories in 2020 due to the COVID-19 pandemic

- Work ID: `nutr-pmc8500697`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02143-7`
- PMCID: `PMC8500697`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Global Burden of Diseases, Injuries, and Risk Factors Study (GBD) 2020 analysis of major depressive disorder and anxiety disorders during the COVID-19 pandemic (DOI `10.1016/s0140-6736(21)02143-7`, PMCID `PMC8500697`). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc8500697`), with its SHA-256 hash recorded in `source_snapshot.json`. The paper synthesizes 48 general-population studies with pre-pandemic baselines (46 for major depressive disorder and 27 for anxiety disorders) using MR-BRT meta-regressions and DisMod-MR 2.1.

## Audited Claims & Verbatim Quotes

Four sets of claims across the Abstract and Tables 1 to 3 were audited:

1. Table 2 (`.//table-wrap[@id='tbl2']`), row `"Mean or midpoint age"`: `"-0·007 (-0·0009 to -0·0006) 0·0001"` for major depressive disorder and `"-0·003 (-0·005 to -0·0002) 0·0001"` for anxiety disorders.
2. Abstract (`.//abstract`): `"younger age groups were more affected than older age groups (-0·007 [-0·009 to -0·006; p=0·0001] for major depressive disorder, -0·003 [-0·005 to -0·002; p=0·0001]"`.
3. Table 1 (`.//table-wrap[@id='tbl1']`), row `"Daily SARS-CoV-2 infection rate *"`: `"18·1 (7·9 to 28·3) 0·0005"` for major depressive disorder.
4. Table 3 (`.//table-wrap[@id='tbl3']`), row `"Global"`: `"2470·5 (2143·5-2870·7) 682·4 (574·1-807·2) 3152·9 (2722·5-3654·5)"` per 100,000 population.

## Deterministic Forensic Verification

Four deterministic checks were run:

1. `chk-t2-age-mdd` (`regression_consistency`): Checking `beta = -0.007` against Table 2 bounds `ci_low = -0.0009`, `ci_high = -0.0006` confirms `REGRESSION_CI_STAT_IMPOSSIBILITY` (`point_estimate_outside_ci`). The printed point estimate `-0.007` lies strictly outside `[-0.0009, -0.0006]`.
2. `chk-t1-infection-mdd-reg` (`regression_consistency`): Checking `beta = 18.1` against `7.9` to `28.3` with implied `SE = 5.2041` confirms exact symmetry and containment (`REPRODUCED_CLEAN`).
3. `chk-t1-infection-mdd-nhst` (`nhst`): Recomputing the normal-approximation p value from `z = 18.1 / 5.2041 = 3.4780` gives `p = 0.000505`, matching the printed `p = 0.0005` (`REPRODUCED_CLEAN`).
4. `chk-t3-global-mdd` (`regression_consistency`): Checking `3152.9` against `[2722.5, 3654.5]` confirms interval containment, and `2470.5 + 682.4 = 3152.9` (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Comparing Table 2 with the Abstract reveals an exact 10-fold decimal shift in Table 2's age uncertainty bounds: `-0.0009 to -0.0006` in Table 2 versus `-0.009 to -0.006` in the Abstract. A companion 10-fold shift appears in the adjacent anxiety disorders column of Table 2, which prints `-0.003 (-0.005 to -0.0002)` (`p = 0.0001`) while the Abstract prints `-0.003 [-0.005 to -0.002]`. Because `-0.003` still lies inside `[-0.005, -0.0002]`, that second cell does not trigger interval exclusion by itself, though its implied normal-approximation p value from `[-0.005, -0.0002]` would be `0.014` rather than the printed `0.0001`, whereas `[-0.005, -0.002]` yields `p = 0.00009`.

## Falsification Checks & Alternative Explanations

Table 2 footnotes were checked for any scaling or transformation specific to the age row; footnotes `*` and `†` apply only to human mobility and SARS-CoV-2 infection rate. Asymmetric Bayesian uncertainty intervals cannot account for a point estimate falling outside its own 2.5th to 97.5th posterior percentile bounds, and the Abstract directly provides the unshifted bounds. Also observed in Table 3 but not flagged: in the High-income super-region, baseline `3103.3` plus additional `840.1` equals `3943.4` versus printed `3943.3`, which is consistent with 1-decimal rounding of unrounded posterior means.

## Limitations & Scope of Verdict

This audit checks internal consistency of the published JATS XML tables and text. Underlying survey datasets and external GitHub modeling code were not re-executed. Because the Abstract reports the unshifted age bounds and the primary global prevalence and DALY calculations rely on the underlying posterior simulation draws rather than the Table 2 display string, `headline_finding_impact` is `does_not_affect_headline`.
