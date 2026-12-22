# Audit Report: Association between FDA and EMA expedited approval programs and therapeutic value of new medicines: retrospective cohort study.

- Work ID: `appl-pmc7537471`
- Track: `applied-econ`
- DOI: `10.1136/bmj.m3434`
- PMCID: `PMC7537471`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The audited source is the cached JATS XML for PMC7537471 (`pmc_pmc7537471`, `jats_xml`, SHA-256 `6f807537b3c0184c3c81e38b1fef846bad7c479eb44bb740dda91a61ff4065f1`). The paper reports a retrospective cohort of new drugs approved by the US Food and Drug Administration (FDA) and the European Medicines Agency (EMA) between 2007 and 2017, with therapeutic-value ratings from five independent organizations. The printed Table 3 gives 320 FDA approvals and 268 EMA approvals, and 267 drugs with at least one rating. Precheck found five tables, two figures and no supplement, and it surfaced no retraction, expression of concern or other prior scrutiny. The figures were not used as a source of numbers.

Only the printed aggregate tables and the Results text were recomputed. The individual-level data behind the adjusted logistic regressions in Table 4 and the time-trend models behind Figure 1 are not in the source, so those models were not re-estimated.

## Audited Claims & Verbatim Quotes

The audited claims are the counts and percentages in Table 3, the group comparisons of high-rating proportions in the Results section, and the adjusted estimates in Table 4 and Table 5. The quotes below were extracted with `desk.py quote`.

- Methods: "considered two tailed P values under 0.05 to be statistically significant".
- FDA expedited versus non-expedited: "45% (69/153) of expedited drugs" and "13% (15/114) of non-expedited drugs (P<0.001)".
- EMA accelerated assessment: "67% (18/27) v 27% (65/240); P<0.001".
- EMA conditional marketing authorisation: "31% (4/13) v 31% (79/254); P=0.98".
- Table 3: "Approval year: 2007-11 110 (34) 100 (37) 2012-17 210 (66) 168 (63)" and "EMA 2007-17 (n=268)" with the therapeutic-area block.

## Deterministic Forensic Verification

Three contingency-table count checks were run and sealed (chk-1, chk-2, chk-3). Each check recomputes the printed group totals from the printed counts and reproduces the printed percentages from their counts and denominators. Every numeric parameter is bound to a printed token in a verbatim source quote.

- chk-1, Table 3 therapeutic area: the FDA column sums to 320 and the EMA column sums to 268. Eleven printed percentages reproduce at their printed rounding. The EMA alimentary percentage is discussed under discrepancies and was not used as a percentage input.
- chk-2, Table 3 approval year: 110 + 210 = 320 (FDA) and 100 + 168 = 268 (EMA). Printed percentages 34, 66, 37 and 63 reproduce.
- chk-3, Table 3 EMA expedited programs: 229 + 39 = 268. Printed percentages 85 and 15 reproduce.

Sibling partitions were run as well, as required before counting any conservation check. The FDA expedited-program counts (139 + 63 + 72 + 46) sum to 320, and the printed 43, 20, 23 and 14 reproduce. The value 72/320 = 22.5 is printed as 23 under round-half-up, which is a tie at the rounding bound, so that partition was explained rather than sealed. No sibling partition failed.

The four two-by-two significance tests were recomputed by hand from the printed counts together with derived non-high cells. The FDA expedited comparison (69 of 153 versus 15 of 114) gives chi-square p = 2.7e-8 and Fisher exact p = 1.4e-8. The FDA program-count comparison gives chi-square p = 0.0006 with two degrees of freedom. The EMA accelerated assessment comparison (18 of 27 versus 65 of 240) gives chi-square p = 2.5e-5 and Fisher exact p = 8.6e-5. The EMA conditional marketing authorisation comparison (4 of 13 versus 79 of 254) gives chi-square p = 0.98. All four agree with the printed decisions. These are not sealed, because two cells in each table are derived rather than printed, and the kernel binds only printed tokens.

Table 5 point estimates were recomputed from implied counts, and the Clopper-Pearson intervals reproduce to 0.1 point for the rows checked. Every printed AUC equals (sensitivity + specificity) / 2 to two decimals, which is an arithmetic identity for a binary indicator. These are explained in the inventory rather than sealed.

Rows run: three sealed count checks (chk-1 to chk-3), four recomputed two-by-two tests (explained, not sealed), eleven Table 4 rows (untested as regressions, with rounding-feasible Wald P values computed), and the Table 5 rows. Rows sealed: three. Rows near a threshold: the EMA blood and cardiovascular row in Table 4 (printed P 0.06, rounding-feasible range 0.040 to 0.061), which straddles 0.05 only under rounding; and the FDA-only versus both comparison in the Results text, discussed below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the counting path used by the sealed checks: printed group counts and totals are checked against printed partition totals and printed percentages. The two-by-two significance tests use the highly rated count and the rated denominator for each group. The FDA expedited and non-expedited groups have 153 and 114 rated drugs, and the EMA accelerated-assessment and non-accelerated groups have 27 and 240.

For the Table 4 odds ratios, the rounding-feasible Wald P range was computed over the full rounding interval of each printed odds ratio and interval bound. For the time-trend odds ratio of 1.00 (0.92 to 1.08), the feasible range is 0.896 to 0.996, which contains the printed P=0.92. For the FDA-only versus both comparison, the printed odds ratio of 3.02 (1.01 to 9.02) implies a Wald P of 0.047 to 0.049, which does not contain the printed P=0.04. The printed 14% and 33% give an odds ratio of 3.03, consistent with the printed 3.02 under rounding.

No counterfactual value was needed to reproduce a printed figure in a sealed check. The one printed P value that falls outside its rounding-feasible range is discussed below.

## Falsification Checks & Alternative Explanations

For each two-by-two comparison, the alternative tests give the same significance decision. The FDA expedited comparison is below 0.001 under the chi-square, Yates-corrected and Fisher tests. The EMA conditional marketing authorisation comparison is 0.98 under both chi-square and Fisher tests. The paper does not name the test, so all three were checked.

The printed percentages use rated denominators (153, 114, 27, 240, 13 and 254), not total approvals. A denominator based on total approvals would give different percentages, so the reproduction uses the rated denominators that the paper prints.

Discrepancies seen, recorded here and left out of the checks:

1. Table 3, EMA "Alimentary and metabolism": the printed cell reads "34 (137)". The count 34 is consistent with the EMA total of 268, and 34/268 = 12.7%, which rounds to 13. The Results text also gives 13% for this group. The "137" is a single-cell typographical error in the percentage, not in the count.
2. Results, FDA-only versus both regulators: the printed P=0.04 for odds ratio 3.02 (1.01 to 9.02). The Wald P implied by the printed interval is 0.047 to 0.049, which rounds to 0.05 at two decimals. This is a printed-truncation pattern. The comparison's denominators are not printed, so the underlying test could not be recomputed. The significance decision (P below 0.05) is unchanged.
3. Table 5, FDA accelerated approval specificity: the printed upper bound is 94.2. The Clopper-Pearson interval for 165 of 183 gives 94.1, a difference of 0.1 point, inside the 0.2-point tolerance.
4. Results text, EMA accelerated assessment AUC: printed as "0.54% to 0.63", where Table 5 prints 0.54 to 0.63. This is a typesetting error with no effect on the value.
5. Table 5, breakthrough therapy row: the subgroup denominators are not printed, so sensitivity 56.5% and specificity 83.3% could not be recomputed.
6. Results text gives the breakthrough interval upper bound as 12.0, and Table 4 prints 11.99. This is rounding.

No whole-row duplication was found in the printed tables.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN rests on three sealed count-consistency checks on printed Table 3 counts and their printed percentages. Those three checks are the only substantive checks in the bundle. The two-by-two significance recomputations agree with the printed decisions but are not sealed. The verdict does not test the adjusted logistic regressions in Table 4, the time-trend models behind Figure 1, the classification of drugs into ratings, or the validity of the expedited-program coding, because none of these can be recomputed from the printed material.

Precheck listed no supplement, and no analysis code is part of the source. The figures were used only to confirm which groups they show, and no number was read from a figure image. The verdict is limited to the arithmetic and significance decisions that the printed tables and text make, and it makes no statement about the quality of the underlying regulatory or rating data.
