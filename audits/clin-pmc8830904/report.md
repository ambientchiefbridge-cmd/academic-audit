# Audit Report: Casirivimab and imdevimab in patients admitted to hospital with COVID-19 (RECOVERY): a randomised, controlled, open-label, platform trial

- Work ID: `clin-pmc8830904`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)00163-5`
- PMCID: `PMC8830904`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the RECOVERY platform trial evaluation of casirivimab and imdevimab versus usual care in patients admitted to hospital with COVID-19, published in The Lancet in 2022 (`10.1016/s0140-6736(22)00163-5`, `PMC8830904`, OpenAlex `W4225826670`, cited 512 times in the catalog snapshot). Canonical source anchors in `source_snapshot.json` are the Europe PMC / NCBI JATS full-text XML (`pmc_pmc8830904`) and the ClinicalTrials.gov API v2 record `NCT04381936` (`ctgov_nct04381936`), each verified by SHA-256 digest.

Printed tables report `9785` total randomised patients (`4839` allocated to casirivimab and imdevimab; `4946` to usual care) and `3153` baseline seronegative patients (`1633` vs `1520`), which the Methods state became the primary efficacy focus before unmasking. The trial is registered under `ISRCTN50189673` and `NCT04381936`. Two tables (Table 1 baseline characteristics; Table 2 seronegative study outcomes) and four figure records appear in the JATS file. No figure bitmap was read.

## Audited Claims & Verbatim Quotes

Five printed claims were anchored to exact XML and registry elements:

1. Table 1 seronegative sex counts (`tbl1`): `Sex Men 995 (61%) 879 (58%) 3033 (63%) 3095 (63%) Women † 638 (39%) 641 (42%) 1806 (37%) 1851 (37%)`.
2. Table 2 seronegative 28-day mortality (`tbl2`): `Primary outcome Mortality at 28 days 396 (24%) 452 (30%) 0·79 (0·69-0·91)`.
3. Table 2 mortality rate ratio (`tbl2`): `0·79 (0·69-0·91)`.
4. Table 2 hospital discharge rate ratio (`tbl2`): `Discharged from hospital within 28 days 1049 (64%) 878 (58%) 1·19 (1·09-1·31)`.
5. Platform design and registration (`cesec20`): `The Randomised Evaluation of COVID-19 Therapy (RECOVERY) trial is an investigator-initiated, individually randomised, controlled, open-label, platform trial`.

## Deterministic Forensic Verification

All five deterministic kernel checks returned clean results:

1. `chk-t1-sex-seronegative` (`contingency`): Seronegative counts sum to `995 + 638 = 1633` and `879 + 641 = 1520` (`3153` total). Exact percentages are `60.93%`, `39.07%`, `57.83%`, and `42.17%`, matching the printed `61%`, `39%`, `58%`, and `42%`. Verdict: clean.
2. `chk-t2-mortality-seronegative` (`contingency`): Mortality counts (`396/1633 = 24.25%` and `452/1520 = 29.74%`) round cleanly to `24%` and `30%`. Verdict: clean.
3. `chk-t2-rr-mortality` (`table_ratio_and_subgroup`): For `RR = 0.79` (`95% CI 0.69-0.91`), the geometric midpoint is `0.7924`, inside `0.785` to `0.795`. Verdict: clean.
4. `chk-t2-rr-discharge` (`table_ratio_and_subgroup`): For `RR = 1.19` (`95% CI 1.09-1.31`), the geometric midpoint is `1.1949`, inside `1.185` to `1.195`. Verdict: clean.
5. `chk-registry-nct04381936` (`registry_diff`): The live `NCT04381936` record lists 70,000 estimated enrollment across the multi-disease RECOVERY platform trial and 28-day all-cause mortality primary endpoints (`2020-03-19` start; `2020-05-07` submission, 49 days). The sample-size difference (`3153` seronegative analyzed vs `70,000` platform total) is disclosed by the platform-trial structure and pre-unmasking protocol amendment. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five verified checks depend strictly on printed integers, percentages, confidence bounds, and registry metadata. For the discharge rate ratio (`1.19`, 95% CI `1.09-1.31`), the geometric midpoint `1.1949` sits within `0.0001` of the upper rounding boundary `1.195`, while bound rounding spans `1.1872` to `1.2027`, confirming exact log-scale consistency. Manual checks across the remaining rows of Table 1 (`All patients` columns `n=4839` and `n=4946`, respiratory support strata, and antibody status counts `2636 + 1633 + 570 = 4839` and `2636 + 1520 + 790 = 4946`) and all secondary/subsidiary rows of Table 2 also matched without discrepancy.

## Falsification Checks & Alternative Explanations

We checked two other NCT numbers cited in the XML (`NCT04425629` and `NCT04426695`); both belong to external Regeneron outpatient/inpatient studies referenced in the Introduction and Discussion rather than the RECOVERY trial itself. We also verified that the equal baseline seropositive count (`2636` in both arms, corresponding to `54%` of `4839` and `53%` of `4946`) sums correctly with seronegative (`1633`, `1520`) and missing (`570`, `790`) counts to the exact arm totals.

## Limitations & Scope of Verdict

This audit is limited to the published JATS XML tables, Methods disclosures, and `NCT04381936` API v2 JSON record. Participant-level data, the appendix, and figure bitmaps were not inspected, and the automated reference-retraction check returned HTTP 429 during precheck. Within this scope, all checked values reproduce cleanly.
