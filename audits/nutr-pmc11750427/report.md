# Audit Report: Effects of rare kidney diseases on kidney failure: a longitudinal analysis of the UK National Registry of Rare Kidney Diseases (RaDaR) cohort

- Work ID: `nutr-pmc11750427`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)02843-x`
- PMCID: `PMC11750427`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the longitudinal UK National Registry of Rare Kidney Diseases (RaDaR) cohort study published in The Lancet (DOI `10.1016/s0140-6736(23)02843-x`, PMCID `PMC11750427`), assigned to the `nutrition-epi` track. The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc11750427`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier appears in the manuscript or catalog record because the study is an observational registry analysis rather than a clinical trial.

The paper reports outcomes for 27 285 participants across 28 rare kidney disease categories recruited between Jan 18, 2010, and July 25, 2022. Table 1 lists baseline age, sex counts and percentages, ethnicity counts (White, Non-White, Missing), kidney failure events, deaths, and first recruitment dates across all 28 groups. Table 2 reports sample sizes, median follow-up, 10-year renal and patient survival, and time in the therapeutic trial window. Table 3 reports observed and expected deaths with standardised mortality ratios (SMRs) compared with England and Wales Office for National Statistics general population data and the all-cause UK chronic kidney disease cohort.

## Audited Claims & Verbatim Quotes

Three tabular claims were anchored directly to the canonical JATS XML. First, in Table 1 (`tbl1`), the Thin basement membrane nephropathy row states: `"Thin basement membrane nephropathy 39 (22–52) 2 74 54 (33%) 11 (67%) 105 (64%) 17 (10%) 43 (26%) 27 (16%) 3 (2%) Sep 2013"`. Second, as a comparator in Table 1, the Autosomal dominant polycystic kidney disease row states: `"Autosomal dominant polycystic kidney disease 52 (41–62) 0 93 3738 (48%) 4059 (52%) 5801 (74%) 497 (6%) 1499 (19%) 3699 (47%) 685 (9%) Nov 2015"`. Third, in Table 3 (`tbl3`), the overall and kidney-failure stratified mortality rows report overall observed deaths of 507 (341 Male, 166 Female) partitioned into 322 with kidney failure (213 Male, 109 Female) and 185 without kidney failure (128 Male, 57 Female).

## Deterministic Forensic Verification

Three deterministic contingency checks were executed via the repository's forensic verification kernel:

1. `chk-t1-tbm-sex-conservation` (`contingency`). Using the Table 1 Thin basement membrane nephropathy sex row `[[54, 11]]` against the group denominator of 165 established by the row's own ethnicity total (`105 + 17 + 43 = 165`) and Table 2 (`165 [0.6%]`), the row sum is 65 instead of 165, a deficit of 100 participants. In addition, the printed Female percentage of 67% contradicts `11 / 165 = 6.67%` (and also contradicts `11 / 65 = 16.92%`), whereas `54 / 165 = 32.73%` rounds to the printed 33%. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-adpkd-sex` (`contingency`). For Autosomal dominant polycystic kidney disease, Male (`3738`) and Female (`4059`) sum to `7797`, matching both the ethnicity sum (`5801 + 497 + 1499 = 7797`) and Table 2 (`7797 [28.6%]`), and both printed percentages (`48%`, `52%`) reproduce cleanly at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-smr-deaths-stratified` (`contingency`). In Table 3, the 2x2 matrix of observed deaths by kidney-failure status and sex (`[[213, 109], [128, 57]]`) yields row sums of 322 and 185 and column sums of 341 and 166, conserving the overall total of 507 deaths with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy in the Thin basement membrane nephropathy row of Table 1 is explained by a single dropped digit in the Female count column: `111` printed as `11`. Substituting 111 for 11 yields `54 + 111 = 165` participants, matching the row's ethnicity sum (`105 + 17 + 43 = 165`), the Table 2 sample size (`165`), and the printed Female percentage (`111 / 165 = 67.27%`, which rounds to `67%`). Under the printed value of 11, no integer denominator reproduces both `54 (33%)` and `11 (67%)` simultaneously.

Across all 28 rows of Table 1, every other group shows exact agreement between `Male + Female` and `White + Non-White + Missing` (or Table 2 `n` where `<7` non-White counts are suppressed). Sensitivity checks on Table 3 SMRs confirm that all reported SMRs match `Observed / Expected` within rounding (for example, `507 / 221 = 2.294` vs printed `2.29`; `322 / 81 = 3.975` vs `3.99` due to unrounded expected deaths).

## Falsification Checks & Alternative Explanations

Missing sex data were evaluated as an alternative explanation for `54 + 11 = 65`. Table 1 explicitly includes a `Missing` column only under Ethnicity and prints no `Missing` column or footnote indicating omitted sex values in Thin basement membrane nephropathy or any other group. Moreover, even if 100 sex values were missing, `11 / 65 = 16.9%` and `54 / 65 = 83.1%`, neither of which matches the printed `33%` and `67%`. Only `111 / 165 = 67.3%` reconciles the row's printed percentage and total.

## Limitations & Scope of Verdict

This audit evaluates arithmetic conservation in Tables 1, 2, and 3 from the published JATS XML and does not access individual-level RaDaR registry data, survival curves, or supplementary figures. One minor uncounted observation was noted: summing the 28 disease-group counts in Table 2 yields 27 294 compared with the headline All RaDaR total of 27 285 (a 9-person or 0.03% difference, consistent with a small number of participants recorded in more than one rare disease group). The confirmed finding is isolated to a typographical omission of one digit in a single Table 1 cell (`11` vs `111`) and leaves the study's survival and SMR conclusions intact.
