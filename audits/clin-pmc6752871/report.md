# Audit Report: Silymarin in non-cirrhotics with non-alcoholic steatohepatitis: A randomized, double-blind, placebo controlled trial

- Work ID: `clin-pmc6752871`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0221683`
- PMCID: `PMC6752871`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The target is a randomized, double-blind, placebo-controlled trial of silymarin (Legalon) in adults with non-alcoholic steatohepatitis and no cirrhosis. Seventy-eight patients were randomized: 26 to 420 mg, 27 to 700 mg, and 25 to placebo. The efficacy analysis uses the intention-to-treat (ITT) population of all randomized patients.

Two canonical sources were used. The first is the PMC JATS full text, `pmc_pmc6752871`, with SHA-256 `fd1729c4ce48c6468300dbb9a7223373cb36ea3e572d0e9510d641489058c1c5`. The second is the ClinicalTrials.gov record NCT00680407 (`ctgov_nct00680407`), with SHA-256 `9c47d842911ce242036d097cd2686d563a912dd73e29ca7fe28a578ae90b4c8f`. The registry record lists an ACTUAL enrollment of 78 and one primary outcome, a histology improvement of at least 2 NAS points. The registry's first-submission date is 2008-05-15, and its results section gives a first observation date of 2008-04-30. These are registry facts rather than paper claims, and they are reported without a verdict below.

Crossref lists a Correction dated 2019-10-10 for this DOI (10.1371/journal.pone.0223915). The correction text (PMC6786547) was read during review. It corrects only the spelling of the fourth author's name (Nezam Afdhal) and the citation, and it changes no number. The notice is recorded in `prior_scrutiny`.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts, percentages, and p-values in Tables 1 to 3, together with the primary outcome and analyzed sample size. The quotes below are the verified source locators for the sealed checks.

Table 1, gender row: "Gender Female 13 (50%) 9 (33%) 11 (44%) 33 (42%) Male 13 (50%) 18 (67%) 14 (56%) 45 (58%)".

Table 2, efficacy rows: "Primary endpoint ≥2 NAS point reduction 5 (19%) 4 (15%) 3 (12%) 0.79 Secondary endpoints ≥1 NAS improvement 8 (31%) 7 (26%) 6 (24%) 0.85".

Table 2, fibrosis row: "Fibrosis stage improved 3 (12%) 7 (26%) 7 (28%) 0.30".

Methods: "compared across groups using the Chi-square test or its exact version, as appropriate."

Primary outcome: "The primary outcome measure for efficacy was a reduction in the NAFLD Activity Score (NAS) by at least 2 points after the 48-week treatment period."

## Deterministic Forensic Verification

Rows run. Percentage comparisons: 50, namely 20 in Table 1, 18 in Table 2, and 12 "any improvement" values in Table 3. Printed p-values: 6 in Table 2. Count-sum sets: Table 1 gender, diabetes, race, and ethnicity; Table 3 column sums for four histologic variables across six arm-by-timepoint columns, which is 24 columns. Registry comparisons: 1. Rows sealed as checks: 5, namely chk-t1-gender-margins, chk-t1-diabetes-margins, chk-t2-nas-improvement-p, chk-t2-fibrosis-p, and chk-registry-primary-enrollment. Count-only sums were not counted as substantive, and they are reported below only.

Sealed results. The gender counts sum to the arm Ns (26, 27, 25) and the row totals (33 and 45), and all six printed column percentages reproduce at whole-number precision. The diabetes counts sum to the row totals (21 and 57), and all six printed percentages reproduce. For the "≥1 NAS improvement" row, the uncorrected Pearson chi-square on the 2x3 table gives a derived p of 0.8531, which reproduces the printed 0.85. For the "Fibrosis stage improved" row, the same test gives a derived p of 0.2953, which reproduces the printed 0.30 at two decimals. The registry primary outcome and enrollment (78) match the paper's stated primary outcome and analyzed N.

Discrepancies not counted. First, Table 1, ethnicity, 700 mg: 5 of 27 is 18.52%, and the printed value is 18%. The printed value sits 0.0185 points outside its rounding interval [17.5, 18.5), which is below the 0.2-point threshold, so it is recorded here only. Second, four printed p-values in Table 2 do not reproduce under either the uncorrected Pearson test or the exact (Freeman-Halton) test. All four remain non-significant under both the printed and the derived values, so no significance decision changes. The primary endpoint is printed at 0.79, with derived values of 0.770 (Pearson) and 0.860 (exact). ALT normalized is printed at 0.08, with a derived Pearson value of 0.0857 and an exact value of 0.105. AST normalized is printed at 0.39, with derived values of 0.345 and 0.342. HOMAr decreased is printed at 0.88, with derived values of 0.779 and 0.780. The ALT and AST denominators are the abnormal-baseline Ns printed in the footnote.

Third, Table 3 column sums reconcile in all 24 columns. For each histologic variable, the score counts sum to the arm N minus the not-evaluable and not-available counts printed in the footnotes. These are count-only sums, so they are not counted. Fourth, all 12 "any improvement" percentages reproduce at printed precision, but the steatosis and ballooning values at 700 mg (5 of 27, 18.52%, printed 19%) sit 0.02 points above a rounding bound. These values cannot be checked against the printed distributions because they require paired per-participant records. Fifth, the N-weighted means of the arm means reproduce for platelets (241.9, printed 242), cholesterol (180.0, printed 180), and age (48.3, printed 48.3). They are not counted because the table's median and interquartile rows cannot be checked the same way. Sixth, the Table 1 row labeled "Age, years (median)", the text's "median age of 48.3 years", and the text's "median BMI of 34.1" describe values that the table footnote prints as mean (SD). This is a labeling discrepancy and is not counted. Seventh, the registry's first-submission date (2008-05-15) falls after the first observation date (2008-04-30) in the registry results section. The article itself says enrollment began in May 2008. The registry gives only the month (2008-04) as the study start. No kernel verdict covers registration timing, so this observation is not sealed.

Near-threshold rows. Ethnicity at 700 mg is outside its bound by 0.0185. The steatosis and ballooning "any improvement" values at 700 mg are inside their bound by 0.0185. The fibrosis value at 420 mg (3 of 26, 11.54%, printed 12%) is 0.04 above its lower bound. The fibrosis p-value (derived 0.2953, printed 0.30) differs by 0.0047 against a 0.005 half-unit, so it passes narrowly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the ethnicity row at 700 mg, the printed 18% can be produced from a count of 5 only by a denominator d satisfying 17.5 <= 500/d < 18.5, and the only integer that does this is d = 28. The printed arm N is 27, which would print 19%. The arm counts (5, 5, 3) sum to the printed total of 13, which is consistent with N = 27 in the other two arms. The implied reading is therefore a single printed percentage that differs from the printed N, and no value is asserted here as the true value.

The p-value mismatches are not sensitive to the choice of test within the paper's stated methods. The largest gap is the HOMAr row (printed 0.88, derived 0.78), and every alternative computed (Pearson, G-test, exact) stays above 0.05.

Provenance of values. Counts, percentages, p-values, the arm Ns, and the registry enrollment are printed. Derived values are the rounding bounds, the Pearson, G-test, and exact p-values, the derived non-responder rows, and the weighted means. No values were read off figure images, and no figure was used in any check.

## Falsification Checks & Alternative Explanations

For each p-value that did not reproduce, the alternatives tried were the uncorrected Pearson chi-square, the G-test, and an exact Freeman-Halton test computed by enumeration. None of these reproduces the printed values of 0.79, 0.08, 0.39, or 0.88. The two p-values that did reproduce (0.85 and 0.30) do so under the uncorrected Pearson test. Under the exact version, the 0.85 row gives 0.90, so the reproduction depends on the choice of test, and the sealed check records that test.

A printed-truncation explanation was tested. Truncation would print 4 of 27 as 14%, but the Table 2 row for ≥2 NAS reduction at 700 mg prints 15%, so a single truncation convention does not fit the printed percentages. The ethnicity discrepancy is therefore recorded as an uncounted rounding miss, not as a pattern across rows.

The registry observation (first submission after the first recorded observation) has at least two benign readings, including a registration update that does not reset the original submission date. It is recorded without a verdict.

## Limitations & Scope of Verdict

The verdict covers the five sealed checks: two count-sum and percentage reconciliations in Table 1, two p-value reproductions in Table 2, and the registry primary outcome and enrollment. It does not assess the trial's design, or the appropriateness of the chosen tests. The printed p-value for the primary endpoint (0.79) is one of the four that were not reproduced. The supplementary files and the figure images were not opened. Table 4 (adverse events) was not run through the percentage checks, so its values are not covered by this verdict. The Table 2 footnote refers to a lower panel, but the JATS table contains no lower-panel rows, so none could be checked. Per-participant records are not available, so paired "any improvement" counts cannot be recomputed from the printed distributions.
