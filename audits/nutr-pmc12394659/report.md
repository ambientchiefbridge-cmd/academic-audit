# Audit Report: Epidemiological and demographic trends and projections in global health from 1970 to 2050: a descriptive analysis from the third Lancet Commission on Investing in Health, Global Health 2050

- Work ID: `nutr-pmc12394659`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)00902-x`
- PMCID: `PMC12394659`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a descriptive epidemiological and demographic analysis informing the third Lancet Commission on Investing in Health, Global Health 2050, published in The Lancet in 2025 (DOI `10.1016/s0140-6736(25)00902-x`, PMCID `PMC12394659`). The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc12394659`), verified by SHA-256 in `source_snapshot.json`.

The study draws on UN World Population Prospects 2024 for all-cause mortality and demographic projections (1970-2050, excluding 2020-23) and WHO Global Health Estimates 2021 for cause-specific deaths (2000-19) across 15 priority conditions: eight infectious, neonatal, and maternal conditions (I-8) and seven non-communicable diseases and injuries (NCDI-7). The JATS file contains one table (`tbl1`) and five figures. No figure images or supplementary appendix PDFs were parsed, and no values were extracted from figures. Because this is a descriptive demographic analysis with no trial registration, no ClinicalTrials.gov record applies.

## Audited Claims & Verbatim Quotes

The audited claims are the additive decomposition counts (in thousands of deaths) and percentage shares of total component effects printed in Table 1 (`tbl1`) across the 2000-10 and 2010-19 decades. For 2000-10 I-8 causes, Table 1 prints `Childhood-cluster diseases 1080 -593 +103 (13%) -51 (6%) -644 (81%)` and `Diarrhoeal diseases 2300 -574 +264 (21%) +66 (5%) -904 (73%)`. For 2010-19 I-8 causes, Table 1 prints `Diarrhoeal diseases 1730 -406 +165 (19%) +58 (7%) -628 (74%)` and `HIV/AIDS 1250 -534 +107 (14%) +5 (1%) -646 (85%)`. For 2010-19 NCDI-7 causes, Table 1 prints `Atherosclerotic CVD 10 600 +1470 +1210 (26%) +1870 (40%) -1610 (34%)` and `Diabetes 1470 +533 +184 (35%) +258 (48%) +91 (17%)`. The Methods (`cesec20`) state: `The deaths associated with each of the three components sum to the total change in deaths over the period.`

## Deterministic Forensic Verification

Three deterministic `contingency` kernel checks were executed against the component effect magnitudes and printed percentage shares in Table 1:

1. `chk-t1-i8-2000-10` (contingency). Using component magnitudes `[103, 51, 644]` (sum 798) for childhood-cluster diseases and `[264, 66, 904]` (sum 1234) for diarrhoeal diseases in 2000-10, all six printed shares (13%, 6%, 81%; 21%, 5%, 73%) reproduce exactly at zero decimal places. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-i8-2010-19` (contingency). Using component magnitudes `[165, 58, 628]` (sum 851) for diarrhoeal diseases and `[107, 5, 646]` (sum 758) for HIV/AIDS in 2010-19, all six printed shares (19%, 7%, 74%; 14%, 1%, 85%) reproduce exactly at zero decimal places. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-ncdi7-2010-19` (contingency). Using component magnitudes `[1210, 1870, 1610]` (sum 4690) for atherosclerotic CVD and `[184, 258, 91]` (sum 533) for diabetes in 2010-19, all six printed shares (26%, 40%, 34%; 35%, 48%, 17%) reproduce exactly at zero decimal places. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all 34 cause-decade rows in Table 1, each printed death count and component contribution is rounded to three significant figures in thousands. Under three-significant-figure rounding, the signed sum of the three printed components (population size, population structure, and age-specific mortality rates) differs from the printed decadal change in deaths by at most 1 unit in the third significant digit (for example, +103 - 51 - 644 = -592 versus printed -593 for childhood-cluster diseases in 2000-10, and +3030 + 3440 - 3510 = 2960 versus printed +2970 for total NCDI-7 in 2000-10). Similarly, computing percentage shares from the rounded absolute component magnitudes matches the printed integer percentages within +/- 1 percentage point across every row in Table 1. For example, for childhood-cluster diseases in 2010-19 (`+42`, `-26`, `-209`), `209 / 277 = 75.45%` rounds to 75% versus printed 76%, and for I-8 aggregate in 2000-10, `5230 / (1740 + 148 + 5230) = 73.48%` rounds to 73% versus printed 74%, consistent with computing shares from unrounded model outputs prior to three-significant-figure display rounding.

## Falsification Checks & Alternative Explanations

We checked whether any signed net sum or component percentage share in Table 1 diverged beyond three-significant-figure rounding tolerance and found none. We also checked the text's average annual rate of change (AARC) reference points in Results (`cesec90`): an AARC of `-2.3%` yields `(1 - 0.023)^30 = 0.4976` (halving in 30 years), and `-3.5%` yields `(1 - 0.035)^20 = 0.4904` (halving in approximately 20 years; exact `-3.41%`). Crossref metadata records a subsequent erratum (`10.1016/s0140-6736(25)02218-4`) published in November 2025; the erratum notice was not part of the JATS XML snapshot.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the Table 1 arithmetic decomposition checks verified in `proof.json` and the associated row-level consistency checks across the printed XML table. It does not verify the underlying UN WPP 2024 life-table calculations, WHO GHE 2021 raw cause-specific death extracts, the single-age crude death rate projections, figures 1-5, or the supplementary appendix tables, which were outside the JATS full-text XML snapshot.
