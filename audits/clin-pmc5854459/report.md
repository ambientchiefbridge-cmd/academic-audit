# Audit Report: Antiplatelet therapy with aspirin, clopidogrel, and dipyridamole versus clopidogrel alone or aspirin and dipyridamole in patients with acute cerebral ischaemia (TARDIS): a randomised, open-label, phase 3 superiority trial

- Work ID: `clin-pmc5854459`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)32849-0`
- PMCID: `PMC5854459`
- Journal: The Lancet (2018)

## Target Work & Canonical Source Anchors

This audit examines the TARDIS open-label, blinded-endpoint phase 3 superiority trial comparing triple antiplatelet therapy against guideline therapy in 3096 patients with acute ischaemic stroke or transient ischaemic attack (TIA), published in The Lancet in 2018 (PMCID PMC5854459). The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc5854459`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial was registered with ISRCTN (`ISRCTN47823388`); an automated fetch of the ISRCTN webpage returned a cookie-verification gate rather than registry JSON, so no external registry file was included in `source_snapshot.json`.

The JATS XML contains three tables and two figure entries. No figure images were digitized or inspected.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored directly to verbatim substrings in the JATS XML: (1) a Results sentence stating that `155 (20%) of 953 patients initially randomised presented with a crescendo TIA`; (2) Table 1 sex counts (`1945 [63%]` male, `1151 [37%]` female across `3096` participants); (3) Table 2 primary 90-day ordinal stroke or TIA category counts across `1540` intensive and `1530` guideline participants; (4) the Table 2 primary adjusted common odds ratio `0·90 (0·67-1·20)`, `p=0·47`; (5) the Table 3 ordinal bleeding common odds ratio `2·54 (2·05-3·16)`, `p<0·0001`; and (6) Table 1 continuous baseline characteristics (age, NIHSS, systolic blood pressure, diastolic blood pressure) across `1556` vs `1540` participants.

## Deterministic Forensic Verification

1. `chk-results-crescendo-pct` (contingency). The Results text states `155 (20%) of 953 patients initially randomised presented with a crescendo TIA`. Exact division `155 / 953` equals `16.26%` (`16%` rounded to zero decimals), which differs by `3.74` percentage points from the printed `20%`. Table 1 reports `Crescendo § ¶ 155/773 (20%)` (`155 / 773 = 20.05%`), indicating that the `20%` percentage from the 773-patient crescendo-assessed subset was paired in prose with the larger 953 initial-randomisation TIA denominator. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-sex` (contingency). Male and female counts (`982 + 574 = 1556`; `963 + 577 = 1540`) sum exactly to `3096`, and all six integer percentages (`63%` and `37%`) match exact division. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-primary-ordinal-counts` (contingency). The six ordinal primary-outcome levels sum exactly to `1540` and `1530` (`13+11+22+15+32+1447 = 1540`; `7+9+23+18+48+1425 = 1530`), and all printed percentages reproduce cleanly. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-primary-cor` (table_ratio_and_subgroup). The geometric midpoint of `0.67` and `1.20` is `0.8967`, matching `cOR 0.90` at two decimal places, and the implied Wald p-value (`0.474`) agrees with `p=0.47`. Verdict: REPRODUCED_CLEAN.
5. `chk-t3-bleeding-cor` (table_ratio_and_subgroup). The geometric midpoint of `2.05` and `3.16` is `2.545`, matching `cOR 2.54`, and the implied Wald p-value (`<0.0001`) agrees with `p<0.0001`. Verdict: REPRODUCED_CLEAN.
6. `chk-t1-baseline-carlisle` (baseline_carlisle). Across age, NIHSS, systolic blood pressure, and diastolic blood pressure, the correlation-adjusted Stouffer Z is `-0.0214` (two-sided `p = 0.9829`), consistent with balanced randomised allocation. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To reconcile the `20%` crescendo TIA percentage with `155` events at zero-decimal rounding (`[19.5%, 20.5%)`), the denominator must lie between `757` (`20.48%`) and `794` (`19.52%`). Table 1 supplies the exact denominator `773` (`155/773 = 20.05%`), whereas `953` (`2143 + 953 = 3096`) represents all participants initially randomised with a qualifying diagnosis of TIA prior to post-randomisation reclassification (`838` confirmed TIA) and missing crescendo status (`773` assessed). Using the stated `953` denominator yields `16%` (`16.26%`), not `20%`.

## Falsification Checks & Alternative Explanations

We checked Table 1 footnotes (`§ More than one TIA in previous week`, `¶ Participants with TIA only`) and verified that the prose denominator `953` differs from both the Table 1 TIA count (`838`) and the Table 1 crescendo denominator (`773`). One additional discrepancy was observed in Table 1 (`Current smoker | 784 (26%) | 404 (26%) | 380 (25%)`): `404 + 380 = 784`, and `784 / 3096 = 25.32%` (`25%`), whereas `26%` is printed; because unprinted missingness in baseline smoking status cannot be excluded from the XML alone (though other Table 1 rows with missingness display reduced denominators), that Table 1 row is noted as an uncounted observation rather than a counted defect.

## Limitations & Scope of Verdict

The confirmed discrepancy is limited to the denominator mismatch in the Results sentence (`155 [20%] of 953`). As stated in `what_still_stands`, the primary 90-day efficacy outcome (`cOR 0.90`, `p=0.47`), the primary safety ordinal bleeding outcome (`cOR 2.54`, `p<0.0001`), baseline randomisation balance, and the Table 1 crescendo fraction itself (`155/773`, `20.05%`) are unaffected and reproduced cleanly.
