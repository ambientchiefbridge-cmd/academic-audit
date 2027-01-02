# Audit report: appl-pmc11891668

## Target Work & Canonical Source Anchors

This audit covers the JACC Advances 2025 report on postpartum tight versus standard blood pressure control (the MOPP study, DOI 10.1016/j.jacadv.2025.101617). The cached full text is the PMC JATS record PMC11891668. Two tables were audited: Table 1 (baseline characteristics, in four columns: original tight n = 392, original standard n = 1,204, matched tight n = 276, matched standard n = 429) and Table 2 (maternal outcomes, tight n = 276 and standard n = 429). The Methods state that multiple imputations were used for missing covariate data. Table 1 footnote a states that multifetal gestations are not included in the neonatal rows, which is the only denominator that the paper states for a subset. The Results and Abstract restate the Table 2 emergency department counts (10 of 276 tight, 36 of 429 standard) and the unadjusted risk difference of -4.8. Figure and supplement material was not retrieved.

## Audited Claims & Verbatim Quotes

The claims audited were the printed counts and percentages in both tables, the sample sizes, and the emergency department counts and risk difference in the Abstract and Results. Each sealed row carries a verbatim quote from the cached table, the header sample size as an additional locator, and, for neonatal rows, the multifetal count row as a further locator. The quotes quoted in the checks are the table rows themselves (for example "Hispanic 137 (35.0)" in the original tight column and "Other 4 (1.5) 6 (1.4)" in Table 2). The Abstract sentence "10 patients (3.6%)" and "36 patients (8.4%)" matches Table 2 row 1 and is covered by the passing Table 2 check. The Abstract odds ratio and confidence interval (doubly robust OR 0.32, 0.10 to 1.01) and the six-week blood pressure differences are estimator outputs with no printed counts, so they were not tested against a recomputation.

## Deterministic Forensic Verification

Every printed percentage in Table 1 and Table 2 was recomputed as count divided by a denominator, then rounded half-up and half-even to the printed decimals. A cell passed if it reproduced on the header n, on the block's own printed sum, or (for neonatal rows) on the footnote-a base. Of 265 cells run, 234 passed, 25 were sealed as contingency checks with a CONTINGENCY_MARGIN_IMPOSSIBILITY verdict, and 6 were left unsealed. Table 1 accounts for 236 cells (209 passed, 23 sealed, 4 unsealed). Table 2 accounts for 28 arm cells (24 passed, 2 sealed, 2 unsealed) plus one withdrawn count.

Sealed rows, with the exact recomputed value and the tier assigned by the size of the gap (tier3_minor_rounding when the gap is 0.1 points or less, tier2_table_arithmetic otherwise):

- `chk-t1-mattight-28-wk`: count 4 over 276 gives 1.449 percent; printed 1.5 (tier: tier3_minor_rounding).
- `chk-t1-origtight-hispanic`: count 137 over 392 gives 34.949 percent; printed 35.0 (tier: tier3_minor_rounding).
- `chk-t1-origstd-non-hispanic-white`: count 251 over 1204 gives 20.847 percent; printed 20.9 (tier: tier3_minor_rounding).
- `chk-t1-mattight-asian-pacific-islander`: count 20 over 276 gives 7.246 percent; printed 7.3 (tier: tier3_minor_rounding).
- `chk-t1-mattight-30`: count 73 over 276 gives 26.449 percent; printed 26.5 (tier: tier3_minor_rounding).
- `chk-t1-origstd-spontaneous-labor`: count 198 over 1204 gives 16.445 percent; printed 16.5 (tier: tier3_minor_rounding).
- `chk-t1-origtight-antihypertensive`: count 69 over 392 gives 17.602 percent; printed 17.7 (tier: tier3_minor_rounding).
- `chk-t1-origstd-government-sponsored`: count 860 over 1204 gives 71.429 percent; printed 71.6 (tier: tier2_table_arithmetic).
- `chk-t1-origstd-self-pay`: count 27 over 1204 gives 2.243 percent; printed 2.3 (tier: tier3_minor_rounding).
- `chk-t1-origtight-diabetes`: count 86 over 392 gives 21.939 percent; printed 22.1 (tier: tier2_table_arithmetic).
- `chk-t1-origstd-substance-use`: count 15 over 1204 gives 1.246 percent; printed 1.6 (tier: tier2_table_arithmetic).
- `chk-t1-origstd-aspirin-use`: count 588 over 1204 gives 48.837 percent; printed 49.2 (tier: tier2_table_arithmetic).
- `chk-t1-mattight-maternal-lupus`: count 4 over 276 gives 1.449 percent; printed 1.5 (tier: tier3_minor_rounding).
- `chk-t1-origtight-none`: count 106 over 392 gives 27.041 percent; printed 27.3 (tier: tier2_table_arithmetic).
- `chk-t1-matstd-chronic-hypertension-with-superimposed-p`: count 92 over 429 gives 21.445 percent; printed 21.5 (tier: tier3_minor_rounding).
- `chk-t1-origtight-magnesium-sulfate`: count 156 over 392 gives 39.796 percent; printed 84.8 (tier: tier2_table_arithmetic).
- `chk-t1-origstd-headache`: count 62 over 1204 gives 5.150 percent; printed 5.2 (tier: tier3_minor_rounding).
- `chk-t1-origstd-magnesium-sulfate`: count 1040 over 1204 gives 86.379 percent; printed 95.7 (tier: tier2_table_arithmetic).
- `chk-t1-mattight-proteinuria`: count 89 over 276 gives 32.246 percent; printed 32.3 (tier: tier3_minor_rounding).
- `chk-t1-mattight-magnesium-sulfate`: count 142 over 276 gives 51.449 percent; printed 51.5 (tier: tier3_minor_rounding).
- `chk-t1-matstd-proteinuria`: count 74 over 429 gives 17.249 percent; printed 17.3 (tier: tier3_minor_rounding).
- `chk-t1-mattight-live-birth`: count 264 over 266 gives 99.248 percent; printed 99.3 (tier: tier3_minor_rounding).
- `chk-t1-matstd-male-fetal-sex`: count 208 over 411 gives 50.608 percent; printed 50.7 (tier: tier3_minor_rounding).
- `chk-t2-other-discharge-medication-tight`: count 4 over 276 gives 1.449 percent; printed 1.5 (tier: tier3_minor_rounding).
- `chk-t2-hospital-readmission-for-hyp-tight`: count 4 over 276 gives 1.449 percent; printed 1.5 (tier: tier3_minor_rounding).

Table 2 rows sealed: "Other" in the tight arm (4 of 276 = 1.449, printed 1.5) and "Hospital readmission for hypertensive disorders" in the tight arm (4 of 276, printed 1.5). Both are single-cell rounding-scale misses at 0.05 points, which is just beyond the half-unit.

Most of the small misses share one pattern. Each cell whose exact value rounds to a 5 in the second decimal (for example 4 of 276 = 1.449, or 1.45) is printed rounded up, while cells just below that (for example 95 of 429 = 22.145, or 22.14) are printed rounded down. That is what rounding first to two decimals and then to one would give, and Table 2 does print one value at two decimals (202 (73.19)). The paper does not state such a step, and the printed values stay outside the half-unit tolerance, so these cells are sealed at tier 3.

Some larger misses point to a smaller base that the table does not disclose. Magnesium sulfate fits 184 (Tight) and 1,087 (Standard), aspirin use fits 1,194 to 1,196, substance use fits 910 to 967, and the Tight diabetes and prior antihypertensive rows fit 389 or 390. The Methods state that some covariate data were missing. The table heads these columns n = 392 and n = 1,204 and gives no missing count for these rows, so they are sealed as percentages that do not follow from the stated n. They are not evidence that the counts are wrong.

Unsealed rows, with the reason each was not sealed: Tight insurance "Private payer" (169, printed 43.2) and "Government sponsored" (216, printed 55.2) reproduce on 391, and Standard "Private payer" (299, printed 24.9) reproduces on 1,202. Both bases are the column n less the printed Missing data row, so the table itself explains them. Standard "Government sponsored" and "Self-pay" fail on 1,202 as well as 1,204 and are sealed. Standard "Male fetal sex" (578, printed 50.8) gives 50.7 on the 1,141 neonatal base and reproduces on 1,138, the sum of the printed neonatal-care rows. The 1,141 base is built from the printed 1,204, which the binding parser cannot read, so no kernel check can test the row. Table 2 "Currently prescribed antihypertensive medication at postpartum visit" (109 of tight, printed 55.9; 122 of standard, printed 54.0) has no stated base. The printed visit attendees (196 and 233) give 55.6 and 52.4, and the printed percentages imply 195 and 226.

Blocks whose printed counts sum below the header n were tested per cell and are listed here without sealing: tight parity (333 of 392), standard parity (1,033 of 1,204), standard marital status (1,196 of 1,204), standard language (1,197 of 1,204), tight body mass index (389 of 392), standard body mass index (1,004 of 1,204), tight labor (389 of 392), standard neonatal care (1,138 of 1,141) and matched standard neonatal care (409 of 411). The printed categories in these blocks reproduce on their own sums, so the shortfalls are unanswered or unexplained categories rather than cell errors; the paper prints no total for these blocks.

Table 2 risk differences and odds ratios were compared with the unadjusted counts. Tight versus standard emergency visit RD -4.8 and antihypertensive at discharge RD 26.8 reproduce from the printed counts. The nifedipine difference (printed 33.3) differs from the unadjusted 33.36 by 0.06 points, and the "Other" difference (printed 1.1) differs from the unadjusted 0.05 by one full point. These differences are therefore estimator-based and were not sealed. The unadjusted emergency visit odds ratio from the counts is 0.41, against a printed 0.39; the doubly robust OR has no printed counts. Both were left as containment-only observations, which are not substantive.

Totals: 265 rows run, 234 passed, 25 sealed, 6 unsealed. The bundle contains 83 checks: 25 sealed failures, 58 passing checks, and no other test statistics. The 58 passing checks cover 183 Table 1 cells, grouped by block, column and base, plus 24 Table 2 cells and the withdrawn count. 26 Table 1 cells are not bundled and were checked by script only: 24 reproduce only on their printed block sum, a sum of more than two printed counts that a two-operand binding cannot express, and 2 (standard original live birth 1,124 and stillbirth 11, on the 1,141 neonatal base) depend on a base built from the printed 1,204 total, which the binding parser cannot read because of the thousands separator. Some passing neonatal cells with small counts are bound to the header n; they give the same printed value on the footnote-a base.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram (![Audit mechanism diagram](diagrams/mechanism.svg)) shows the path from each printed count to the recomputed percentage and the three bases tested: header n, the footnote-a neonatal base, and the block's own printed sum. For each sealed row the counterfactual is the printed value that the paper would need for its own count to reproduce: for example, the standard race count of 251 over 1,204 gives 20.85, which rounds to 20.8, so the printed 20.9 would require a count of 252 (252 of 1,204 = 20.93). For the tight matched magnesium count of 142 over 276, the printed 51.5 cannot be produced by any integer count from that base. The sealed rows are tier3 when the gap is 0.1 point or less and tier2 otherwise; the largest gaps are the original-cohort magnesium sulfate rows (156 of 392 = 39.8 against printed 84.8; 1,040 of 1,204 = 86.4 against printed 95.7), which the table does not explain with any stated base. They fit bases of 184 and 1,087. None of these rows feeds a reported headline estimate, so the headline counts in the Abstract are not affected: the emergency visit counts (10 of 276 and 36 of 429) and the unadjusted risk difference both reproduce.

For the alternative denominators considered: a row is sealed when it fails every base the table states for it, which are the header n, the footnote-a base, the block's own printed sum, and the column n less a printed Missing data row. Bases that would fit but are not printed are listed in each check's counterfactual summary.

## Falsification Checks & Alternative Explanations

Each sealed row records the two falsification fields required for a contingency margin finding: table footnotes checked (both footnotes, a and the neonatal note, were read) and the missing-data quote. The methods statement on multiple imputation for missing covariate data is quoted in each such bundle check, so the stated missing-data handling is disclosed rather than hidden. The possibility that a missing-data subset explains a sealed row was tested against the block: no missing count is printed for any sealed row except the insurance rows, and those fail after the printed missing patients are removed. The possibility of a transcription error in one cell was considered; the sealed count differs from the header-based count by at most one count in the Table 2 rows, which is consistent with a rounding-scale miss.

Alternative explanations not excluded: the paper may have used a denominator of non-missing values for some rows without saying so, and that is the likely reason for the sealed magnesium sulfate, aspirin, substance use, diabetes and prior antihypertensive rows in the original cohort. A published base for those rows would resolve them. The odds ratios and risk differences may come from a weighted or imputed estimator, which the paper does not print in full, so those quantities cannot be recomputed. The Table 1 shortfalls may reflect unanswered items, which the paper does not state.

## Limitations & Scope of Verdict

The verdict is limited to the printed tables and text in the cached PMC record. Supplementary material was not retrieved, so statements that might depend on supplement denominators were not tested. Figure 1 (the screening diagram) and the central illustration were not read for counts. The matched cohort reports a propensity-score match with a 3-to-1 ratio; the match mechanics cannot be recomputed from the printed totals. The verdict does not address whether the intervention reduces emergency visits, only whether the printed tables and Abstract numbers are internally consistent. The seal was run on the sealed rows and passing checks listed above; cells marked unsealed are listed with reasons and are not findings.
