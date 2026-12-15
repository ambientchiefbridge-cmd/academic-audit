# Audit Report: Global, regional, and national sepsis incidence and mortality, 1990-2017: analysis for the Global Burden of Disease Study.

- Work ID: `psyc-pmc6970225`
- Track: `psych-behavior`
- DOI: `10.1016/s0140-6736(19)32989-7`
- PMCID: `PMC6970225`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target paper is the Global Burden of Disease Study 2017 analysis of global, regional, and national sepsis incidence and mortality across 195 countries and territories and 282 underlying causes from 1990 to 2017, published in The Lancet on January 18, 2020 (DOI `10.1016/s0140-6736(19)32989-7`, cited 6496 times in OpenAlex). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc6970225`, SHA-256 `d93f623a93504ea37730686970e3c2f2d0832666bc42a64619412ef68e252484`). The study models sepsis mortality fractions from 109 million death certificates and case-fatality from 309 million hospital records using mixed-effects linear regressions with 1000 posterior draws, reporting point estimates as draw means and uncertainty as 95% uncertainty intervals (95% UI).

## Audited Claims & Verbatim Quotes

Three quantitative conservation claims from Table 1 (`table-wrap[@id='tbl1']`, Incident cases of sepsis in 2017) were anchored and tested. For both sexes combined, Table 1 reports 33 127 159 incident cases from infections, 1 865 358 from injuries, and 13 917 451 from non-communicable diseases against an All causes total of 48 909 968. For males, Table 1 reports 15 961 632 incident cases from infections, 1 202 056 from injuries, and 5 567 578 from non-communicable diseases against an All causes total of 22 731 266.

## Deterministic Forensic Verification

All three deterministic checks passed with `REPRODUCED_CLEAN`.

1. `chk-supp-t1-incidence-both-sexes` (`supplement_conservation`, mode `denominator_conservation`). Summing the three mutually exclusive cause categories for both sexes combined (33,127,159 + 1,865,358 + 13,917,451) yields 48,909,968, matching the printed All causes total with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.
2. `chk-cnt-t1-incidence-both-table` (`contingency`). The row margin of Table 1 incident cases for both sexes combined equals 48,909,968. Verdict: `REPRODUCED_CLEAN`.
3. `chk-cnt-t1-incidence-male` (`contingency`). Summing male incident sepsis cases across infections (15,961,632), injuries (1,202,056), and non-communicable diseases (5,567,578) equals 22,731,266, matching the printed Male All causes total exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the exact integer additivity across the three custom underlying-cause categories (infections, injuries, and non-communicable diseases) for Table 1 incident cases in 2017. In the Results text, the 33.1 million infectious cases (67.4% of total) and 15.8 million non-infectious cases (1,865,358 + 13,917,451 = 15,782,809; 32.6% of total) sum to 48.9 million and 100.0%. For female incident cases in Table 1, summing 17,165,460 + 663,329 + 8,349,730 gives 26,178,519 versus the printed All causes mean of 26,178,518 (a 1-case difference consistent with independent rounding of 1000-draw posterior means), and male plus female totals (22,731,266 + 26,178,518 = 48,909,784) lie within 184 cases (0.0004%) of the both-sexes mean of 48,909,968.

## Falsification Checks & Alternative Explanations

Discrepancies observed in Table 2 (sepsis-related deaths in 2017) were evaluated against the paper's stated Methods and custom cause categorization before assigning any verdict. In Table 2, summing deaths across Infections (6,055,890), Injuries (525,838), and Non-communicable diseases (4,582,316) yields 11,164,044 versus the printed All causes total of 11,020,776 (an excess of 143,268 deaths, or 1.30%; similarly 69,348 in males and 73,922 in females). Meanwhile, Injuries plus Non-communicable diseases (525,838 + 4,582,316 = 5,108,154) reproduces the Results sentence reporting 5.11 million non-infectious sepsis deaths (46.4% of 11,020,776; exact 46.35%). Because the custom mapping of the 282 GBD causes into Infections, Injuries, and Non-communicable diseases is defined in the external appendix (pp 7–14), which is not included in the JATS XML source snapshot, and because the small difference could reflect custom grouping or explicit-sepsis redistribution rules described in that appendix, the Table 2 mortality sum gap is recorded here as an uncounted observation rather than a confirmed arithmetic error.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict applies strictly to the Table 1 sepsis incidence category sums verified in `proof.json`. The external supplementary appendix (including the custom 282-cause mapping), raw vital registration and hospital microdata, and Table 2 category death sums were outside the verified deterministic kernel checks.
