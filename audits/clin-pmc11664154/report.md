# Audit Report: NALIRIFOX versus nab-paclitaxel and gemcitabine in treatment-naive patients with metastatic pancreatic ductal adenocarcinoma (NAPOLI 3): a randomised, open-label, phase 3 trial

- Work ID: `clin-pmc11664154`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)01366-1`
- PMCID: `PMC11664154`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the phase 3 NAPOLI 3 trial in The Lancet (DOI 10.1016/s0140-6736(23)01366-1), audited under the clinical-trials track. The canonical anchors are the JATS XML full text (`pmc_pmc11664154`) and the ClinicalTrials.gov record NCT04083235 (`ctgov_nct04083235`), both hashed in `source_snapshot.json`. Note that the Introduction also cites NCT02551991 for an earlier phase 1/2 trial; NAPOLI 3 itself is NCT04083235 (and EudraCT 2018-003585-14).

All numerical values below are printed unless labelled as derived. Between Feb 19, 2020, and Aug 17, 2021, 770 patients were randomly assigned (383 NALIRIFOX, 387 nab-paclitaxel and gemcitabine) in the intention-to-treat population, and 749 received at least one dose (370 vs 379) in the safety population. The JATS file contains three tables (Tables 1, 2, and 3) and three figure captions; no figure image was read.

## Audited Claims & Verbatim Quotes

Six claims were checked: Table 1 sex counts (`Sex Female 179 (47%) 157 (41%) Male 204 (53%) 230 (59%)`), Table 2 overall response counts (`160` and `140`, `41·8%` and `36·2%`, `OR 1·26 (0·95-1·69) p=0·11`), ClinicalTrials.gov registration (`NCT04083235`), overall survival hazard ratio (`HR 0·83 (0·70-0·99) p=0·036`), progression-free survival hazard ratio (`HR 0·69 (0·58-0·83) p<0·0001`), and overall response odds ratio (`OR 1·26 (0·95-1·69) p=0·11`).

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (`contingency`): Sex counts sum to 383 (NALIRIFOX) and 387 (nab-paclitaxel and gemcitabine), totaling 770. All four integer percentages (47%, 53%, 41%, 59%) reproduce at 0 decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-orr` (`contingency`): Objective response counts are 160 of 383 (41.8%) and 140 of 387 (36.2%), matching exact 1-decimal percentages (41.775% and 36.176%). Unadjusted chi-squared p is 0.112, matching printed Cochran-Mantel-Haenszel p=0.11. Verdict: REPRODUCED_CLEAN.
3. `chk-registry-nct04083235` (`registry_diff`): NCT04083235 was submitted on 2019-09-06, 158 days before study start on 2020-02-11, alongside EudraCT 2018-003585-14. Actual enrollment is 770, matching the intention-to-treat total (ratio 1.000), and the registered primary outcome (Overall Survival) matches the published primary outcome (token overlap 1.000). Verdict: REPRODUCED_CLEAN.
4. `chk-t2-os-hr` (`table_ratio_and_subgroup`): For overall survival HR 0.83 (95% CI 0.70-0.99, p=0.036), the derived geometric midpoint is 0.832 (asymmetry z=0.0332) and implied Wald p is 0.0385. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-pfs-hr` (`table_ratio_and_subgroup`): For progression-free survival HR 0.69 (95% CI 0.58-0.83), the derived geometric midpoint is 0.694 (asymmetry z=0.0616). Verdict: REPRODUCED_CLEAN.
6. `chk-t2-orr-or` (`table_ratio_and_subgroup`): For objective response OR 1.26 (95% CI 0.95-1.69, p=0.11), the derived geometric midpoint is 1.267 (asymmetry z=0.0383) and implied Wald p is 0.104. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All primary and secondary efficacy hazard ratios and odds ratios in Table 2 (including duration of response HR 0.67 [0.48-0.93], whose geometric midpoint is 0.668) satisfy log-scale symmetry and p-value consistency. In Table 2, best overall response categories sum to 383 (1+159+99+38+86 = 383) and 387 (1+139+101+56+90 = 387), matching the ITT arm totals exactly, and 1 + 159 = 160 and 1 + 139 = 140 match the overall responder counts.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted: (a) across Tables 1 and 3, six 0-decimal percentages exceed direct 0.5-point rounding tolerance by 0.01 to 0.05 percentage points because exact rates between x.45% and x.49% were rounded to 1 decimal place (x.5%) before rounding up to the nearest integer: Table 1 surgical procedure (25/387 = 6.46%, printed 7%), and Table 3 any dose reductions (220/370 = 59.46%, printed 60%), any serious TEAEs (195/379 = 51.45%, printed 52%), any treatment-related serious TEAEs (98/370 = 26.49%, printed 27%), grade 3-4 diarrhoea (17/379 = 4.49%, printed 5%), and neutrophil count decreased (51/379 = 13.46%, printed 14%). Every raw numerator and denominator is consistent with sequential rounding rather than a data error; (b) in Table 1, "Time from diagnosis of metastatic disease at study entry to randomisation, weeks" prints "Mean (SD)" as `3·6 (2%)` and `3·9 (2%)`, a unit formatting typo (`%` instead of weeks for the SD).

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the verified Table 1 and Table 2 counts, Table 2 effect sizes and 95% confidence intervals, and NCT04083235 alignment. It does not re-estimate stratified Cox models, Kaplan-Meier survival probabilities, or appendix tables outside the JATS XML and registry JSON.
