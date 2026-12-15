# Audit Report: Efficacy of ChAdOx1 nCoV-19 (AZD1222) vaccine against SARS-CoV-2 variant of concern 202012/01 (B.1.1.7): an exploratory analysis of a randomised controlled trial

- Work ID: `clin-pmc8009612`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00628-0`
- PMCID: `PMC8009612`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is an exploratory post-hoc variant analysis of the UK phase 2/3 ChAdOx1 nCoV-19 vaccine trial (COV002), published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)00628-0`, PMCID `PMC8009612`, cited 641 times in the catalog). Canonical source anchors are the JATS XML full text (`pmc_pmc8009612`, SHA-256 `a68630f3d2de9d2f6323d11f16ff7d762dc6e721f6e45c5e32ba7c2f1d9084e1`) and ClinicalTrials.gov record `NCT04400838` (`ctgov_nct04400838`, SHA-256 `4ad405b815ad29bc6be7ed4c251402770d0a946bc21831cd760cc2a4cf11146b`).

## Audited Claims & Verbatim Quotes

Four claims were anchored and audited: (1) Table 1 case breakdown for `Primary symptomatic COVID-19` (`269` total cases split `59` vs `210` across four sequencing categories); (2) Table 1 case breakdown for `Any NAAT positive infection` (`520` total cases split `173` vs `347` across the same four categories); (3) Figure 6 live-virus microneutralisation `geometric mean ratio (Victoria vs B.1.1.7) is 8·9 (95% CI 7·2–11·0)`; and (4) registration alignment with `NCT04400838`.

## Deterministic Forensic Verification

1. `chk-t1-primary-symptomatic` (`contingency`): Row totals (`52, 95, 30, 92`) sum to `269`, column totals (`59` vaccine, `210` control) sum to `269`, and case-share percentages (`19%, 35%, 11%, 34%`) reproduce at zero decimal places (`19.33%, 35.32%, 11.15%, 34.20%`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-any-naat` (`contingency`): Row totals (`75, 144, 101, 200`) sum to `520`, column totals (`173` vaccine, `347` control) sum to `520`, and case-share percentages (`14%, 28%, 19%, 38%`) reproduce at zero decimal places (`14.42%, 27.69%, 19.42%, 38.46%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-gmr-victoria-b117` (`table_ratio_and_subgroup`): For the geometric mean ratio `8.9 (95% CI 7.2-11.0)`, the derived geometric midpoint is `8.899`, which rounds directly to `8.9` at one decimal place. Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct04400838` (`registry_diff`): `NCT04400838` was first submitted on 2020-05-12, 16 days prior to the 2020-05-28 start date. The registry enrollment of `10811` versus `8534` analyzed participants (ratio `0.7894`) and the B.1.1.7 variant focus are explicitly disclosed in the Title, Abstract, and Methods as a post-hoc exploratory analysis of the SD/SD and LD/SD seronegative efficacy cohorts. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also checked the vaccine efficacy percentages in Table 1 (`VE = 1 - RR`, where `RR` is estimated by robust Poisson regression) for log-scale symmetry of `1 - VE/100`. Across all 12 rows of Table 1 (e.g., B.1.1.7 primary symptomatic `70.4% [43.6 to 84.5]`, `1 - sqrt(0.564 * 0.155) = 70.43%`; other variants `81.5% [67.9 to 89.4]`, `1 - sqrt(0.321 * 0.106) = 81.55%`), every efficacy estimate matches the geometric midpoint on the risk-ratio scale within 0.08 percentage points.

## Falsification Checks & Alternative Explanations

In Table 1, the `Asymptomatic or unknown infection` block (`19+34+64+92 = 209`, split `97` vs `112`) also conserves margins identically, and `269 + 209 = 478` leaves `42` non-primary symptomatic cases (`520 - 478 = 42`), which footnote `§` explicitly explains as non-primary symptomatic cases (e.g., nausea or diarrhoea) included in `Any NAAT positive infection` (`520`) but not shown separately.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the Table 1 counts, geometric mean ratio, and `NCT04400838` alignment. Individual-participant Poisson regression inputs and sequencing lineage calls in the supplementary appendix were not re-executed.
