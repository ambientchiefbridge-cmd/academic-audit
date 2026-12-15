# Audit Report: Effectiveness of BNT162b2 vaccine against SARS-CoV-2 infection and severe COVID-19 in children aged 5–11 years in Italy: a retrospective analysis of January–April, 2022

- Work ID: `nutr-pmc9246475`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)01185-0`
- PMCID: `PMC9246475`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a nationwide retrospective population cohort analysis in Italy assessing BNT162b2 effectiveness against SARS-CoV-2 infection and severe COVID-19 in children aged 5–11 years, published in The Lancet (DOI `10.1016/s0140-6736(22)01185-0`, PMCID `PMC9246475`). The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc9246475`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier is present because the work is an observational surveillance linkage analysis.

The study links national vaccination registry records with the Italian National COVID-19 Integrated Surveillance System across 2 965 918 children at study end (1 768 497 unvaccinated, 134 386 partly vaccinated, and 1 063 035 fully vaccinated). Table 1 reports demographic characteristics across the three exposure groups, and Table 2 reports case counts, person-days, incidence rates per 100 000 person-days, crude incidence rate ratios (IRRs), and crude and adjusted vaccine effectiveness estimates.

## Audited Claims & Verbatim Quotes

Four claims from Tables 1 and 2 were anchored directly to the canonical JATS XML. In Table 1 (`tbl1`), the Sex rows report Male and Female counts and percentages across all three exposure groups (`"Male 911 202 (51·5%) 69 830 (52·0%) 543 720 (51·1%) Female 857 295 (48·5%) 64 556 (48·0%) 519 315 (48·9%)"`), and the Municipality urbanisation rows report Urban, Semi-urban, and Rural counts across all three groups (`"Urban 593 602 (33·6%) 50 181 (37·3%) 393 357 (37·0%)"` and subsequent rows). In Table 2 (`tbl2`), the severe disease rows report crude IRRs of `0·59 (0·46-0·76)` for the partly vaccinated group (75 events in 22 169 941 person-days) and `0·45 (0·34-0·59)` for the fully vaccinated group (59 events in 23 094 584 person-days) against the unvaccinated reference (510 events in 89 464 006 person-days).

## Deterministic Forensic Verification

Four deterministic checks were run with the repository verification kernel:

1. `chk-t1-sex-by-arm` (`contingency`). The 3x2 Sex matrix sums to `1 768 497`, `134 386`, and `1 063 035` across rows (combined `2 965 918`), matching all printed group headers. All six percentages (`51.5%`, `48.5%`, `52.0%`, `48.0%`, `51.1%`, `48.9%`) reproduce exactly at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-urbanisation-by-arm` (`contingency`). The 3x3 Municipality urbanisation matrix sums to the exact group denominators (`1 768 497`, `134 386`, `1 063 035`), and all nine printed percentages reproduce at one decimal place. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-irr-partly-severe` (`table_ratio_and_subgroup`). The geometric midpoint of `[0.46, 0.76]` is `0.5913` (asymmetry z = `0.0168`), matching the printed crude IRR of `0.59`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-irr-fully-severe` (`table_ratio_and_subgroup`). The geometric midpoint of `[0.34, 0.59]` is `0.4479` (asymmetry z = `0.0335`), matching the printed crude IRR of `0.45`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent arithmetic recomputation confirms internal consistency beyond the four formal checks. The two remaining Table 1 stratifications (age in single years from 5 to 11 and municipality vaccine uptake in 30–50-year-olds) also sum exactly to `1 768 497`, `134 386`, and `1 063 035` with zero missing entries. In Table 2, every incidence rate per 100 000 person-days matches `events / person-days * 100 000` within rounding (`562 083 / 131 656 589 = 426.93` vs `426.9`; `83 441 / 25 860 465 = 322.66` vs `322.7`; `121 232 / 51 699 305 = 234.49` vs `234.5`; `510 / 89 464 006 = 0.570` vs `0.57`; `75 / 22 169 941 = 0.338` vs `0.34`; `59 / 23 094 584 = 0.255` vs `0.26`). Likewise, `(1 - IRR) * 100` matches crude vaccine effectiveness (`1 - 75/22169941 / (510/89464006) = 40.66%` vs `40.7%`; `1 - 59/23094584 / (510/89464006) = 55.19%` vs `55.2%`), and adjusted vaccine effectiveness transforms cleanly back to symmetric log-scale IRRs (`1 - 0.381 = 0.619` vs geometric midpoint `0.6194`; `1 - 0.411 = 0.589` vs `0.5891`).

## Falsification Checks & Alternative Explanations

In Table 1, rounding the three urbanisation percentages for the unvaccinated group (`33.6% + 49.2% + 17.3%`) yields `100.1%`, which arises from exact rounding (`33.565%`, `49.166%`, `17.269%`) rather than an arithmetic error. Similarly, the crude infection IRRs (`0.76 [0.75-0.76]` and `0.55 [0.55-0.55]`) exhibit narrow intervals due to very large person-day denominators (`25.86 million` and `51.70 million`), and both lie within 2-decimal rounding bounds of their log-scale midpoints.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the printed Table 1 demographic counts and percentages, Table 2 event rates, and Table 2 crude IRRs and intervals verified from the canonical JATS XML. Because individual-level surveillance and vaccination linkage records are restricted under Italian legal provisions, the multivariable negative binomial regression models and waning-immunity spline curves in Figure 3 and the appendix were not re-executed.
