# Audit Report: Antibiotics for lower respiratory tract infection in children presenting in primary care in England (ARTIC PC)

- Work ID: `clin-pmc8542731`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01431-8`
- PMCID: `PMC8542731`
- Journal: The Lancet (2021)

## Target Work & Canonical Source Anchors

The target is the ARTIC PC double-blind, randomised, placebo-controlled trial published in The Lancet (DOI `10.1016/s0140-6736(21)01431-8`, PMCID `PMC8542731`, OpenAlex cited-by count 64). The trial enrolled 438 children aged 6 months to 12 years across 56 general practices in England between Nov 9, 2016, and March 17, 2020, and included 432 children in the intention-to-treat analysis after six withdrew permission for data use (221 allocated to amoxicillin and 211 to placebo). The canonical source anchor in `source_snapshot.json` is the JATS XML full text (`pmc_pmc8542731`), hashed by SHA-256. The trial was registered with ISRCTN (`ISRCTN79914298`), so no ClinicalTrials.gov JSON source is present. Five tables and two figure captions appear in the XML. No figure image was read, and no value in this audit was extracted from a figure.

## Audited Claims & Verbatim Quotes

Four sets of published figures were audited against the JATS XML text:

1. Table 1 baseline sex distribution (`tbl1`): `"Baseline characteristics of all participants Placebo group (n=211) Antibiotics group (n=221) Sex Female 99 (47%) 100 (45%) Male 112 (53%) 121 (55%)"`.
2. Table 2 continuous baseline clinical variables (`tbl2`): `"Baseline severity * 1·6 (0·3) 1·6 (0·3) Cough severity 1·9 (1·1) 2·0 (1·1)"` alongside physician and parent unwell ratings (`5·5 [1·7]` vs `5·5 [1·6]`; `3·8 [1·7]` vs `3·7 [1·7]`), temperature (`37·3 [0·8; n=208]` vs `37·2 [0·8; n=220]`), oxygen saturation (`97·3 [1·6; n=166]` vs `97·3 [1·6; n=170]`), heart rate (`112·0 [20·3; n=207]` vs `111·8 [17·9; n=213]`), and respiratory rate (`24·8 [6·8; n=198]` vs `25·4 [7·1; n=213]`).
3. Table 4 primary outcome (`tbl4`): `"Duration of moderately bad or worse (score ≥3) symptoms in days 6 (4 to 15) 5 (4 to 11) Hazard ratio 1·13 (0·90 to 1·42)"`.
4. Table 4 secondary reconsultation odds ratio (`tbl4`): `"Return with new or worsening symptoms 38% 30% Odds ratio 0·71 (0·46 to 1·09); risk ratio 0·80 (0·58 to 1·05)"`.

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-sex` (`contingency`): Sex counts sum to 211 (99 female, 112 male) in the placebo group and 221 (100 female, 121 male) in the antibiotics group, matching the 432-participant intention-to-treat total. Recomputed percentages (46.92%, 53.08%, 45.25%, 54.75%) match the printed 0-decimal values (47%, 53%, 45%, 55%). Derived two-sided Fisher exact p is 0.772 (unprinted).
2. `chk-t2-carlisle` (`baseline_carlisle`): Across all eight continuous baseline variables in Table 2 using exact per-variable sample sizes, the correlation-adjusted Stouffer Z (rho=0.5) is -2.9864 (two-sided p=0.002823 > 0.001) and the Fisher combined p is 0.9250. No baseline distribution anomaly was detected.
3. `chk-t4-primary-hr` (`table_ratio_and_subgroup`): For HR 1.13 (95% CI 0.90 to 1.42), the geometric midpoint is 1.1305 (asymmetry z=0.004), and the bound-rounding interval overlaps the printed 2-decimal estimate.
4. `chk-t4-reconsult-or` (`table_ratio_and_subgroup`): For OR 0.71 (95% CI 0.46 to 1.09), the geometric midpoint is 0.7081 (asymmetry z=0.012), matching the printed 2-decimal estimate.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each verified statistic depends solely on printed cell counts, continuous summary parameters with exact per-variable denominators, or regression effect bounds. In the Carlisle-Stouffer baseline check, three variables rounded to one decimal place (baseline severity 1.6 vs 1.6, physician rating 5.5 vs 5.5, and oxygen saturation 97.3 vs 97.3) yield two-sample p=1.0, producing an unadjusted independent Stouffer Z of -6.3351. Once correlation (rho=0.5) and rounding granularity are accounted for, the correlation-adjusted two-sided p (0.002823) remains above the 0.001 threshold and Fisher's combined p (0.9250) shows no departure from uniform randomisation.

For ratio sensitivity, Table 4 also prints risk ratios alongside logistic-regression odds ratios (for example, RR 0.80 [0.58 to 1.05] alongside OR 0.71 [0.46 to 1.09], and RR 1.20 [0.87 to 1.55] alongside OR 1.33 [0.81 to 2.17]). Because risk ratios derived from logistic regression models are nonlinear transformations of predicted probabilities rather than direct log-linear parameter estimates, they are not expected to satisfy exact log-scale symmetry and were not tested under that assumption.

## Falsification Checks & Alternative Explanations

All denominator variations in Tables 1, 2, and 3 were checked against footnote disclosures. Missingness in Table 2 (such as n=208 and n=220 for temperature, and n=166 and n=170 for oxygen saturation) is explicitly printed inside each cell, and complete-case outcome denominators in Table 3 (n=156 and n=161 for primary duration, totaling 317/432 = 73.4%) match the text. No undisclosed denominator or margin mismatch was observed across Tables 1 through 5. In Table 5, every printed interaction term and subgroup hazard ratio (each reported with 99% CIs except the chest-signs subgroup at 95% CI, as footnoted) aligns with log-scale symmetry.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four audited checks and does not inspect individual-level diary entries, the 100-fold multiple-imputation datasets, supplementary appendix tables (pp 1–13), or microbiological PCR counts. Because the trial is registered in ISRCTN (`ISRCTN79914298`) rather than ClinicalTrials.gov, no automated `registry_diff` check was executed against an NCT JSON record.
