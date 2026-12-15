# Audit Report: The cumulative burden of surviving childhood cancer: an initial report from the St Jude Lifetime Cohort Study (SJLIFE).

- Work ID: `nutr-pmc5798235`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)31610-0`
- PMCID: `PMC5798235`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target work is the initial report from the St Jude Lifetime Cohort Study (SJLIFE) quantifying the cumulative burden of chronic health conditions in 5,522 childhood cancer survivors and 272 community controls, published in The Lancet in 2017 (DOI `10.1016/s0140-6736(17)31610-0`, cited 708 times). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc5798235`), hashed with SHA-256 in `source_snapshot.json`. No ClinicalTrials.gov identifier is present because SJLIFE is an observational cohort study rather than an interventional trial. The JATS file contains two main tables (Table 1 cohort characteristics and Table 2 regression estimates) and five figure captions.

## Audited Claims & Verbatim Quotes

Six quantitative claims were anchored to verbatim strings in Table 1 (`.//table-wrap[@id='T1']`) and Table 2 (`.//table-wrap[@id='T2']`), alongside the cohort imputation statement in Methods (`.//sec[@id='S6']`): "observed plus imputed CHC data for all 5522 survivors in our cohort".

1. Table 1 gender distribution: "Gender <0·001 Female 2456 (44%) 1442 (48%) 1014 (40%) 142 (52%) Male 3066 (56%) 1568 (52%) 1498 (60%) 130 (48%)".
2. Table 1 race distribution: "Race 0·005 White 4550 (82%) 2520 (84%) 2030 (81%) 238 (87%) Other 972 (18%) 490 (16%) 482 (19%) 34 (13%)".
3. Table 1 treatment era distribution: "Treatment Era <0·001 <1980 1200 (22%) 649 (22%) 551 (22%) - 1980–1994 2775 (50%) 1632 (54%) 1143 (46%) - 1995 or Later 1547 (28%) 729 (24%) 818 (33%) -".
4. Table 2 female propensity OR (Grade 3–5 vs 1): "Female - - 1·26 (1·18 – 1·35) <0·001 1·31 (1·22 – 1·41) <0·001".
5. Table 2 diagnosis age 15+ overall rate RR: "15+ 0·33 (0·30 – 0·35) <0·001 1·06 (0·90 – 1·26) 0·47 1·51 (1·28 – 1·78) <0·001".
6. Table 2 chest radiation 10+ Gy overall rate RR: "10+Gy 1·41 (1·32 – 1·50) <0·001 1·31 (1·18 – 1·46) <0·001 1·14 (1·01 – 1·28) 0·030".

## Deterministic Forensic Verification

Six kernel checks were executed on the SHA-256-verified XML:

1. `chk-t1-gender-by-eval` (`contingency`). Row totals are `3010` and `2512`, column totals are `2456` and `3066` (total `5522`), all six printed percentages reproduce at zero decimals, and uncorrected chi-square is `31.5289` (`p = 1.96e-8 < 0.001`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-race-by-eval` (`contingency`). Row totals are `3010` and `2512`, column totals are `4550` and `972` (total `5522`), all six printed percentages reproduce at zero decimals, and uncorrected chi-square is `7.9881` (`p = 0.00471`, rounding to `0.005`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-era-by-eval` (`contingency`). Row totals are `3010` and `2512`, column totals are `1200`, `2775`, and `1547` (total `5522`), and uncorrected chi-square is `54.8272` (`p = 1.24e-12 < 0.001`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-female-grade35` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `1.22` and `1.41` is `1.3116` against printed `1.31`, with Wald `p < 0.001`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-age15-overall` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `0.30` and `0.35` is `0.3240`, whose bound-rounding range overlaps `0.325` to `0.335` for printed `0.33`, with Wald `p < 0.001`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-t2-chestrad-overall` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `1.32` and `1.50` is `1.4071` against printed `1.41`, with Wald `p < 0.001`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All contingency checks depend strictly on integer cell counts, margins, and zero-decimal percentages; all ratio checks depend on printed bounds under log-scale symmetry. Across all 48 regression estimates in Table 2, none diverged from its bound-rounding interval on the log scale. The Table 1 footnote comparing total survivors (`5522`) with community controls (`272`) lists `gender p = 0.012` and `race p = 0.0301`; independent chi-square recomputation gives `p = 0.01234` (`chi2 = 6.2614`) for gender and `p = 0.03010` (`chi2 = 4.7036`) for race, matching both printed values.

## Falsification Checks & Alternative Explanations

In Table 1, the seven listed treatment combinations sum to `5502` total (`3003` clinically evaluable and `2499` non-evaluable), leaving `20` survivors (`7` evaluable and `13` non-evaluable, `0.36%` of the cohort) absent from those seven rows while percentages remain denominated by `5522`, `3010`, and `2512`. Footnote `****` directs readers to the supplement (pages 10–11) for full treatment characteristics, consistent with an omitted "no therapy or unknown" category rather than an arithmetic discrepancy.

## Limitations & Scope of Verdict

This audit covers Table 1 counts, percentages, and chi-square comparisons alongside Table 2 log-scale ratio-CI symmetry and p-value agreement. It does not re-run the multiple imputation (10 imputed datasets for non-clinically evaluable survivors), Poisson/logistic regression models, or cumulative burden Markov-type estimators, and does not inspect the PDF supplement. Crossref reference checking returned HTTP 429 during precheck.
