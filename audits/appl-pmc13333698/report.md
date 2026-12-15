# Audit Report: Exploration of the associations between dysphagia, liquid intake restrictions, and comorbidities in acute stroke: a retrospective chart review.

- Work ID: `appl-pmc13333698`
- Track: `applied-econ`
- DOI: `10.3389/fresc.2026.1763404`
- PMCID: `PMC13333698`
- Journal: Frontiers in rehabilitation sciences

## Target Work & Canonical Source Anchors

The target is a retrospective chart review of 1,216 adults admitted with acute ischemic or hemorrhagic stroke to one urban tertiary-care system between January 2021 and December 2023 (published 2026-06-22). The study reports the frequency of documented dysphagia (ICD-10 R13.10), recommended liquid intake restrictions, aspiration pneumonia and urinary tract infection, and then fits univariate cross-tabulations and binary logistic regression models for the two infection outcomes. The canonical source is the PMC full-text JATS XML, recorded as `pmc_pmc13333698` (kind `jats_xml`, SHA-256 `e1f7bbbb5f707bd50f1b73513b491039fe1633dcbc1aa396da152a1a74342ddf`). The article has 9 tables and 1 figure. The figure is a flow diagram of the chart review; its image was not read, and no value in this report comes from it.

The scaffold's track (`applied-econ`) and subfield (`Economics`) do not describe this clinical study. They were left unchanged, and the orchestrator may want to correct them.

All numbers below come from the JATS table cells in the cached XML. Values are labelled as printed or derived where the distinction matters.

## Audited Claims & Verbatim Quotes

The audited claims are the univariate and multivariable associations reported in Tables 3 to 9 and the text that summarizes them. The text states that the odds of aspiration pneumonia were 23.10-fold higher with liquid intake restrictions (Table 4 and Table 7), that the odds of UTI were 3.32-fold higher (Table 5), and that the odds of a dysphagia diagnosis were 11.74-fold higher with restrictions (text under Table 2, with a 95% CI of 8.74 to 15.76).

Methods (PDF section "statistical analysis") state the approach: "using cross-tabulations with chi-square tests and odds ratios" and then "Multivariate binary logistic regression models carrying forward significant univariate variables" (sec s2). Quotations in this report are short fragments; full locators are in `proof.json`.

Four printed statistics were sealed: the Table 4 chi-square for liquid restrictions (aspiration pneumonia), the Table 5 chi-square for liquid restrictions (UTI), the Table 6 odds ratio for NPO orders (aspiration pneumonia), and the Table 8 odds ratio for female sex (UTI).

## Deterministic Forensic Verification

Rows run: (a) the Table 1 category sums for 18 variables, (b) Table 2 and Table 3 count and percentage reconciliation, (c) the univariate 2x2 chi-square and odds ratio for four rows (Table 4: liquid restrictions, ICD-10 dysphagia; Table 5: liquid restrictions, sex) rebuilt from Table 1 totals and the printed counts, (d) the text's dysphagia-by-liquid odds ratio from the Table 3 cross-tabulation, and (e) Wald, odds ratio, CI and p consistency for all 26 printed coefficient rows in Tables 6 to 9, using rounding bounds of half a unit in the last printed digit.

Results of (a): 17 of 18 Table 1 variables reconcile to N = 1,216 (for example, Race 563 + 545 + 5 + 9 + 2 + 92 = 1,216). The MRS row does not (see discrepancies). Results of (b): Table 2 and Table 3 counts sum to the printed Ns (385 and 831). Printed percentages in Table 3 are within 0.1 point of their rounding bounds (for example 152/385 = 39.5% printed as 40%), so they are not counted.

Results of (c): chi-square and odds ratio reproduce. Table 4 liquid row: derived chi-square 221.19 (printed 221.2), OR 23.09 (printed 23.10), derived CI 13.35 to 39.95 (printed 13.35 to 39.95). Table 4 ICD-10 row: chi-square 48.44 (printed 48.4), OR 3.81, CI 2.56 to 5.68 (printed 2.56 to 5.68). Table 5 liquid row: chi-square 41.52 (printed 41.5), OR 3.32, CI 2.27 to 4.87 (printed 2.27 to 4.87). Table 5 sex row: chi-square 28.14 (printed 28.1), OR 2.83, CI 1.90 to 4.20 (printed 1.90 to 4.20). Text OR for dysphagia by liquid restrictions: 11.74 with CI 8.74 to 15.76, matching the text.

Results of (e): 24 of 26 rows are internally consistent within rounding. Two are not: the Table 9 combined liquid row (CI lower bound) and the Table 9 thickened-liquids row (p value), both listed below. One Table 7 odds ratio (NPO, printed 25.40) sits 0.01 outside its derived rounding range and is not counted.

Sealed checks (REPRODUCED_CLEAN, 4 of 4 verified):

- chk-1, Table 4, liquid restrictions, aspiration pneumonia: 2x2 [[98, 231], [16, 871]] with N = 1,216; printed chi-square 221.2, p < .001; derived chi-square 221.19, p about 5e-50.
- chk-2, Table 5, liquid restrictions, UTI: 2x2 [[63, 266], [59, 828]]; printed chi-square 41.5, p < .001; derived chi-square 41.52, p about 1e-10.
- chk-3, Table 6, NPO orders, aspiration pneumonia (adjusted): printed OR 34.85, CI 15.60 to 77.87, p < .001. The log-scale midpoint of the printed CI is 34.85 (derived), matching the printed OR.
- chk-4, Table 8, female sex, UTI (adjusted): printed OR 2.58, CI 1.67 to 3.99, p < .001. The log-scale midpoint is 2.58 (derived).

The uncorrected Pearson form reproduces the printed chi-square values; no continuity-corrected value was computed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the contingency checks is the 2x2 table formed from Table 1 totals and the printed Table 4 or Table 5 counts. For the liquid row in Table 4, the 2x2 is 98 with restrictions and aspiration pneumonia, 231 with restrictions and no pneumonia, 16 without restrictions and with pneumonia, and 871 without restrictions and without pneumonia. These cells sum to 1,216, and the marginals (329 with restrictions and 887 without) come from the Table 1 category sums. The check therefore tests the counts themselves, not only the printed test statistic.

For the log-scale CI checks, the mechanism is that a Wald CI is symmetric on the log scale around the log odds ratio. For the Table 9 combined liquid row, the printed lower bound 2.98 implies a log-scale midpoint of 3.68, against a printed OR of 3.08. The row's own coefficient and standard error (B = 1.13, SE = 0.20) give a Wald CI of about 2.09 to 4.58. Replacing only the lower bound with 2.09 restores a midpoint of 3.08, and the printed upper bound 4.54 lies inside the derived range of 4.51 to 4.65. Under the rounding bounds, the printed lower bound is outside the derived range of 2.06 to 2.12 by about 0.86.

For the Table 9 thickened-liquids row, the printed p of .010 is outside the derived range (.011 to .014) implied by Wald 6.07 with 2-decimal rounding of B and SE. This shift does not change the decision at alpha .05.

## Falsification Checks & Alternative Explanations

The four sealed checks were tested against plausible alternatives. A chi-square computed with a continuity correction would give different values; the printed chi-square values match the uncorrected form, so the test form is confirmed. The printed odds ratios for chk-3 and chk-4 are adjusted values, and CI symmetry does not depend on adjustment. The adjusted ORs were not refit because no patient-level data are available.

Recorded discrepancies, not counted. Single-cell discrepancies follow the brief's single-cell rule; the others are rounding-level or do not change any significance decision.

1. Table 9, combined liquid row, lower CI bound 2.98. Derived from B = 1.13 and SE = 0.20, the bound is about 2.09 (range 2.06 to 2.12). The printed row is internally inconsistent; the value 2.09 restores the log-scale midpoint. This is a single printed cell contradicted by the row's own other values, so it is not counted. It is flagged for author or orchestrator review.
2. Table 2, absent-group FEES cell printed as "6 (0.1)". 6/831 = 0.7%; the column percentages sum to 99.1 with 0.1 and to about 100 with 0.7. Single-cell typo, not counted.
3. Table 9, thickened-liquids row (refined UTI model), printed p = .010; Wald 6.07 derives p of .011 to .014. Decision unchanged (significant). Not counted.
4. Table 7, NPO odds ratio printed 25.40; derived range 25.41 to 25.66 at the rounding bounds of B. Rounding-level, not counted.
5. Table 1, MRS row: 266 categorized and 498 missing sum to 764 of N = 1,216, leaving 452 patients in no printed category. Footnote b states the variable was removed from the study. The footnote discloses removal, but the row does not reconcile, so it is recorded here and not counted.
6. Text (Results, Discussion summary): "approximately one in ten patients developed either aspiration pneumonia and/or UTI." The printed counts give 114 + 122 - 18 overlapping = 218 patients, or 17.9%. The statement contradicts the printed cells. Not counted; flagged for author review.
7. Text: liquid restrictions were "recommended for 11% of participants" without dysphagia. Table 3 gives 11 + 85 = 96 of 831, or 11.6%, which rounds to 12%. Printed-truncation pattern; not counted.
8. Tables 4 and 5 formatting: "0.001" printed for chi-square 221.2 and "0.000" for two rows, where "<0.001" would be the consistent form. Decision unchanged. Not counted.
9. Table 3 chi-square for dysphagia by liquid restriction is not printed; the derived chi-square is 319.7. Noted only.

Not audited: the text's NIHSS-to-LOS odds ratio (5.15, CI 3.69 to 7.17) is not in any printed table, and no 2x2 for it can be rebuilt from printed material. Interrater agreement (2246/2348 = 95.6%, printed as 96%) is consistent; the Kappa of .913 cannot be recomputed without the cell counts.

## Limitations & Scope of Verdict

The verdict covers four sealed statistics from the printed tables in the JATS XML. It does not cover the logistic models as a whole (no patient-level data, so no refit), the NIHSS and LOS analyses (footnoted denominators of 96 and 107 for the NIHSS rows, not rebuilt), the Figure 1 flow diagram (image not read), or the ICD-10 coding and data extraction, which the paper describes but which cannot be verified from printed material. No supplementary data were found in the cached source (precheck reports zero supplement files).

Of the 26 printed coefficient rows, 24 were consistent within rounding. The two exceptions are recorded above and are not counted as findings under the single-cell and rounding rules in the brief. The report makes no claim about the clinical management decisions, the choice of covariates, or the causal reading of the associations.
