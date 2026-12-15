# Audit Report: Triple combination of interferon beta-1b, lopinavir-ritonavir, and ribavirin in the treatment of patients admitted to hospital with COVID-19

- Work ID: `clin-pmc7211500`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31042-4`
- PMCID: `PMC7211500`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the phase 2 open-label randomised controlled trial reported by Hung et al. in *The Lancet* (2020; DOI `10.1016/s0140-6736(20)31042-4`), evaluating triple antiviral therapy (interferon beta-1b, lopinavir–ritonavir, and ribavirin) versus lopinavir–ritonavir alone in 127 hospitalised adults with COVID-19 across six Hong Kong hospitals. Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML full text (`pmc_pmc7211500`) and the ClinicalTrials.gov registry record `NCT04276688` (`ctgov_nct04276688`).

The trial screened 144 patients between Feb 10 and March 20, 2020, excluded nine for eligibility criteria and eight who declined, and randomly assigned 127 patients (86 to the combination group and 41 to the control group). Within the combination group, 52 patients admitted less than 7 days from symptom onset received interferon beta-1b plus lopinavir–ritonavir and ribavirin, while 34 admitted at 7 days or more received lopinavir–ritonavir and ribavirin only.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover Table 4 adverse event percentages and p-values, Table 1 sex counts, ClinicalTrials.gov registration alignment, and primary and secondary Cox hazard ratios:

1. Table 4 (`tbl4`) sinus bradycardia row: `"Sinus bradycardia 3 (4%) 1 (2%) 0·77"`.
2. Table 4 (`tbl4`) increased alanine aminotransferase row: `"Increased alanine aminotransferase 11 (13%) 7 (17%) 0·32"`.
3. Table 1 (`tbl1`) sex distribution: `"Combination group (n=86) Control group (n=41) ... Sex Men 45 (52%) 23 (56%) Women 41 (48%) 18 (44%)"`.
4. Registry reference (`cesec80`): `"The study is registered with ClinicalTrials.gov , NCT04276688 ."`; primary outcome (`cesec70`): `"The primary endpoint was time to achieve a negative RT-PCR result for SARS-CoV-2 in a nasopharyngeal swab sample."`
5. Primary endpoint hazard ratio (`cesec100`): `"HR 4·37 [95% CI 1·86-10·24], p=0·0010"`.
6. Secondary NEWS2 recovery hazard ratio (`cesec100`): `"HR 3·92 [95% CI 1·66-9·23], p<0·0001"`.

## Deterministic Forensic Verification

Two checks on Table 4 produced `CONTINGENCY_MARGIN_IMPOSSIBILITY` findings, while the remaining four checks reproduced cleanly:

1. `chk-t4-sinus-bradycardia` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In the combination group (`n=86`), `3` events equal `3.4884%`, which rounds to `3%` at zero decimal places under both half-up and half-even rounding, not the printed `4%`. In the control group (`n=41`), `1/41 = 2.439%` rounds correctly to `2%`. Elsewhere in the same manuscript, `3/86` is printed as `3 (3%)` in Table 1 (`Thyroid disease`) and Table 2 (`Non-invasive ventilator support`).
2. `chk-t4-alt-p` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): For increased alanine aminotransferase (`11/86 [13%]` vs `7/41 [17%]`), the Statistical analysis section specifies the chi-squared test for categorical variables. Recomputed two-sided p-values are `0.5176` (uncorrected Pearson chi-squared), `0.7077` (Yates-corrected), and `0.5889` (Fisher exact), whereas Table 4 prints `0·32` (minimum gap `0.1976`). Neither value crosses `alpha = 0.05`.
3. `chk-t1-sex-by-arm` (`contingency` -> `REPRODUCED_CLEAN`): Men (`45`, `23`) and women (`41`, `18`) sum to `86` and `41` per arm (`127` total, `68` men and `59` women), and all four percentages (`52%`, `48%`, `56%`, `44%`) match exact rounding.
4. `chk-registry-nct04276688` (`registry_diff` -> `REPRODUCED_CLEAN`): `NCT04276688` lists start date `2020-02-10` and first submission `2020-02-11` (`1` day), actual enrollment `127` matching `86 + 41`, and primary outcome `"Time to negative NPS"` (`Up to 1 month`), matching the paper.
5. `chk-hr-primary-nps` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`): The geometric midpoint of `1.86` and `10.24` is `4.3642` (bound-rounding interval `4.3573` to `4.3711`), overlapping the printed `4.37` rounding interval `[4.365, 4.375]`.
6. `chk-hr-news2-zero` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`): The geometric midpoint of `1.66` and `9.23` is `3.9143` (bound-rounding interval `3.9073` to `3.9213`), overlapping the printed `3.92` rounding interval `[3.915, 3.925]`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under integer event counts and `n = 86`, printing `4%` for sinus bradycardia would require `4` events (`4/86 = 4.65%`), which contradicts the Results text stating `"Sinus bradycardia was reported by four (3%) patients"` across all 127 participants (`3 + 1 = 4`). Treating `3/86 = 3.49%` as `4%` is consistent with ceiling rounding (`ceil(3.49) = 4`), whereas Tables 1 and 2 apply nearest-integer rounding (`3%`) to `3/86`. For increased alanine aminotransferase, reproducing `p = 0.32` under a two-sided Pearson chi-squared test with `n = 127` would require a larger group difference (for instance `10/86` vs `8/41`, `p = 0.256`, or `11/86` vs `8/41`, `p = 0.370`), whereas `11` and `7` yield `p = 0.5176`.

## Falsification Checks & Alternative Explanations

Methods state that safety was assessed in all patients receiving at least one dose and no patient withdrew before dosing, ruling out an unstated smaller denominator for Table 4 (`n < 86`, e.g., `3/75 = 4.0%`, is contradicted by `30/86 = 35%`, `34/86 = 40%`, and `11/86 = 13%` in the same column). For the `p = 0.32` value, one-sided Fisher exact (`p = 0.371`) and one-sided Pearson chi-squared (`p = 0.259`) tests also do not equal `0.32`. Additional minor non-counted observations in the paper: Table 4 also shows modest p-value differences for fever (`32/86` vs `16/41`, printed `0.73` vs `0.844` chi-squared) and diarrhoea (`34/86` vs `18/41`, printed `0.54` vs `0.640` chi-squared), and Table 1 labels `"High-resolution CT (performed in 22 patients)"` while listing `14 (16%)` and `6 (15%)` (`14 + 6 = 20`).

## Limitations & Scope of Verdict

This audit relies strictly on the published JATS XML and ClinicalTrials.gov record without individual participant-level datasets or the supplementary appendix. The `FINDING_CONFIRMED` verdict applies specifically to the Table 4 sinus bradycardia percentage rounding discrepancy (`4%` vs `3.49%`) and alanine aminotransferase p-value mismatch (`0.32` vs `0.5176`). As summarised in `what_still_stands`, the primary nasopharyngeal viral clearance endpoint (`HR 4.37`), registry alignment, baseline counts, and clinical recovery endpoints reproduce cleanly.
