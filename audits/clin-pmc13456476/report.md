# Audit Report: The role of racial discrimination in medical care: A secondary analysis of the effect of culturally tailored, internet-delivered CBT for insomnia in Black women.

- Work ID: `clin-pmc13456476`
- Track: `clinical-trials`
- DOI: `10.1111/bjc.12556`
- PMCID: `PMC13456476`
- Journal: British Journal of Clinical Psychology

## Target Work & Canonical Source Anchors

This is a secondary analysis of a randomized trial (NCT03613519) in which 218 Black women with insomnia were assigned to a culturally tailored (SHUTi-Tailored, N = 110) or standard (SHUTi, N = 108) internet insomnia treatment. Univariate linear mixed-effects models tested whether prior medical racism moderated the effect of condition on the Insomnia Severity Index (ISI), Pittsburgh Sleep Quality Index (PSQI), Wake After Sleep Onset (WASO) and Sleep Onset Latency (SOL) across baseline, post-intervention and 6-month follow-up. Logistic and quasi-Poisson regressions addressed engagement and response outcomes.

Canonical source: the PMC JATS full text (`pmc_pmc13456476`, sha256 `e4eaac74ef5126894250f9ce97354aca97b4e4857de02914d999ea4231adb542`). The registry record `ctgov_nct03613519` was cached as a second source. The paper contains six tables and one figure. All checks in this bundle use the JATS table text.

## Audited Claims & Verbatim Quotes

Claim 1, Results: insomnia symptoms improved over time in both conditions. The Table 3 ISI row for Time 3 reads "Time 3 (vs. 1) -10.09 .75 349 -13.45 <.001", and the abstract reports "ps < .001" for symptom improvement.

Claim 2, Table 3: the Condition x Time 2 term on ISI reads "Condition × Time 2 .13 1.04 349 .13 .987".

Claim 3, Table 4: the Time 3 term on PSQI reads "Time 3 (vs. 1) -5.52 .50 343 -10.97 <.001".

Claim 4, Results: "no differences between intervention conditions were observed", and "no significant main or interaction effect of prior medical racism was observed in any analysis" after FDR correction.

Claim 5, Results: "n = 36/108 in SHUTi; n = 47/110 in SHUTi‐Tailored; no difference by intervention condition, χ2(1) = 1.66, p = .198".

## Deterministic Forensic Verification

Rows run: 64 coefficient rows across Tables 2 to 6 were recomputed as coefficient divided by SE, with rounding windows taken from the printed coefficient and SE. All 64 contain the printed test statistic. Rows sealed: three of three. The three sealed checks are `chk-1` (Table 3, Condition x Time 2), `chk-2` (Table 3, Time 3 vs. 1) and `chk-3` (Table 4, Time 3 vs. 1). All three are `regression_consistency` checks with a printed SE and printed test statistic, and all return REPRODUCED_CLEAN.

Table 1 was checked as well: 16 percentage cells against counts over N = 108 and N = 110. Each block's counts sum to its column total, and 15 of 16 percentages reproduce at one decimal place. The exception is noted in the falsification section.

For the chi-square in Claim 5, the printed counts 36/108 and 47/110 give a Pearson statistic of 2.04 (p = 0.153). The printed value of 1.66 with p = 0.198 matches a Yates continuity-corrected statistic of 1.6607 (p = 0.1975). That correction is not stated in the paper.

Derived values were computed in Python from the printed table text. Printed values are quoted as printed. The `chk-*` rows were sealed through `desk.py`, and their bindings are the printed tokens.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a single arithmetic relation for each row: the coefficient divided by its SE gives the test statistic. The diagram shows that relation for the three sealed rows. For `chk-2`, the coefficient window is -10.085 to -10.095 and the SE window is 0.745 to 0.755, so the derived statistic ranges from -13.36 to -13.55, which contains the printed -13.45. For `chk-1`, the derived statistic ranges from 0.120 to 0.130 and contains the printed 0.13. For `chk-3`, the derived statistic ranges from -10.92 to -11.16 and contains the printed -10.97.

No sensitivity threshold was asserted. The windows above are the only thresholds stated, and they are derived from the printed precision of each input.

## Falsification Checks & Alternative Explanations

Chi-square correction. The printed chi-square of 1.66 and p = .198 do not match the uncorrected Pearson statistic (2.04, p = .153). They do match the Yates-corrected statistic (1.6607, p = 0.1975). The paper does not state a continuity correction, but the printed values agree with one that is standard for 2x2 tables, so the reading is treated as a benign alternative rather than a discrepancy. It is recorded as explained and not sealed.

Table 1 percentage. The SHUTi "College degree" cell gives 25/108 = 23.148 and is printed 23.2. The printed value sits 0.002 points below its rounding bound of 23.15. This is a discrepancy I did not count. The other fifteen cells reproduce, and all Table 1 count sums reconcile to N.

Adjusted p values. Tables 2 to 6 state that p values follow a Benjamini-Hochberg correction, but the family of tests is not specified. The adjusted p values were not recomputed, and no claim is sealed on them.

Table 2 entries. The row for medical racism on completed diaries prints "<.001" as its coefficient, so it has no numeric coefficient to divide by SE and was excluded from the scripted coefficient check. Table 2 mixes t and z statistics by footnote. The coefficient-over-SE test does not depend on the family, so mixing does not change the windows.

Degrees of freedom. Condition and racism terms carry df 214 and the time terms carry df 349. The sealed rows use the df printed in their own row.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed coefficient, SE and test statistic in the table rows that were sealed, together with the Table 1 percentage reconciliation and the chi-square recomputation described above. It does not evaluate the trial design, the randomization, the choice of outcomes, the mixed-effects specification or its random-effects structure, or the substantive conclusions. Raw data are not available, so no model was refitted. The supplement was not available in the cached text and was not audited. The paper's statement that medical racism did not moderate outcomes is a summary of many tests and is not itself recomputed.
