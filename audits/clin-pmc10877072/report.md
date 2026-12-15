# Audit Report: Expedited transfer to a cardiac arrest centre for non-ST-elevation out-of-hospital cardiac arrest (ARREST): a UK prospective, multicentre, parallel, randomised clinical trial

- Work ID: `clin-pmc10877072`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)01351-x`
- PMCID: `PMC10877072`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the ARREST multicentre, open-label, parallel randomised trial by Patterson and colleagues across 35 hospitals served by the London Ambulance Service evaluating expedited transfer to a cardiac arrest centre versus standard emergency department transfer in 862 enrolled (827 intention-to-treat) patients following resuscitated non-ST-elevation out-of-hospital cardiac arrest (The Lancet 2023; DOI `10.1016/s0140-6736(23)01351-x`). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc10877072`), hashed and recorded in `source_snapshot.json`. Methods state prospective registration with the ISRCTN registry (`ISRCTN96585404`); no ClinicalTrials.gov JSON record exists.

Values cited below are as printed in the JATS XML unless marked derived. In the ITT population (`n=414` cardiac arrest centre, `n=413` standard care), 30-day mortality status was known for `411` and `412` patients, respectively.

## Audited Claims & Verbatim Quotes

Five deterministic checks were run across Tables 1 and 3 and the Results text:

1. **Primary 30-day mortality contingency (`chk-t3-primary-mortality`)**: Table 3 reports `258/411 (63%)` vs `258/412 (63%)` with risk difference `0·2% (−6·5 to 6·8)` and Results report `unadjusted RR for survival 1·00 [95% CI 0·90 to 1·11], p=0·96`.
2. **Primary 30-day mortality RR (`chk-t3-30d-mort-rr`)**: `RR 1·00 (95% CI 0·90 to 1·11)`, `p=0·96`.
3. **Discharge mRS proportional OR (`chk-t3-mrs-disch-or`)**: `OR 1·00 (0·76 to 1·32)`, `p=0·99`.
4. **3-month mRS proportional OR (`chk-t3-mrs-3m-or`)**: `OR 0·98 (0·73 to 1·31)`, `p=0·87`.
5. **Table 1 ethnicity counts (`chk-t1-ethnicity`)**: White `224/414 (54%)` and `224/413 (54%)`, Asian `69/414 (17%)` and `69/413 (17%)`, Afro-Caribbean `21/414 (5%)` and `25/413 (6%)`, Other `39/414 (9%)` and `45/413 (11%)`, Not known `61/414 (15%)` and `50/413 (12%)`.

## Deterministic Forensic Verification

1. **`chk-t3-primary-mortality` (`contingency` -> `REPRODUCED_CLEAN`)**: Exact 30-day mortality proportions are `258/411 = 62.77%` (`63%`) and `258/412 = 62.62%` (`63%`), with unadjusted risk difference `+0.15%` (`0.2%`) and uncorrected chi-squared p value `0.9639` (`0.96`).
2. **`chk-t3-30d-mort-rr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: The geometric midpoint of `0.90` and `1.11` is `0.9995` (matching `1.00`), and the Wald p value is `1.000` (consistent with `p=0.96`).
3. **`chk-t3-mrs-disch-or` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: The geometric midpoint of `0.76` and `1.32` is `1.0016` (matching `1.00`), with Wald p value `1.000` against printed `p=0.99`.
4. **`chk-t3-mrs-3m-or` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: The geometric midpoint of `0.73` and `1.31` is `0.9779` (matching `0.98`), with Wald p value `0.892` against printed `p=0.87`.
5. **`chk-t1-ethnicity` (`contingency` -> `REPRODUCED_CLEAN`)**: All ten counts sum to `414` and `413` and all ten percentages match exact integer rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also checked the seven-level modified Rankin Scale (mRS) counts in Table 3. At discharge, summing mRS `0-3` (`70+23+22+15 = 130`; `78+31+12+9 = 130`) and mRS `4-6` (`10+16+257 = 283`; `2+12+258 = 272`) matches the printed `Favourable` (`130/413`, `130/402`) and `Unfavourable` (`283/413`, `272/402`) totals (`413` and `402`). At 3 months, mRS `0-3` (`75+22+17+5 = 119`; `69+32+9+9 = 119`) and mRS `4-6` (`9+4+267 = 280`; `3+5+263 = 271`) match `119/399`, `119/390`, `280/399`, and `271/390`. Notice that the printed `RR 1·01 (0·92 to 1·11)` and risk differences (`0·9%`, `0·7%`) on the `Favourable` sub-rows correspond numerically to the `Unfavourable` ratios `(283/413)/(272/402) = 1.0127` (`RD +0.86% -> 0.9%`) and `(280/399)/(271/390) = 1.0099` (`RD +0.69% -> 0.7%`), reflecting a shared column cell aligned with the top sub-row label.

## Falsification Checks & Alternative Explanations

Across Tables 1, 2, 3, and Results prose, eight percentages appear one percentage point higher than direct integer rounding: `98/385 (26%)` (`25.455%`), `130/413 (32%)` (`31.477%`), `271/390 (70%)` (`69.487%`), `267/414 (65%)` (`64.493%`), `225/413 (55%)` (`54.479%`), `2/414 (1%)` (`0.483%`), `2/402 (1%)` (`0.498%`), and `112/408 (28%)` (`27.451%`). All eight exact values lie between `x.451%` and `x.498%`, so intermediate rounding to one decimal place yields `x.5%` followed by round-half-up to `x+1%`. Because this pattern is strictly explained by two-step decimal-to-integer rounding rather than count or denominator errors, none is flagged as a defect.

## Limitations & Scope of Verdict

This audit inspected only the canonical PubMed Central JATS XML (`pmc_pmc10877072`). Supplementary appendix pages (`pp 1-41`) and ISRCTN registry records (`ISRCTN96585404`) were not ingested into the snapshot. All five counted checks and all Table 3 mRS sub-totals reproduce cleanly.
