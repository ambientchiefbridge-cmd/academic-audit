# Audit Report: Effectiveness of the Ad26.COV2.S vaccine in health-care workers in South Africa (the Sisonke study): results from a single-arm, open-label, phase 3B, implementation study

- Work ID: `nutr-pmc8930006`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00007-1`
- PMCID: `PMC8930006`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the phase 3B Sisonke implementation study in The Lancet assessing real-world effectiveness of single-dose Ad26.COV2.S vaccine in 477 102 South African health-care workers matched to unvaccinated medical-scheme members (n=215 813) and Western Cape provincial records (n=19 951) (`DOI 10.1016/s0140-6736(22)00007-1`). The canonical source anchors are the PMC JATS XML (`pmc_pmc8930006`) and ClinicalTrials.gov record `NCT04838795` (`ctgov_nct04838795`), hashed in `source_snapshot.json`. No figure images were read; all verified counts come from Tables 1-4 and the Methods and Results XML text.

## Audited Claims & Verbatim Quotes

We audited four anchors across Table 1, Table 2, Table 3, and `NCT04838795`:
1. Table 1 matched unvaccinated Scheme A and B (`n=215 813`) Eastern Cape count and percentage: `"Eastern Cape 57 673 (12·1%) 20 163 (9·3%) 5671 (5·7%) 14 492 (12·4%) .. 19 482 (·09%) 5384 (5·4%) 14 098 (12·1%) .."`.
2. Table 3 Scheme A `No HIV or unknown` subgroup critical/intensive care cells against Table 2 total Scheme A critical/intensive care admissions: Table 3 prints `"No HIV or unknown Scheme A 140/19 131 431/19 068 68% (61 to 73) 140/19 131 431/19 068 85% (76 to 92)"`, whereas Table 2 prints `"Scheme A 153/20 128 444/19 773 66% (60–72) 19/20 143 110/19 802 83% (73–90)"`.
3. Table 1 and Results `para270` sex distribution across all vaccinated health-care workers (`N=477 102`): `"357 401 (74·9%) health-care workers were female and 119 701 (25·1%) were male"`.
4. Registry alignment for `NCT04838795` cited in `para250`.

## Deterministic Forensic Verification

1. `chk-t1-eastern-cape-pct` (`contingency`): Dividing 19 482 Eastern Cape matched unvaccinated individuals by the Scheme A and B denominator 215 813 yields `9.0273%` (`9.0%` at 1 decimal, or `9.03%` at 2 decimals), rather than the printed `(·09%)` (`0.09%`). Because the sub-scheme components (`5384 + 14 098`) sum exactly to `19 482`, the count is consistent and the printed percentage reflects a 100-fold decimal-shift error. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t3-nohiv-schemea-icu` (`contingency`): In Table 3, the Scheme A `No HIV or unknown` subgroup prints `140` vaccinated and `431` unvaccinated critical/intensive care admissions (`571` total events). In Table 2, total Scheme A critical/intensive care admissions across the entire cohort (both HIV-negative/unknown and HIV-positive) are `19` vaccinated and `110` unvaccinated (`129` total events). Thus the subgroup numerator sum exceeds the total Scheme A cohort ICU sum by `442` events, demonstrating that the hospital-admission counts (`140/19 131` and `431/19 068`) were duplicated into the adjacent intensive-care cells. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t1-all-hcw-sex` (`contingency`): Total vaccinated female and male counts (`357 401 + 119 701 = 477 102`) sum to the cohort total and reproduce `74.9%` and `25.1%` cleanly. Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct04838795` (`registry_diff`): NCT04838795 was submitted on 2021-02-17 (same date as enrollment start, 0 days lag, prospective), lists actual enrollment `477 102` matching all vaccinated participants, and aligns on severe COVID-19 hospitalisation, ICU/CCU admission, and death primary outcomes. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed defects are localised transcription errors rather than analytical failures in the vaccine-effectiveness model. For Table 1, changing `(·09%)` to `(9·0%)` reconciles `19 482 / 215 813` while leaving matched vaccination covariates (`20 163`, `9.3%`) untouched. For Table 3, notice that `No HIV or unknown` critical/intensive care vaccine effectiveness is printed as `85% (76 to 92)`, which aligns closely with Scheme A's overall ICU effectiveness (`83%`) and with roughly `19` vaccinated vs `110` unvaccinated ICU events rather than with `140/19 131` vs `431/19 068` (whose hospitalisation VE is printed as `68%`). Similarly, total person-years in the `No HIV or unknown` hospitalisation and ICU columns are printed with identical denominators (`19 131` and `19 068`), whereas the death column prints `19 147` and `19 101`, confirming block copy-paste of `140/19 131 431/19 068` across adjacent columns.

## Falsification Checks & Alternative Explanations

We checked Table 1 footnotes (`"Data are n (%) or median (IQR)"`) to rule out an alternative regional denominator for `19 482`; in the same column, all other provinces divide by `215 813` (`11 597 / 215 813 = 5.4%`, `66 465 / 215 813 = 30.8%`), confirming `215 813` is the intended denominator. We also checked whether Scheme A+B matched unvaccinated sex counts in Table 1 (`165 452 + 50 362 = 215 814` vs header `n=215 813`) explained anything related to Eastern Cape; that 1-person sex-row discrepancy across `165 452 + 50 362` (and `72 093 + 26 992 = 99 085` vs `99 084`) cannot produce `0.09%`. For Table 3, we confirmed Table 2 Scheme A ICU events (`19` and `110`) against `para290` (`"19 in scheme A and 44 in scheme B"`) and against age-stratum sums in Table 3 (`8 + 11 = 19` vaccinated Scheme A ICU events; `44 + 67 = 111` unvaccinated across bootstrap averaging), ruling out any interpretation under which `140` or `431` could represent Scheme A ICU admissions.

## Limitations & Scope of Verdict

Because `para220` states that point estimates and confidence intervals derive from 500 bootstrap iterations over stochastic matching, slight differences between ratio-of-means and printed VE estimates or one-event rounding variations across summed Table 3 subgroups (`44 + 67 = 111` vs `110`) are expected analytical artefacts and are not counted as defects. One additional non-counted transposition is noted in Table 2: Scheme B vaccinated hospitalisation person-years prints `23 462` rather than `23 642` (`43 770 - 20 128`, matching Table 3 `4660 + 18 982 = 23 642`). All primary Table 2 effectiveness findings remain unaffected by the two confirmed table defects.
