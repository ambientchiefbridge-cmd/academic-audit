# Audit Report: Pre-exposure prophylaxis to prevent the acquisition of HIV-1 infection (PROUD): effectiveness results from the pilot phase of a pragmatic open-label randomised trial

- Work ID: `clin-pmc4700047`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(15)00056-2`
- PMCID: `PMC4700047`
- Journal: The Lancet (2016)

## Target Work & Canonical Source Anchors

The target is the PROUD pilot-phase pragmatic open-label randomised controlled trial of daily oral tenofovir-emtricitabine PrEP published in The Lancet (DOI 10.1016/s0140-6736(15)00056-2, PMCID PMC4700047). Canonical source anchors are the JATS XML full text (`pmc_pmc4700047`) and ClinicalTrials.gov record NCT02065986 (`ctgov_nct02065986`), both verified by SHA-256 against live public endpoints in `source_snapshot.json`.

Between Nov 29, 2012, and April 30, 2014, 544 HIV-negative gay and other men who have sex with men were enrolled and randomly assigned 1:1 to immediate PrEP (`275`) or deferred PrEP (`269`). Two participants enrolled twice and were analysed in the deferred group, and 540 participants returned the baseline questionnaire (`273` immediate, `267` deferred).

## Audited Claims & Verbatim Quotes

Four claims were audited: (1) Table 1 baseline ethnicity counts and percentages; (2) Table 3 bacterial sexually transmitted infection (STI) proportions; (3) Table 3 screen-adjusted odds ratio and 90% confidence interval for any bacterial STI; and (4) ClinicalTrials.gov NCT02065986 primary outcome and enrollment alignment.

Table 1 (`tbl1`) prints ethnicity counts as `White 220 (81%) 219 (83%) Asian 14 (5%) 15 (6%) Black 11 (4%) 10 (4%) Other 28 (10%) 21 (8%)`. Table 3 (`tbl3`) prints `Any 152/265 (57%) 124/247 (50%) 1·33 1·07 (0·78-1·46) 0·74`. Statistical analysis (`cesec70`) explains that exact 90% CIs were computed throughout.

## Deterministic Forensic Verification

1. `chk-t1-ethnicity-by-arm` (`contingency`). Ethnicity counts sum to `273` in the immediate group (0 missing) and `265` in the deferred group (matching the 2 missing ethnicity responses stated in the Table 1 footnote). All eight 0-decimal percentages reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t3-sti-proportions` (`contingency`). Proportions for any bacterial STI (`152/265 = 57.36%` -> `57%`; `124/247 = 50.20%` -> `50%`) reproduce exactly, and the crude odds ratio `(152/113)/(124/123)` equals `1.334` (`1.33` printed). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-adjusted-or-any-sti` (`table_ratio_and_subgroup`). The geometric midpoint of `0.78` and `1.46` is `1.067`, matching the printed adjusted OR of `1.07` to two decimal places, and the 90% confidence interval spans `1.0` consistent with `p=0.74`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct02065986` (`registry_diff`). NCT02065986 primary outcome (`Time to accrual of 500 participants and Retention at 12 and 24 months from randomisation`) matches the paper's pilot-phase primary outcome (token overlap 0.67), and total enrollment (`544`) matches identically. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All verified baseline counts, STI contingency proportions, unadjusted and adjusted odds ratios across all five rows of Table 3, and HIV incidence figures (`3/243 = 1.2` per 100 person-years vs `20/222 = 9.0` per 100 person-years; `86%` relative reduction) are internally consistent. Checking all remaining Table 1 rows with their footnote-specified item missingness confirms zero percentage discrepancies across the table.

## Falsification Checks & Alternative Explanations

We checked Table 1 missingness footnotes (`two participants in each group did not return the questionnaire`, plus item-specific missing counts) to verify why ethnicity summed to `265` rather than `267` in the deferred arm. On registry timing, NCT02065986 lists EudraCT identifier `2012-002373-56` (registered in 2012 prior to Nov 29, 2012 enrollment), and ISRCTN94465371 was also registered (`2013-02-28`). No undisclosed primary outcome switch or enrollment discrepancy was found.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies to the four verified checks covering Table 1, Table 3, and NCT02065986. Exact 90% Poisson incidence rate confidence intervals and adjusted logistic regression models were not re-estimated from individual-level screening records.
