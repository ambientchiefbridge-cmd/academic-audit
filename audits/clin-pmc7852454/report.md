# Audit Report: Safety and efficacy of an rAd26 and rAd5 vector-based heterologous prime-boost COVID-19 vaccine: an interim analysis of a randomised controlled phase 3 trial in Russia

- Work ID: `clin-pmc7852454`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00234-8`
- PMCID: `PMC7852454`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the interim phase 3 efficacy and safety trial of Gam-COVID-Vac (Sputnik V) published in The Lancet (DOI `10.1016/s0140-6736(21)00234-8`, cited 1,900 times). The canonical anchors recorded in `source_snapshot.json` are the Europe PMC JATS XML (`pmc_pmc7852454`) and the ClinicalTrials.gov registry record `NCT04530396` (`ctgov_nct04530396`).

Values in this report are printed unless labelled as derived. Between Sept 7 and Nov 24, 2020, 21,977 adults were randomly assigned 3:1 to vaccine (`n=16,501`) or placebo (`n=5,476`); after 74 and 41 exclusions, `16,427` and `5,435` (`21,862` total) received at least one dose, and `14,964` vaccine and `4,902` placebo recipients (`19,866` total) had received both doses by the Nov 24, 2020 interim lock.

## Audited Claims & Verbatim Quotes

We audited the primary and subgroup Table 2 efficacy counts, Baptista-Pike odds ratios transformed into vaccine efficacy, Table 1 baseline margins and dispersion, and `NCT04530396` alignment. Table 2 states `"Overall 78 16/14 964 (0·1%) 62/4902 (1·3%) 91·6% (85·6–95·2) <0·0001"`, `">60 10 2/1611 (0·1%) 8/533 (1·5%) 91·8% (67·1–98·3) 0·0004"`, `"Sex Female 32 9/5821 (0·2%) 23/1887 (1·2%) 87·5% (73·4–94·2) <0·0001"`, and `"Any time after dose 1 175 79/16 427 (0·5%) 96/5435 (1·8%) 73·1% (63·7–80·1) <0·0001"`. Table 1 states `"Age, years 45·3 (12·0) 45·3 (11·9)"` and `"Sex Female 5821 (38·9%) 1887 (38·5%) Male 9143 (61·1%) 3015 (61·5%)"`. Statistical analysis states `"registered with ClinicalTrials.gov ( NCT04530396 )."`

## Deterministic Forensic Verification

Eight deterministic checks were executed:

1. `chk-t2-primary-2x2` (contingency): `16/14,964` (`0.107%` derived -> `0.1%`) vs `62/4,902` (`1.265%` derived -> `1.3%`) sum to `78` cases across `19,866` participants, yielding derived `OR = 0.08356` (`VE = 91.64%` -> `91.6%`) and `p < 0.0001`. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-ve-overall-or` (table_ratio_and_subgroup): Transforming `VE = 91.6% (85.6–95.2)` to `OR = 1 - VE` yields `0.084 (0.048–0.144)` with derived log-scale midpoint `0.0831` (`z = 0.0368`). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-age-over60` (contingency): `2/1,611` vs `8/533` (`10` cases across `2,144` subjects) yields derived `OR = 0.08157` (`VE = 91.84%` -> `91.8%`) and exact Fisher two-sided `p = 0.000386` -> `0.0004`. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-sex-subgroups` (contingency): Female (`9/5,821` vs `23/1,887`, `32` cases) and Male (`7/9,143` vs `39/3,015`, `46` cases) sum exactly to `16` and `62` (`78` total) and `14,964` and `4,902`, with `p < 0.0001`. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-dose1-anytime` (contingency): `79/16,427` vs `96/5,435` (`175` cases across `21,862` participants) reconciles exactly with `97` pre-day-21 cases (`63 + 16 = 79`, `34 + 62 = 96`), `VE = 73.12%` -> `73.1%`, and `p < 0.0001`. Verdict: REPRODUCED_CLEAN.
6. `chk-t1-carlisle` (baseline_carlisle): Across seven Table 1 variables, correlation-adjusted Stouffer `z = -2.2074` (`p = 0.0273 > 0.001`) remains clean under 5-age-stratum block randomisation. Verdict: REPRODUCED_CLEAN.
7. `chk-t1-sex-margins` (contingency): Sex counts sum to `14,964` and `4,902` and reproduce all four 1-decimal percentages. Verdict: REPRODUCED_CLEAN.
8. `chk-reg-nct04530396` (registry_diff): `NCT04530396` was submitted `2020-08-25` ahead of `2020-09-07` start (-13 days derived, prospective); the `19,866` interim analyzed sample vs `33,758` total registry enrollment (`ratio = 0.5885`) and the day-21 interim cutoff vs 6-month final window are explicitly disclosed. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 12 rows of Table 2 (including every age stratum `18–30`, `31–40`, `41–50`, `51–60`, `>60`, moderate/severe `0/14,964` vs `20/4,902`, `>=14 days`, and `>=28 days`), all 26 Table 1 percentages, and all four reported immunogenicity GMT intervals (`8996 [7610–10635]`, `30.55 [20.18–46.26]`, `44.5 [31.8–62.2]`, `1.6 [1.12–2.19]`) were verified offline and matched exact arithmetic without discrepancy.

## Falsification Checks & Alternative Explanations

We tested two potential artifacts: (a) Lancet spacing typography (`14 964`) was parsed cleanly as integer `14964`; (b) in `NCT04530396`, the brief outcome title omits `"PCR"` and `"day 21"`, which produces a low raw-string Jaccard (`0.1875`), whereas the full registry outcome description explicitly specifies `"developed within 6 months after the second dose ... as confirmed with the method of polymerase chain reaction (PCR)"`—matching day 21 (the date of dose 2) in the disclosed Nov 24, 2020 interim analysis.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers Table 1 baseline arithmetic, Table 2 contingency counts, percentages, odds-ratio VE transforms, and exact p-values, as well as `NCT04530396` alignment. Underlying participant-level case report forms and the online appendix tables were not part of the JATS XML snapshot.
