# Audit Report: Aspirin in patients admitted to hospital with COVID-19 (RECOVERY): a randomised, controlled, open-label, platform trial

- Work ID: `clin-pmc8598213`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01825-0`
- PMCID: `PMC8598213`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the RECOVERY platform trial evaluation of aspirin (150 mg once daily) versus usual care in patients hospitalised with COVID-19, published in *The Lancet* (2022). The canonical source anchors are the PMC JATS XML full text (`pmc_pmc8598213`) and the ClinicalTrials.gov APIv2 record `NCT04381936` (`ctgov_nct04381936`), verified by SHA-256 hashes in `source_snapshot.json`. The trial also reports registration in ISRCTN (`50189673`).

Between Nov 1, 2020, and March 21, 2021, 14 892 of 22 560 patients enrolled in RECOVERY were eligible for the aspirin comparison and randomly assigned 1:1 to aspirin (`n=7351`) or usual care (`n=7541`). Table 1 reports baseline characteristics and Table 2 reports 28-day primary, secondary, and subsidiary outcomes. No values were extracted from figure images.

## Audited Claims & Verbatim Quotes

Six claims across Tables 1 and 2 and the registration section were extracted and verified using `desk.py quote`:

1. Table 1 (`tbl1`) baseline sex counts: `"Sex Male 4570 (62%) 4631 (61%) Female * 2781 (38%) 2910 (39%)"`.
2. Table 2 (`tbl2`) primary 28-day mortality counts: `"Primary outcome 28 day mortality 1222 (17%) 1299 (17%) 0·96 (0·89-1·04) 0·35"`.
3. Table 2 (`tbl2`) primary mortality rate ratio (`0·96 (0·89-1·04)` with `p=0·35`) from the same row.
4. Table 2 (`tbl2`) hospital discharge within 28 days: `"Discharged from hospital within 28 days 5496 (75%) 5548 (74%) 1·06 (1·02-1·10) 0·0062"`.
5. Table 1 (`tbl1`) baseline diabetes prevalence: `"Previous diseases Diabetes 1588 (22%) 1659 (22%)"`.
6. Methods (`cesec70`) registration statement: `"The trial is registered with ISRCTN (50189673) and ClinicalTrials.gov ( NCT04381936 )."`.

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (`contingency`): Sex counts sum to `4570 + 2781 = 7351` (aspirin) and `4631 + 2910 = 7541` (usual care), total `14 892`, and all four percentages (`62.17% -> 62%`, `37.83% -> 38%`, `61.41% -> 61%`, `38.59% -> 39%`) reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-primary-mortality-counts` (`contingency`): Primary 28-day mortality counts yield `1222/7351 = 16.624%` (`17%`) and `1299/7541 = 17.226%` (`17%`), and unadjusted chi-square p (`0.326`) agrees with the printed log-rank p (`0.35`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-primary-mortality` (`table_ratio_and_subgroup`): The derived geometric midpoint of `0.89` and `1.04` is `0.9621` (matching `0.96`), and the derived Wald p value is `0.304` (consistent with `0.35`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-secondary-discharge` (`table_ratio_and_subgroup`): The derived geometric midpoint of `1.02` and `1.10` is `1.0592` (matching `1.06`), and both the 95% confidence interval (`1.02-1.10`) and derived Wald p (`0.0025`) agree with printed `p = 0.0062` below `0.05`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t1-diabetes-by-arm` (`contingency`): Baseline diabetes prevalence (`1588/7351 = 21.60% -> 22%` vs `1659/7541 = 22.00% -> 22%`) reproduces Table 1, with derived Fisher exact p value `0.566`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-registry-nct04381936` (`registry_diff`): NCT04381936 reports an estimated umbrella enrollment of `70 000`, start date `2020-03-19`, and first submission `2020-05-07` (49 days after start, alongside ISRCTN `50189673`). The `14 892` analyzed sample is explicitly disclosed as the eligible aspirin comparison cohort within the 22 560 patients enrolled during that window. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Checking subgroup denominators across Tables 1 and 2 shows exact conservation. Subtracting patients on invasive mechanical ventilation at baseline (`358` aspirin, `372` usual care) from arm totals yields `7351 - 358 = 6993` and `7541 - 372 = 7169`, matching the Table 2 denominators for `Receipt of invasive mechanical ventilation or death` (`1473/6993 [21%]` and `1569/7169 [22%]`), while `358` and `372` match `Successful cessation of invasive mechanical ventilation` (`135/358 [38%]` and `135/372 [36%]`). Similarly, baseline `None or simple oxygen` counts (`4936` and `5036`) match the denominators for `Use of ventilation` (`1131/4936 [23%]` and `1198/5036 [24%]`).

## Falsification Checks & Alternative Explanations

All `n (%)` and `n/N (%)` cells in Tables 1 and 2 and all ten rate or risk ratios in Table 2 were verified against their printed denominators and log-scale midpoints with zero discrepancies. In `NCT04381936`, the current registered outcome titles reflect RECOVERY's later protocol extension to community-acquired pneumonia and influenza (`All-cause mortality ... Within 28 days after randomisation`), which shares `All-cause mortality` and `28 days` with the aspirin primary endpoint under the disclosed multi-arm platform design.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the six verified checks across Tables 1 and 2 and `NCT04381936`. Subgroup plots in Figure 3 and supplementary appendix tables were not recomputed, and individual participant survival records were not examined.
