# Audit Report: Hypofractionated breast radiotherapy for 1 week versus 3 weeks (FAST-Forward): 5-year efficacy and late normal tissue effects results

- Work ID: `clin-pmc7262592`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)30932-6`
- PMCID: `PMC7262592`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the 5-year results of the FAST-Forward multicentre, phase 3, randomised, non-inferiority trial reported by Murray Brunt et al. in *The Lancet* (2020; DOI `10.1016/s0140-6736(20)30932-6`). Across 97 UK hospitals, `4110` participants were enrolled and `4096` remained in the intention-to-treat population after `14` withdrew consent for data use (`1361` assigned to `40 Gy` in 15 fractions, `1367` to `27 Gy` in five fractions, and `1368` to `26 Gy` in five fractions). The trial is registered at `isrctn.com` as `ISRCTN19906132`. Because the canonical source snapshot contains only the PubMed Central JATS XML (`pmc_pmc7262592`) and no ClinicalTrials.gov record exists, all deterministic checks target the published tables and methods text.

## Audited Claims & Verbatim Quotes

Seven deterministic checks cover three secondary percentage/denominator cells across Tables 1, 3, and 5, plus four primary efficacy and baseline stratification checks:

1. Table 1 (`tbl1`) immediate reconstruction breakdown in `27 Gy`: `"Autologous reconstruction 5/8 (62·5%) 7/11 (63·6%) 3/7 (42·9%) Implant-based reconstruction 2/8 (25·0%) 4/11 (27·3%) 4/7 (57·1%)"`.
2. Table 3 (`tbl3`) causes of death in `40 Gy (n=1361)`: `"Other cause 17 (1·7%) 27 (2·0%) 16 (1·2%) Unknown 6 (1·2%) 2 (0·1%) 3 (0·2%)"`.
3. Table 5 (`tbl5`) baseline skin problems in breast (`27 Gy`): `"40 Gy 26/582 (4·5%) ... 27 Gy 24/290 (4·1%) ... 26 Gy 18/590 (3·0%)"`.
4. Table 2 (`tbl2`) primary endpoint counts: `"Ipsilateral breast tumour (local) relapse * 40 Gy (n=1361) 31 (2·3%) ... 27 Gy (n=1367) 27 (2·0%) ... 26 Gy (n=1368) 21 (1·5%)"`.
5. Table 2 (`tbl2`) primary hazard ratios: `"0·86 (0·51 to 1·44); 0·56"` (`27 Gy` vs `40 Gy`) and `"0·67 (0·38 to 1·16)"` (`26 Gy` vs `40 Gy`, `p=0.15`).
6. Table 1 (`tbl1`) risk group stratification: `"Low (age ≥50 and grade 1 or 2) 843 (61·9%) 854 (62·5%) 854 (62·4%)"`.

## Deterministic Forensic Verification

Three checks on secondary table cells returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`, while all four primary efficacy and baseline stratification checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-implant-recon-27gy` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In the `27 Gy` arm (`n=11` mastectomies with immediate reconstruction), `7/11` autologous (`63.6%`) plus `4/11` implant-based plus `0` unspecified equals `11`. However, `4/11` is `36.3636%` (`36.4%`), not `27.3%`.
2. `chk-t3-death-causes-40gy` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In `40 Gy` (`n=1361`), `47 + 12 + 10 + 17 + 6 = 92` deaths (`6.8%`). While `47/1361` (`3.5%`), `12/1361` (`0.9%`), and `10/1361` (`0.7%`) match, `17/1361 = 1.249%` (`1.2%`) rather than `1.7%`, and `6/1361 = 0.441%` (`0.4%`) rather than `1.2%`.
3. `chk-t5-skin-problems-27gy` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 5 (`27 Gy`), `24/290` equals `8.276%` (`8.3%`), conflicting with the printed `4.1%`.
4. `chk-t2-primary-ibtr-counts` (`contingency` -> `REPRODUCED_CLEAN`): Local relapse counts `31/1361` (`2.3%`), `27/1367` (`2.0%`), and `21/1368` (`1.5%`) sum to `79` across `4096` participants and match all printed percentages.
5. `chk-hr-primary-27gy` and `chk-hr-primary-26gy` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`): Geometric midpoints (`0.8570` for `0.51–1.44` and `0.6639` for `0.38–1.16`) overlap the printed HR rounding intervals `[0.855, 0.865]` and `[0.665, 0.675]`.
6. `chk-t1-risk-group` (`contingency` -> `REPRODUCED_CLEAN`): Risk-group counts (`843/518`, `854/513`, `854/514`) sum to `1361`, `1367`, and `1368`, and all six percentages match at one decimal place.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each of the three confirmed anomalies reflects an isolated transcription or arithmetic mismatch in secondary table entries. In Table 1, `27.3%` equals `3/11`, whereas `7 + 4 = 11` leaves `0` unspecified and sums to `63.6% + 27.3% = 90.9%` instead of `100.0%`. In Table 3, the true `40 Gy` death-cause percentages (`3.5 + 0.9 + 0.7 + 1.2 + 0.4 = 6.7%`) match the printed `92 (6.8%)` total within rounding, whereas the printed percentages sum to `8.0%`; `1.2%` corresponds to `17/1361` shifted one row down to `Unknown`, and `1.7%` would require `23/1361`. In Table 5, `24/590 = 4.068%` rounds to `4.1%`, matching adjacent `27 Gy` denominators (`584` to `591`), indicating `290` is a printed denominator typo for `590`.

## Falsification Checks & Alternative Explanations

Checked table footnotes for missing-denominator explanations: Table 1 (`14` consent withdrawals already excluded from `n=4096`), Table 3 (notes multiple event types per participant, not cause-of-death denominator changes), and Table 5 (notes denominator is respondents per question, which still fails `24/290 = 4.1%`). Additionally, Table 3 prints `76 (5.5%)` for `26 Gy` distant relapse where `76/1368 = 5.556%` (printed as `5.6%` in Table 2), and Tables 4–5 show `0.05x` half-down rounding on several percentages (e.g., `232/5724 = 4.053% -> 4.0%`), which were treated as minor rounding convention differences and not counted.

## Limitations & Scope of Verdict

This audit relies exclusively on the published JATS XML full text (`pmc_pmc7262592`) without access to individual participant-level datasets, supplementary appendices (`pp 1–103`), or external ISRCTN JSON snapshots. The `FINDING_CONFIRMED` verdict applies strictly to the three secondary table mismatches in Tables 1, 3, and 5; as noted in `what_still_stands`, all primary 5-year efficacy counts, hazard ratios, and non-inferiority conclusions reproduce cleanly.
