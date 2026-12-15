# Audit Report: Laparoscopic supracervical hysterectomy versus endometrial ablation for women with heavy menstrual bleeding (HEALTH): a parallel-group, open-label, randomised controlled trial

- Work ID: `clin-pmc6891255`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31790-8`
- PMCID: `PMC6891255`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the HEALTH randomised controlled trial published in The Lancet in 2019 (DOI `10.1016/s0140-6736(19)31790-8`), classed under the clinical-trials track. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc6891255`), recorded with its SHA-256 hash in `source_snapshot.json`.

The trial enrolled 660 women younger than 50 years across 31 UK hospitals and randomly assigned 330 to laparoscopic supracervical hysterectomy and 330 to second-generation endometrial ablation. Co-primary outcomes at 15 months after randomisation were patient satisfaction (n=278 and n=280 analysed) and condition-specific quality of life on the menorrhagia multi-attribute quality-of-life scale (MMAS; n=262 and n=268 analysed). The trial was registered with ISRCTN49013893.

## Audited Claims & Verbatim Quotes

Seven deterministic checks were executed across Table 1, Table 2, and Results prose (`sec[@id='cesec90']`). For the secondary endpoint of recommending treatment to a friend, Results prose prints: "263 [97%] of 271 women vs 246 [90%] of 280 women; adjusted OR 4·52, 95% CI 2·14-9·53; p<0·0001; appendix p 37", whereas Table 2 prints "263/271 (97%) 246/280 (88%)". For the exploratory subgroup with fibroids, Results prose prints: "OR 7·27, 95% CI 2·32-41·8; p=0·0019; appendix p 32".

For the co-primary endpoints, Table 2 prints satisfaction category counts of 211, 40, 19, and 8 out of 278 versus 158, 57, 29, and 36 out of 280 (adjusted OR 2.53, 95% CI 1.83-3.48; p<0.0001) and MMAS category counts of 180, 50, 17, and 15 out of 262 versus 146, 59, 34, and 29 out of 268 (adjusted OR 1.87, 95% CI 1.31-2.67; p=0.00058).

## Deterministic Forensic Verification

1. `chk-prose-recommend-pct` (contingency). In Results prose, `246/280` is reported as `90%`, whereas `246/280 = 87.857%`, which rounds to `88%` as printed in Table 2. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-or-fibroids-7-27` (table ratio midpoint). For `OR 7.27, 95% CI 2.32-41.8; p=0.0019`, the geometric midpoint of 2.32 and 41.8 is 9.848 (asymmetry z = 0.4114), outside the rounding interval for 7.27, and no asymmetric CI method is disclosed in the Methods. Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
3. `chk-t2-satisfaction-4x2` (contingency). All eight Table 2 satisfaction cell counts sum to 278 and 280 and all printed percentages (76, 14, 7, 3; 56, 20, 10, 13) reproduce at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-mmas-4x2` (contingency). All eight Table 2 MMAS cell counts sum to 262 and 268 and all printed percentages (69, 19, 6, 6; 54, 22, 13, 11) reproduce at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
5. `chk-or-primary-satisfaction` (table ratio midpoint). The co-primary satisfaction `OR 2.53 (95% CI 1.83-3.48)` has geometric midpoint 2.524 (asymmetry z = 0.0155). Verdict: `REPRODUCED_CLEAN`.
6. `chk-or-primary-mmas` (table ratio midpoint). The co-primary MMAS `OR 1.87 (95% CI 1.31-2.67)` has geometric midpoint 1.870 (asymmetry z = 0.0006) and implied Wald p = 0.000592, matching Table 2 (`p=0.00058`). Verdict: `REPRODUCED_CLEAN`.
7. `chk-baseline-carlisle-t1` (baseline Carlisle). Across six Table 1 baseline variables (age, BMI, haemoglobin, SF-12 PCS, SF-12 MCS with bracketed valid Ns, and heavy periods), the correlation-adjusted Stouffer p value is 0.0974. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `246/280`, exact arithmetic gives `87.857%` (`88%`), matching Table 2 (`246/280 [88%]`). The `90%` figure in Results prose exceeds the exact value by 2.14 percentage points and does not match any rounding convention.

For `OR 7.27 (95% CI 2.32-41.8; p=0.0019)`, a symmetric log-scale interval around `ln(7.27) = 1.9838` with lower bound `2.32` would have upper bound `22.78`, whereas an interval with upper bound `41.8` would have lower bound `1.26`. The implied Wald p value from the printed CI width (`log SE = 0.7376`) is `0.0072` compared with the printed `p=0.0019`. In contrast, all 14 other odds ratios and hazard ratios reported in the main text and Table 2 display log-scale symmetry with asymmetry z <= 0.14.

## Falsification Checks & Alternative Explanations

For `OR 7.27 (95% CI 2.32-41.8)`, the Methods state that ordinal logistic regression was used with centre as a random effect and interaction terms for subgroup analyses, without disclosing any asymmetric CI method such as profile-likelihood, exact logistic, or bias-corrected bootstrap bounds. However, `appendix p 32` is external to the JATS XML, so an undisclosed asymmetric interval method in the supplement or a single-bound typographical error cannot be distinguished from the main paper alone.

Additional uncounted editorial discrepancies observed in the JATS XML include: (a) Results prose reports `p=0.0058` for the co-primary MMAS comparison where both the Abstract and Table 2 print `p=0.00058`; (b) the Table 1 first-arm column header reads `Laparoscopic supracervical endometrial ablation` instead of `Laparoscopic supracervical hysterectomy`; and (c) the Discussion states "one in five for endometrial ablation" stayed >24 h, whereas Table 3 prints `16/303` (`5%`, or one in twenty).

## Limitations & Scope of Verdict

This audit covers only the JATS full-text XML (`pmc_pmc6891255`); supplementary appendix pages (`pp 1-42`) and the ISRCTN49013893 record were not included in the source snapshot. The verdict `FINDING_CONFIRMED` is grounded in the verified `90%` vs `88%` (`246/280`) prose contingency mismatch and the undisclosed log-scale asymmetry of the fibroids subgroup `OR 7.27 (2.32-41.8)`. All co-primary trial endpoints and baseline randomization checks stand cleanly.
