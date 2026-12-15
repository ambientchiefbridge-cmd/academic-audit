# Audit Report: Two-dose ChAdOx1 nCoV-19 vaccine protection against COVID-19 hospital admissions and deaths over time: a retrospective, population-based cohort study in Scotland and Brazil

- Work ID: `nutr-pmc8687670`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02754-9`
- PMCID: `PMC8687670`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a retrospective, population-based cohort study in The Lancet evaluating waning protection after two doses of the ChAdOx1 nCoV-19 vaccine in Scotland and Brazil (DOI 10.1016/s0140-6736(21)02754-9). The canonical anchor is the PubMed Central JATS full-text XML (`pmc_pmc8687670`), recorded with its SHA-256 digest in `source_snapshot.json`.

In the published article, the two-dose cohorts comprise 1,972,454 adults in Scotland and 42,558,839 adults in Brazil, while the vaccine effectiveness cohorts comprise 2,534,527 adults in Scotland and 56,013,638 adults in Brazil. The Methods state that Scotland analyses applied sampling weights to account for over-representation of adults aged 18 to 40 years without health-system contact, whereas Brazilian analyses deterministically linked three unweighted national registries (SI-PNI, e-SUS-Notifica, and SIVEP-Gripe).

## Audited Claims & Verbatim Quotes

Four sets of printed quantities were audited against their JATS XML locators:

1. Table 1 (`tbl1`), Brazil vaccine effectiveness cohort, `Interval between doses, weeks`: counts of `13 014 057 (23·2%)` for one dose only, `292 508 (0·5%)` for less than 7 weeks, `957 090 (1·7%)` for 7 to 8 weeks, `4 134 102 (7·3%)` for 9 to 10 weeks, `25 649 224 (45·4%)` for 11 to 12 weeks, and `11 966 657 (21·9%)` for 13 weeks or more, against `Total 56 013 638`.
2. Table 1 (`tbl1`), Two-dose cohort sex breakdown: Scotland `Female 997 890 (50·6%)` and `Male 974 564 (49·4%)` out of `1 972 454`, and Brazil `Female 23 006 854 (54·1%)` and `Male 19 551 985 (45·9%)` out of `42 558 839`.
3. Results (`cesec80`), Scotland severe COVID-19 waning rate ratio at 18 to 19 weeks versus 2 to 3 weeks after the second dose: `5·43 (4·00–7·38)`.
4. Results (`cesec80`), Brazil severe COVID-19 waning rate ratio at 18 to 19 weeks versus 2 to 3 weeks after the second dose: `4·71 (3·83–5·78)`.

## Deterministic Forensic Verification

1. `chk-t1-brazil-ve-interval` (`contingency`). The six mutually exclusive dose-interval counts sum exactly to `56,013,638`, matching the printed cohort total and the exact sums for sex, age group, vaccination month, and deprivation quintile. Dividing each count by `56,013,638` reproduces `23.2%`, `0.5%`, and `1.7%` for the first three rows, but yields `7.381%` (rounds to `7.4%` vs printed `7.3%`), `45.791%` (rounds to `45.8%` vs printed `45.4%`), and `21.364%` (rounds to `21.4%` vs printed `21.9%`). The kernel returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-two-dose-sex` (`contingency`). Both row totals (`1,972,454` and `42,558,839`) and all four sex percentages (`50.6%`, `49.4%`, `54.1%`, `45.9%`) reproduce exactly at one decimal place. Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-scotland-severe-18-19w` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `4.00` and `7.38` is `5.433`, overlapping the two-decimal rounding interval of `5.43`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-brazil-severe-18-19w` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `3.83` and `5.78` is `4.705`, overlapping the two-decimal rounding interval of `4.71`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No alternative integer denominator reconciles the three discrepant Table 1 percentages in the Brazil vaccine effectiveness cohort simultaneously. Matching `25,649,224` to `45.4%` implies a denominator near `56,496,088`, whereas matching `11,966,657` to `21.9%` implies a denominator near `54,642,269`, a gap exceeding 1.85 million individuals. Meanwhile, `45.4%` versus `45.791%` represents a 0.391 percentage point difference (about 219,000 individuals) and `21.9%` versus `21.364%` represents a 0.536 percentage point difference (about 300,000 individuals). Notice that the six printed percentages (`23.2 + 0.5 + 1.7 + 7.3 + 45.4 + 21.9`) sum to `100.0%`, while the exact rounded percentages (`23.2 + 0.5 + 1.7 + 7.4 + 45.8 + 21.4`) also sum to `100.0%`.

## Falsification Checks & Alternative Explanations

All Table 1 footnotes (`*`, `†`, `‡`) and the Statistical analysis section (`cesec60`) were checked for explanations such as missingness, exclusions, or sampling weights. In Scotland, the Statistical analysis section discloses sampling weights for adults aged 18 to 40 years without health-system contact, which accounts for the 1-person difference between the Scotland vaccine effectiveness cohort total (`2,534,527`) and the integer cell sums for sex, vaccination month, dose interval, and deprivation (`2,534,528`); accordingly, that 1-person weighted-sum difference was not flagged. For Brazil, no sampling weights or exclusions apply to the Table 1 dose-interval rows, and all other Brazil descriptive categories (`Sex`, `Age`, `Vaccination month`, `Deprivation`) reproduce cleanly against `56,013,638`. One plausible explanation is that the three dose-interval percentages in that column were transcribed from an earlier cohort extract before the final person-level counts were updated.

## Limitations & Scope of Verdict

This audit checked printed descriptive counts, percentages, and primary severe COVID-19 waning rate ratios in the main text and tables of the JATS XML. Supplementary appendix 2 tables were not included in the source snapshot, and outcome person-years in Table 1 were not independently recomputed. The confirmed discrepancy is confined to three descriptive percentages in a single Table 1 column for Brazil and does not alter the study's Poisson regression waning rate ratios, vaccine effectiveness estimates, or primary conclusions.
