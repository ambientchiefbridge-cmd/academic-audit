# Audit Report: Effect of ten-valent pneumococcal conjugate vaccine on invasive pneumococcal disease and nasopharyngeal carriage in Kenya: a longitudinal surveillance study

- Work ID: `nutr-pmc6548991`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)33005-8`
- PMCID: `PMC6548991`
- Journal: The Lancet (2019)

## Target Work & Canonical Source Anchors

The target paper evaluates the direct and indirect population impact of introducing ten-valent pneumococcal conjugate vaccine (PCV10) in Kenya in January 2011 using 18 years of hospital-linked invasive pneumococcal disease (IPD) surveillance (`1999-2016`) and annual cross-sectional nasopharyngeal carriage surveys (`2009-2016`) in the Kilifi Health and Demographic Surveillance System (KHDSS). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc6548991`, SHA-256 recorded in `source_snapshot.json`). As an observational population surveillance study, it has no clinical trial registration identifier. All numeric checks come from Tables 1, 2, and 3 and the Methods and Results text; no values were digitized from Figures 1 or 2.

## Audited Claims & Verbatim Quotes

Six claims spanning Table 1, Table 2, and Table 3 were anchored verbatim from `pmc_pmc6548991`:

1. Table 2 prevaccine non-PCV10 IPD incidence in infants `<2 months` (`n=12`): `"IPD caused by serotypes not in PCV10 <2 months 12 67·0 (34·3-17·0)"`.
2. Table 2 postvaccine non-PCV10 IPD incidence in infants `<2 months` (`n=1`): `"1 7·9 (0·2-4·0)"`.
3. Table 2 adjusted incidence rate ratio (IRR) for PCV10-type IPD in children `<5 years`: `"0·08 (0·03-0·22)"`.
4. Table 2 adjusted IRR for PCV10-type IPD in children `5-14 years`: `"0·26 (0·11-0·59)"`.
5. Table 1 case-fatality comparison among IPD episodes in children `<5 years`: `"Died during the episode 70 (17%) 11 (32%) 0·03"`.
6. Table 3 age-standardised adjusted prevalence ratio for vaccine-type carriage in children `<5 years`: `"0·26 (0·19-0·35)"`.

## Deterministic Forensic Verification

Two checks confirmed mathematical interval impossibilities (`REGRESSION_CI_STAT_IMPOSSIBILITY`), while four sibling checks across Tables 1, 2, and 3 returned `REPRODUCED_CLEAN`:

1. `chk-t2-nonpcv10-lt2m-prevaccine` (`REGRESSION_CI_STAT_IMPOSSIBILITY`): The printed incidence `67.0` per 100 000 has a printed 95% CI of `(34.3-17.0)`. The upper bound `17.0` is lower than both the lower bound `34.3` and the point estimate `67.0`.
2. `chk-t2-nonpcv10-lt2m-postvaccine` (`REGRESSION_CI_STAT_IMPOSSIBILITY`): The printed incidence `7.9` per 100 000 has a printed 95% CI of `(0.2-4.0)`. The point estimate `7.9` exceeds the printed upper bound `4.0`.
3. `chk-t2-irr-pcv10-lt5y` (`REPRODUCED_CLEAN`): Adjusted IRR `0.08 (0.03-0.22)` reproduces the geometric midpoint `0.0812`.
4. `chk-t2-irr-pcv10-5to14y` (`REPRODUCED_CLEAN`): Adjusted IRR `0.26 (0.11-0.59)` reproduces the geometric midpoint `0.255`.
5. `chk-t1-died-lt5y` (`REPRODUCED_CLEAN`): `70/401` (`17.46%` -> `17%`) vs `11/34` (`32.35%` -> `32%`) yields uncorrected Pearson chi-square `p=0.032`, matching printed `0.03`.
6. `chk-t3-pr-vt-lt5y` (`REPRODUCED_CLEAN`): Adjusted prevalence ratio `0.26 (0.19-0.35)` reproduces the geometric midpoint `0.258`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exhaustive exact Poisson confidence-interval checks across all incidence cells in Table 2 identify the exact mechanism of both defects. In the prevaccine `<2 months` row, three categories share the same underlying infant person-time denominator: `43` all-serotype cases at `240.2` per 100 000 imply `17 902` person-years; `31` PCV10-type cases at `173.2` per 100 000 imply `17 898` person-years; and `12` non-PCV10 cases at `67.0` per 100 000 imply `17 910` person-years (with `31 + 12 = 43` exact). Under an exact Poisson interval for `n=12` events (`chi2.ppf(0.025, 24)/2 = 6.201` and `chi2.ppf(0.975, 26)/2 = 20.962`), the 95% CI around `67.0` is `34.6-117.0`, showing that printed `17·0` omits the leading digit `1` from `117·0`. In the postvaccine `<2 months` row, `n=1` non-PCV10 case (`7.9` per 100 000) is the exact same `n=1` case printed eight rows above in the any-serotype row as `7·9 (0·2-44·0)`, and exact Poisson bounds for `n=1` give `0.2-44.0`, showing that printed `4·0` omits the leading digit `4` from `44·0`. Neither typographical omission affects the corresponding crude (`0.12 [0.02-0.94]`) or adjusted (`0.26 [0.02-3.45]`) IRRs in the same row, both of which reproduce cleanly.

## Falsification Checks & Alternative Explanations

We checked Table 1, Table 2, and Table 3 footnotes and Methods; no alternative interval construction explains an upper bound below the lower bound and point estimate. Across all `20` Table 1 rows (`p`-values and percentages), all `29` estimable Table 2 IRRs, all `18` Table 3 prevalence ratios, and all remaining `23` incidence-rate CIs in Table 2, every other estimate reproduced cleanly. One minor formatting irregularity was noted without counting: `<5 years` postvaccine any-serotype IPD prints `15·3 (10·6- 21·40)` with an extra space and trailing zero.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict is strictly confined to the two impossible upper 95% CI bounds in the `<2 months` non-PCV10 IPD row of Table 2 and carries `does_not_affect_headline` impact. Every headline finding regarding PCV10-type IPD reductions, indirect herd protection in unvaccinated age groups, absence of statistically significant serotype-replacement disease, and nasopharyngeal carriage changes stands completely intact.
