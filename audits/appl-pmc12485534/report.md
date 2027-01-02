# Audit Report: Effectiveness of nirsevimab among infants in their first RSV season in the United States, October 2023-March 2024: a test-negative design analysis.

- Work ID: `appl-pmc12485534`
- Track: `applied-econ`
- DOI: `10.1016/j.lana.2025.101196`
- PMCID: `PMC12485534`
- Journal: Lancet regional health. Americas

## Target Work & Canonical Source Anchors

The audited article reports a test-negative analysis of nirsevimab effectiveness among infants in their first RSV season, using electronic health record data from six VISION Network healthcare systems. The study window is October 8, 2023 to March 31, 2024. The analysed population is 5,039 emergency department (ED) encounters and 1,025 hospitalizations for RSV-like illness, among infants aged under eight months or born during the study period.

The canonical source is the PMC JATS XML record for PMC12485534 (source `pmc_pmc12485534`, SHA-256 `09d407b65ce74e693c58ead05ca995d358f843f7152f21ea6556fe7de7358193`), retrieved on 2027-01-02. Supplementary Tables S1 to S11 and Supplementary Figures S1 and S2 are listed in the article but were not retrieved, so every check below uses only the main-text tables and the abstract. The underlying encounter-level data are not available, as the article states.

The article reports nirsevimab effectiveness of 77% (95% CI 69% to 83%) against RSV-associated ED encounters and 98% (95% CI 95% to 99%) against RSV-associated hospitalization. These are adjusted product-effectiveness values computed as one minus an adjusted odds ratio.

## Audited Claims & Verbatim Quotes

The claims audited were the printed counts and percentages in Table 1 (ED encounters), Table 2 (ED effectiveness), Table 3 (hospitalizations), Table 4 (hospitalization effectiveness), and the abstract counts. Quotes used as evidence include the abstract sentence "Among 5039 ED encounters with RLI among infants in their first RSV season, 2045 (41%) were RSV-positive and 446 (9%) received nirsevimab", the Table 1 facility row "Small metro 527 (11) 335 (11) 192 (9)", and the Table 3 row "Born before or on October 1, 2023 694 (68) 275 (66) 419 (69)".

The Discussion states that "median time since dosing was only 48–54 days". Table 2 prints a median of 52 days (27 to 84) for the ED nirsevimab group and Table 4 prints 48 days (24 to 82) for the hospitalization group. The value 54 does not appear in any table, so this sentence is compared with the tables below and is not sealed as a check.

Abstract counts were compared with the tables: 5,039 equals the Table 1 total, 2,045 (41%) equals the RSV-positive ED total (2045 / 5039 = 40.6%, printed 41), 446 (9%) equals the nirsevimab ED total (446 / 5039 = 8.9%, printed 9), 1,025 equals the Table 3 total, 605 (59%) equals the RSV-positive hospitalization total (605 / 1025 = 59.0%), and 95 (9%) equals the hospitalization nirsevimab total (95 / 1025 = 9.3%, printed 9). All of these match.

## Deterministic Forensic Verification

Every printed count-and-percentage pair in Tables 1 and 3 was recomputed. Columns 1 to 3 (all encounters, RSV-negative, RSV-positive) were divided by the printed column total, and the nirsevimab row-percentage columns were divided by the printed row total. Every block of Tables 1 and 3 (site, facility urban-rural class, month, race and ethnicity, Social Vulnerability Index quartile, and number of underlying-condition categories) was summed and reconciled to the printed column total, and every block sums exactly. Table 2 and Table 4 percentages were recomputed from their printed row totals by hand. Their counts reconcile with Tables 1 and 3: 63 = 47 + 16, 446 = 250 + 196, 601 + 4 = 605, and 930 + 95 = 1,025.

Counted by the script after the last change: 545 printed percentage cells were examined across the four tables. Of these, 543 had a non-zero denominator and were recomputed; the two Cystic fibrosis cells in the nirsevimab columns of Table 1 have a zero row total and cannot be tested. Of the 543 recomputed cells, 536 reproduce the printed whole number within the half-unit rounding bound, and 7 do not. The 7 failing cells are sealed in `proof.json` as separate `contingency` checks with the verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`. No passing cell was sealed as its own check. Sealed checks: 7.

The seven failing cells are listed here with the exact value and the printed value:

1. Table 1, facility urban-rural class "Small metro", all ED encounters column: 527 / 5039 = 10.458%, printed 11%.
2. Table 1, number of underlying-condition categories "0", all ED encounters column: 4861 / 5039 = 96.468%, printed 97%.
3. Table 1, Social Vulnerability Index "Quartile 4", RSV-positive column: 357 / 2045 = 17.457%, printed 18%.
4. Table 1, number of underlying-condition categories "1", RSV-positive column: 51 / 2045 = 2.494%, printed 3%.
5. Table 3, "Born before or on October 1, 2023", RSV-negative column: 275 / 420 = 65.476%, printed 66%. The paired row "Born after October 1, 2023" prints 145 (35) in the same column; 145 / 420 = 34.524%, printed 35%, so the printed pair sums to 101%.
6. Table 3, "Chronic lung disease of prematurity", RSV-positive column: 3 / 605 = 0.496%, printed 1%. The table prints "<1" for values below one per cent elsewhere in that column.
7. Table 3, "Neuromuscular disease", all hospitalizations column: 97 / 1025 = 9.463%, printed 10%.

Each failing value lies between 0.50 and 0.54 percentage points from the exact value, just outside the half-unit bound. The nirsevimab effectiveness estimates are not affected by any of these cells.

Leads from the automated screen were checked one by one. Seven leads were reviewed: the Medicaid and maternal-vaccination-linkage rows of Table 1 (2021 (68) and 2561 (86)), and the Medicaid row of Table 3 (216 (51)), all reproduce on the correct column totals (2021 / 2994 = 67.5%, which rounds to 68; 2561 / 2994 = 85.5%, which rounds to 86; 216 / 420 = 51.4%). The SVI Quartile 4, UMC "1", and chronic lung rows are the three failing cells 3, 4 and 6 above. The Table 2 lead (OWN DENOMINATORS) reproduces on the block sums. The full cell-by-cell check also found failures 1, 2, 5 and 7, which the lead list did not flag.

Effectiveness figures were not recomputed. The adjusted odds ratios and their confidence limits are not printed, so no deterministic kernel check can reproduce 77% or 98%. As a derived, unadjusted comparison only, the printed counts give a crude effectiveness of 78.3% for ED encounters (RSV-positive: 63 nirsevimab and 1,982 without nirsevimab; RSV-negative: 383 nirsevimab and 2,611 without nirsevimab) and 97.6% for hospitalization (RSV-positive: 4 nirsevimab and 601 without; RSV-negative: 91 nirsevimab and 329 without). These crude values sit near the printed adjusted values, but they are not a test of the adjusted estimates.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed cell, the count that the printed percentage implies on the printed column total is given in the check's counterfactual summary. For example, the printed 11% for Small metro implies a count between 530 and 579 on N = 5039, and the printed 97% for UMC "0" implies a count between 4863 and 4913. For the Social Vulnerability Index Quartile 4 cell, the printed 18% implies a count between 358 and 378 on N = 2045. Those counts would break the block totals printed in the same table, so the discrepancy is a rounding or transcription mismatch rather than a different denominator.

Denominators that would reproduce each printed percentage from its printed count were also computed. For Small metro the range is 4583 to 5019, for UMC "0" 4986 to 5037, for the Quartile 4 cell 1930 to 2040, for UMC "1" 1458 to 2040, for the Born-before negative cell 414 to 419, for the chronic lung positive cell 201 to 600, and for the neuromuscular cell 924 to 1021. No printed total of the relevant column or block falls in any of these ranges as a denominator for that cell. The one printed number that falls inside some ranges, 419 (the RSV-positive Born-before count), is the count of a different column and is not a benign denominator for the RSV-negative cell.

Missing-data footnotes were checked for every sealed cell. Table 1 prints 361 unknown Medicaid statuses and 2,230 unknown gestational ages. Table 3 prints 15 unknown ICU statuses, 129 unknown ventilation statuses, 23 unknown Medicaid statuses and 381 unknown gestational ages. These footnotes describe variables whose percentages are printed on the full column total, so they do not explain the failing cells. Several of the printed percentages for ICU, ventilation and Medicaid use the full N even though the footnotes disclose missing values; those cells reproduce on the full N and are therefore not failures, but the choice of denominator is not stated in the table.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, a different column total. The printed column totals (5039, 2994, 2045, 1025, 420, 605) are the only totals the tables print for these columns, and the block sums reconcile exactly to them. A different denominator would have to be a total that the paper does not print for that column.

Alternative explanation 2, a subset of encounters with missing data. For the Small metro and UMC cells the facility and UMC blocks are complete, so no unanswered item explains a shortfall. For the SVI Quartile 4 cell the SVI Unknown row is included in the block, so the block is complete to 2045 and the reported shortfall cannot be attributed to unknown SVI.

Alternative explanation 3, a footnote-explained denominator. The footnotes quoted in each check describe unknown counts for other variables. None states that the facility, UMC, SVI or birth-date rows use a smaller base.

Alternative explanation 4, a one-sided rounding convention. The remaining 536 cells reproduce under half-up rounding, and the seven failing cells would reproduce only under a rounding rule that rounds up at values just below .5 (for example 10.458 to 11). Under that rule many other printed values in the same tables would also be inflated, and they are not (for example 1,991 / 2,045 = 97.36% is printed 97, and 2,870 / 2,994 = 95.86% is printed 96). The seven cells therefore do not follow one consistent convention.

Alternative explanation 5, a later data revision. The article gives no revision history for Tables 1 and 3 in the cached record, so a later correction cannot be ruled out from the source alone. This is stated as a limitation.

Not sealed, and why. The sentence "median time since dosing was only 48–54 days" is not sealed. The lower bound (48) matches the hospitalization median in Table 4, and the ED median is 52 in Table 2. The upper bound of 54 is not printed in any table, so no matched pair exists that has the same endpoint, population and time. It is reported here as an unmatched number for the reader to check against the article's supplement.

Not sealed, and why. The adjusted effectiveness values (77%, 98%) and their intervals were not tested, because the adjusted odds ratios are not printed. Sensitivity analyses reported in the supplement (Table S5) were not retrieved, so their robustness claims were not tested.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED because seven printed percentages fail their own kernel check. All seven are descriptive cells in Tables 1 and 3, each off by about half a percentage point, and none is used in the effectiveness estimates. The severity tier is tier 3, minor rounding, and the headline impact is stated as not affecting the headline estimates.

The audit covers the main-text tables and abstract of the cached JATS record only. The supplement (Tables S1 to S11), the sensitivity analyses, the SMD values and the adjusted model output were not retrieved, so the audit does not test them. The SMD columns cannot be recomputed from printed summaries. The effectiveness estimates cannot be recomputed because the adjusted model output is not printed. The published version may differ from the cached record, and no version history was available for comparison.

Denominator choices for ICU, ventilation and Medicaid percentages are not stated in the table text. Those cells reproduce on the full column total, which is consistent with the printed values, but the footnotes disclose missing values for the same variables. This is recorded as an observation, not a finding.

The check set was limited to contingency checks on printed percentages. No regression, confidence-interval, or registry check was sealed. The verdict is limited to the arithmetic of the printed tables, and makes no statement about the design, the data quality, or the validity of the effectiveness estimates.
