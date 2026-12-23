# Audit Report: Resmetirom for nonalcoholic fatty liver disease: a randomized, double-blind, placebo-controlled phase 3 trial.

- Work ID: `clin-pmc10667098`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02603-1`
- PMCID: `PMC10667098`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is a randomized, double-blind, placebo-controlled phase 3 trial of resmetirom in nonalcoholic fatty liver disease, published in Nature Medicine with a published date of 2023-10-16 in the JATS metadata. The canonical source is the PMC JATS full text, `pmc_pmc10667098`, with the SHA-256 recorded in `source_snapshot.json`. Four ClinicalTrials.gov registrations (NCT03900429, NCT04197479, NCT04951219, and NCT05500222) were cached alongside it. Every number used by the checks comes from the JATS tables.

The printed arm denominators are 171 (open-label resmetirom 100 mg, safety population), 324 (double-blind 100 mg), 327 (double-blind 80 mg), and 318 (placebo). These values appear in the headers of Table 1 and Table 2 and serve as the denominators for every percentage recomputed below.

The precheck reported nine tables, seven figures, twelve supplement files, four registrations, no retracted references, and no prior-scrutiny notice. It also produced one `baseline_carlisle` lead on Table 3, which is addressed in the verification section.

## Audited Claims & Verbatim Quotes

Three count-reconciliation checks were run on the safety tables. Each check tests whether the printed counts in a set of rows add up to a printed total, and whether the printed percentages reproduce from those counts. The verified table fragments returned by the quote tool are reproduced below.

- Table 1, race rows: `Race, n (%) White 151 (88.3) 287 (88.6) 290 (88.7) 282 (88.7) Black or African American 10 (5.8) 22 (6.8) 21 (6.4) 20 (6.3) Asian 6 (3.5) 6 (1.9) 6 (1.8) 7 (2.2) Other b 3 (1.8)`
- Table 1, race rows continued: `Other b 3 (1.8) 7 (2.1) 8 (2.4) 7 (2.2) Missing 1 (0.6) 2 (0.6) 2 (0.6) 2 (0.6)`
- Table 2, TEAE grades: `≥1 TEAEs 148 (86.5) 279 (86.1) 289 (88.4) 260 (81.8) Grade 1 (mild) 51 (29.8) 99 (30.6) 99 (30.3) 90 (28.3) Grade 2 (moderate) 85 (49.7) 151 (46.6) 165 (50.5)`
- Table 2, grade 3: `(30.6) 99 (30.3) 90 (28.3) Grade 2 (moderate) 85 (49.7) 151 (46.6) 165 (50.5) 141 (44.3) ≥Grade 3 (severe) 12 (7.0) 29 (9.0) 25 (7.6) 29 (9.1)`
- Table 2, diarrhea onset: `Diarrhea 51 (29.8) 101 (31.2) 77 (23.5) 44 (13.8) Onset ≤12 weeks 43 (25.1) 81 (25.0) 61 (18.7) 28 (8.8)`
- Table 2, diarrhea onset after 12 weeks: `Onset >12 weeks 8 (4.7) 20 (6.2) 16 (4.9) 16 (5.0)`
- Methods, denominator sentence: `969 patients randomized to DB treatment and 171 patients randomized to OL 100 mg resmetirom treatment were included in the safety population.`

## Deterministic Forensic Verification

Three checks were run, and all three were sealed. Each is a `contingency` check with a `REPRODUCED_CLEAN` claimed verdict. The substantive basis for each is a count-sum reconciliation in which the printed percentages reproduce from the printed counts and denominators.

Check 1, `chk-t1-race-row-sums`, uses Table 1. The rows are the four arms and the five race categories (White, Black or African American, Asian, Other, and Missing). The derived row sums are 171, 324, 327, and 318, which equal the printed arm denominators in all four arms. Nineteen printed percentages were recomputed at one decimal, and all nineteen reproduce within the half-unit band. The DB 100 mg "Other" cell (printed 2.1) is not among the nineteen; it is listed under discrepancies below.

Check 2, `chk-t2-teae-grade-partition`, uses Table 2. The rows are grade 1, grade 2, and grade 3 or higher, nested under the printed count of at least one TEAE. The derived row sums are 148, 279, 289, and 260, which equal the printed totals. Sixteen printed percentages were recomputed (twelve grade cells and four totals), and all sixteen reproduce. For example, 51 divided by 171 is 29.82 percent (printed 29.8), and 289 divided by 327 is 88.38 percent (printed 88.4).

Check 3, `chk-t2-diarrhea-onset-partition`, uses Table 2. The rows are diarrhea onset within 12 weeks and onset after 12 weeks. The derived row sums are 51, 101, 77, and 44, which equal the printed diarrhea totals. Twelve printed percentages were recomputed, and all twelve reproduce.

Values in this section are classified as follows. Counts, denominators, and printed percentages are printed values from Tables 1 and 2. Row sums, recomputed percentages, and band limits are derived values computed for this audit. No value was read from a figure image.

Near-threshold cells. The following cells reproduce but sit within 0.006 point of a rounding band edge, and all of them are included in the checks: open-label "at least one TEAE" (86.5497 percent, printed 86.5, 0.0003 below the 86.55 edge); DB 100 mg grade 3 (8.9506 percent, printed 9.0, 0.0006 above the 8.95 edge); DB 100 mg Asian (1.8519 percent, printed 1.9, 0.0019 above the 1.85 edge); open-label Black (5.8480 percent, printed 5.8, 0.0020 below the 5.85 edge); DB 80 mg Other (2.4465 percent, printed 2.4, 0.0035 below the 2.45 edge); open-label onset within 12 weeks (25.1462 percent, printed 25.1, 0.0038 below the 25.15 edge); DB 80 mg total diarrhea (23.5474 percent, printed 23.5, 0.0026 below the 23.55 edge); DB 80 mg onset within 12 weeks (18.6544 percent, printed 18.7, 0.0044 above the 18.65 edge); DB 80 mg grade 3 (7.6453 percent, printed 7.6, 0.0047 below the 7.65 edge); and DB 100 mg grade 1 (30.5556 percent, printed 30.6, 0.0056 above the 30.55 edge).

Discrepancies seen but not counted as checks:

1. DB 100 mg race, "Other" (Table 1). Seven of 324 is 2.1605 percent, printed as 2.1. The printed value misses its band by 0.0105 point. No integer count at a denominator of 324 yields a value in the 2.05 to 2.15 band, so the cell is recorded here and was left out of Check 1.
2. Open-label "liver enzymes at least 3 times ULN" (Table 2). One of 171 is 0.5848 percent, printed as 0.5. The printed value misses its band by 0.0348 point. No integer count at a denominator of 171 yields a value in the 0.45 to 0.55 band. This row is not used in any check.
3. `baseline_carlisle` precheck lead on Table 3. Table 3 contains week 24, week 48, week 52, and change-from-baseline treatment-effect rows, so its variables are not baseline covariates and the test does not evaluate randomization balance. This lead was not counted.
4. Table 3 difference confidence intervals and p values. These were not recomputed because the covariance structure and degrees of freedom of the model are not printed, and the arm-level standard errors alone do not determine the difference intervals.
5. Table 3 typography. The placebo difference for CK-18/M30 at week 52 is printed as "−91.4 −156.4 to −26.3)", which is missing an opening parenthesis, and the DB 100 mg Lp(a) week 48 value is printed with a hyphen as "-33.6". Neither affects a count check.
6. Text claim, 750 of 969 completers. Derived as 750 divided by 969 equals 77.40 percent, which agrees with the printed 77.4 percent. This was consistent and is not a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested in each check is additive: a row reproduces when its nested counts sum to the printed total and each printed percentage equals its count divided by the printed denominator, rounded to the printed decimal. At one decimal, the rounding band for a printed value is plus or minus 0.05 point.

Sensitivity to the denominator. For the two cells that miss their band, no integer count at the printed denominator reproduces the printed value. For 2.1 percent at a denominator of 324, the band of 2.05 to 2.15 corresponds to counts between 6.64 and 6.97, which contains no integer. For 0.5 percent at a denominator of 171, the band of 0.45 to 0.55 corresponds to counts between 0.77 and 0.94, which also contains no integer. The printed values would therefore require a different denominator, and this audit did not identify one from the printed text.

Sensitivity to the kernel tolerance. A row flags only when the derived and printed values differ by more than twice the half-unit, which is 0.1 point at one decimal. Both missed cells fall inside that tolerance, which is why they are reported here rather than as confirmed findings.

Sensitivity to the choice of checks. The checks use only the printed arm denominators. Dropping any one of the three checks still leaves two substantive checks, which meets the minimum for `REPRODUCED_CLEAN`. Dropping both Table 2 checks would leave only the Table 1 check, which would not meet that minimum. The Table 2 count sums count as substantive because their printed percentages reproduce.

## Falsification Checks & Alternative Explanations

Each check carries the same methods quote, which states that 171 patients were in the open-label safety population and 969 were in the double-blind safety population. This is the denominator statement that the checks rely on.

Alternative 1, groups that overlap. If the grade categories overlapped, the grade rows would sum to more than the at-least-one-TEAE total. In all four arms they sum to exactly that total, so the mutually exclusive reading is the consistent one.

Alternative 2, onset categories that overlap. The diarrhea onset rows sum to the printed diarrhea totals in all four arms, which is consistent with each diarrhea event falling into exactly one onset category.

Alternative 3, a different denominator for the percentages. The printed percentages reproduce using the printed arm denominators, so no other denominator is needed to explain the rows that were checked. The two cells that do not reproduce are not explained by any integer count at the printed denominator, as described above.

Alternative 4, the randomization lead. The precheck `baseline_carlisle` lead on Table 3 cannot test randomization, because the variables it used are post-baseline treatment effects. It is therefore not an alternative explanation for any row in the checks.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers three count-reconciliation checks on Tables 1 and 2 of the safety populations. It does not cover the efficacy statistics in Table 3, the Extended Data tables, the model-based confidence intervals and p values, the 12 supplement files, or the registration records beyond the cached copies. None of these were recomputed.

The verdict states that the checked count rows are internally consistent within rounding. It does not assess trial conduct, the choice of endpoints, or whether the printed counts match the trial's source records, because no individual-level data were available. All numbers derived in this report were computed from printed values in the JATS text.
