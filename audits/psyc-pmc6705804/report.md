# Audit Report: Primary care physicians' perceptions of barriers and facilitators to management of chronic kidney disease: A mixed methods study.

- Work ID: `psyc-pmc6705804`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0221325`
- PMCID: `PMC6705804`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6705804` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6705804&retmode=xml` (SHA-256: `ca8df6eb5dd25468de0bb469ea1ea77c3ab9926ca40fd096e1229b412aa9209c`)

The target is a 2019 PLoS One mixed-methods study of primary care physicians (PCPs) managing chronic kidney disease (CKD). The methods section states that the authors conducted a self-administered survey and four qualitative focus groups of 32 PCPs in four U.S. cities. The paper prints three tables and no figures. Table 1 reports participant characteristics for N = 32. Table 2 reports PCP-reported comfort with CKD management and availability of tools, with a stated n of 32 and footnoted subsets of 31 and 30. Table 3 lists barrier and facilitator themes and contains no numeric values.

The automated precheck counted three tables, zero figures, one supplement, and zero flagged leads in its retraction, external-scrutiny, text-fabrication, fragment, correlation-matrix, and random-number screens. No retraction, expression of concern, or public-scrutiny note was surfaced, so no `prior_scrutiny` entry was written.

Every printed value in this audit comes from the JATS XML table text, which was read as printed. Counts and printed percentages are printed values. Percentages recomputed from counts (count divided by the denominator, times 100) are derived values. No figure image was read, because the paper prints none.

## Audited Claims & Verbatim Quotes

The audit recomputed the printed counts and percentages in Table 1 and Table 2 and the two text statements that restate Table 1 counts. Source locators were generated with `desk.py quote` and are attached to each sealed check in `proof.json`.

- Table 1, gender, race and ethnicity, medical training, and EHR use rows: these four categorical variables carry the sealed conservation checks.
- Methods statement: the survey and focus-group design with 32 PCPs, used as the `methods_quote` for every sealed check.
- Results text: the statement that 22 (69%) respondents saw more than 10 patients with CKD per week. The Table 1 categories above 10 (10, 5, 3, and 4) sum to 22, and 22 divided by 32 is 68.75, which rounds to 69. The text and the table agree.
- Results text: the statement that 45% (n = 14) of PCPs did not follow CKD guidelines. The printed count of 14 agrees with the table, and the 45% matches 14 divided by 31 rounded to a whole percent.

## Deterministic Forensic Verification

Scope of the run: 11 Table 1 count variables and 26 Table 2 response rows were recomputed in Python from the printed counts. For each Table 1 variable, the printed counts were summed and compared with the stated denominator. For each Table 2 row, the five response counts were summed and compared with the row's stated n, and every printed percentage was compared with its derived value.

Table 1 conservation, all eleven variables (sibling runs, all listed): gender 19 + 13 = 32; race and ethnicity 21 + 2 + 2 + 5 + 2 = 32; medical specialty 19 + 13 = 32; training 30 + 2 = 32; practice setting 10 + 12 + 5 + 2 + 1 + 1 + 1 = 32; clinical time at or above 80 percent 30 + 2 = 32; patients per week 20 + 12 = 32; CKD patients per week 10 + 10 + 5 + 3 + 4 = 32; years in practice 0 + 1 + 8 + 23 = 32 (the 0 to 5 cell is blank in the source and is read as zero because the sum closes only that way); EHR use 8 + 1 + 23 = 32; report following CKD guidelines 14 + 17 = 31 against the footnoted n of 31. No sibling variable failed a conservation sum.

Table 1 printed percentages: every printed percentage reproduces from its count within half a unit except the guideline row (see the Falsification section). For the four sealed variables: gender 59.38 gives 59 and 40.62 gives 41; race and ethnicity 65.62 gives 66, 6.25 gives 6 (three times), and 15.62 gives 16; medical specialty 59.38 gives 59 and 40.62 gives 41; training 93.75 gives 94 and 6.25 gives 6; EHR use 25.00 gives 25, 3.12 gives 3, and 71.88 gives 72. The patients-per-week row prints 62 for 20 of 32, where the derived value is exactly 62.50. That value sits on the half-unit tie and is inside tolerance.

Table 2 rows: 26 rows were recomputed. Twenty-five rows sum to their stated n, and every printed percentage in those rows reproduces within half a unit. One row, "educating my patients about CKD," sums to 31 against a stated n of 32 and carries no footnote. Its printed percentages reproduce only at n = 31. No two Table 2 rows have identical count vectors, so no whole-row duplication was found.

Sealed checks: four `supplement_conservation` checks in `denominator_conservation` mode, one per sealed Table 1 variable: gender, race and ethnicity, training, and EHR use. Each sealed check has a verbatim source locator, a methods quote, and a main-text total of 32. Rows run: 37 (11 Table 1 variables and 26 Table 2 rows). Rows sealed: 4 (the four Table 1 conservation checks). Substantive checks: 4, which meets the two-check minimum for REPRODUCED_CLEAN. Checks that were run and not sealed were treated as siblings and are reported above.

The paper prints no test statistics, p values, confidence intervals, or regression coefficients, so no `nhst`, `regression_consistency`, or `grim` checks were run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation path used for the sealed checks: the printed subgroup counts are summed against the stated denominator, and the printed percentages are then compared with derived values within half a unit.

Sensitivity thresholds are derived from the kernel tolerance rule, under which a printed value flags only when the derived and printed values differ by more than 2 times the half-unit of the printed precision. For whole-number percentages, the half-unit is 0.5, so the flag threshold is 1.0 percentage point. Applying that threshold to the two values that were not counted:

- Guideline row, printed 54 against derived 54.84: the gap is 0.84 points, which is below the 1.0-point threshold, so the row would not flag under the tolerance rule. The derived 54.84 also sits 0.34 points above the 54.5 upper edge of the rounding interval for a printed 54.
- Educating row, printed 58 against derived 56.25 at n = 32: the gap is 1.75 points, which is above the threshold, so the row would flag if n = 32 were the true denominator. At n = 31 the derived values are 29.03, 58.06, and 12.90, and all three printed values reproduce within 0.1 point. The count-sum mismatch is the only discrepancy under n = 32, and it disappears under n = 31.

The printed counts that would reproduce the guideline pair under nearest-integer rounding are 45 and 55, not 45 and 54. No counterfactual value was asserted for the educating row beyond the n = 31 recomputation.

## Falsification Checks & Alternative Explanations

The following discrepancies were seen and deliberately not counted as findings. Each is listed here so the reader can see it.

1. Table 2, "educating my patients about CKD": counts are 9, 18, 4, 0, and 0, which total 31. The table header states n = 32 and the row carries no footnote, while the printed percentages (29, 58, and 13) reproduce at n = 31. Alternative explanation: one respondent omitted from this item without disclosure. The mismatch disappears under another plausible denominator, so it is not counted.
2. Table 1, "report following CKD guidelines" (footnote n = 31): printed 14 (45) and 17 (54). The derived values are 45.16 and 54.84. The printed 54 is 0.84 points below the derived 54.84, and the pair sums to 99. The printed pair matches truncation of the derived values, not nearest-integer rounding, and the runbook lists printed-truncation patterns as non-findings. The text statement "Forty-five percent (n = 14)" agrees with the count. This row is not counted.
3. Table 1, "number of years in practice": the 0 to 5 cell has no printed value in the source. The printed cells 1, 8, and 23 sum to 32 only if the blank cell is zero. The blank is treated as missing, not as a printed number, and is not counted.
4. Table 1, EHR use: the row label "yes, all EMR/yes, part EMR and part paper" appears as a merged label carrying the count 1 (3). The counts sum to 32 in the printed order, so the label appears to be a typesetting artifact. Not counted.
5. Table 1, patients per week: 20 of 32 derives to exactly 62.50 and prints 62. This is on the half-unit tie and inside tolerance; under round-half-up it would print 63. Not counted.
6. Table 1, CKD patients per week: no percentages are printed, so only the count sum (32) was checked. It closes, and it is consistent with the text statement of 22 (69%) above 10 patients per week.
7. Alternative explanations for REPRODUCED_CLEAN: the printed counts are consistent with a single 32-physician sample, with the footnoted subsets of 31 and 30 where stated, and with the text statements that restate Table 1. These checks do not establish that the sample is representative, that the instrument was valid, or that the qualitative coding was applied as described.
8. Correlation matrices: none printed, so no positive-semidefinite test was run.

## Limitations & Scope of Verdict

The verdict covers only the recomputable printed counts and percentages in Tables 1 and 2 and two results sentences that restate Table 1 counts. Table 3 and the focus-group themes contain no numeric values and were read but not tested. No raw survey responses or focus-group transcripts were available to the audit. The precheck counted one supplement; it was not opened, and no value from it was used.

The sealed checks are count-and-percentage reconciliations. They test internal consistency of the printed numbers. They do not test the sample design, recruitment, survey validity, or the qualitative analysis. A clean result here does not confirm or refute the paper's conclusions about barriers and facilitators.

The verdict is REPRODUCED_CLEAN on four substantive checks. The unsealed discrepancies in the Falsification section are reported for transparency under the runbook's non-finding rules, and the guideline-row classification as a printed-truncation pattern is a judgment call that the reader may wish to review.
