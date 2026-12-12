# Audit Report: Allogeneic Umbilical Cord Blood-Derived Mesenchymal Stem Cell Implantation Versus Microfracture for Large, Full-Thickness Cartilage Defects in Older Patients: A Multicenter Randomized Clinical Trial and Extended 5-Year Clinical Follow-up.

- Work ID: `clin-pmc7809531`
- Track: `clinical-trials`
- DOI: `10.1177/2325967120973052`
- PMCID: `PMC7809531`
- Journal: Orthopaedic journal of sports medicine

## Target Work & Canonical Source Anchors

The target is a randomized phase 3 trial comparing an allogeneic umbilical cord blood-derived mesenchymal stem cell and 4% hyaluronate composite (UCB-MSC-HA) against microfracture for full-thickness knee cartilage defects, with a 48-week primary endpoint and an extended observational follow-up to 60 months. The canonical anchors are the JATS XML full text for PMC7809531 (SHA-256 `d9770a8cac0f23c6ea76b352e1631ea2dba9cedffcca8aeb531b0ae36177ccb0`) and the two ClinicalTrials.gov records NCT01041001 and NCT01626677 listed in the source snapshot.

Printed participant counts in the text and tables were used as the denominators. The text reports 114 randomized (57 per arm), 103 who received an intervention (50 UCB-MSC-HA and 53 microfracture), and 89 who completed the 48-week assessment (43 and 46). The text reports 73 participants in the 60-month follow-up. The sum 43 + 46 = 89 was derived and matches the printed total. Table A3 prints 38 and 39 for the follow-up baseline set, a derived total of 77, which does not match the 73 in the text.

## Audited Claims & Verbatim Quotes

The primary outcome row of Table 2 is quoted from the XML: "Improved (at least 1 ICRS grade) 42 (97.7) 33 (71.7) .001 b". The same table prints the odds ratio as "Odds ratio (95% CI) 16.55 (2.06-133.03)". The Methods state: "Between-group differences for the primary efficacy outcome and subgroup analyses (age and lesion size) were performed using the Fisher exact test." The footnote to Table 2 reads "b Pearson chi-square test." Table 1 prints "Age, y 55.3 ± 8.9 54.4 ± 10.8 .682" for the two arms with n = 43 and n = 46.

The audited claims are therefore: (a) the 2x2 primary outcome counts 42/43 and 33/46 yield the printed P value of .001; (b) the printed odds ratio and its interval are internally consistent on the log scale; (c) the printed age means are arithmetically feasible for the stated denominators when ages are integer years.

## Deterministic Forensic Verification

Four checks were run with the repository kernels. The printed values are the counts and statistics in the tables. All derived values below were computed from those counts.

1. Contingency check on the Table 2 primary outcome, table [[42, 1], [33, 13]] with row totals 43 and 46 and reported P = .001. Derived outputs: uncorrected Pearson chi-square 11.277 (P = 0.00078), Yates-corrected chi-square 9.406 (P = 0.00216), and two-sided Fisher exact P = 0.00084. Verdict: clean. The printed .001 matches the uncorrected Pearson and the Fisher exact values at three decimals; the Yates-corrected value would print as .002.
2. Log-scale midpoint check on the printed odds ratio 16.55 with interval 2.06 to 133.03. Derived: log midpoint ratio 16.554, asymmetry z of 0.0002. Verdict: clean.
3. GRIM check on the arm with n = 43 and printed mean 55.3. Derived: feasible integer sums 2376 to 2380, nearest feasible means 55.2791, 55.3023 and 55.3256. Verdict: clean.
4. GRIM check on the arm with n = 46 and printed mean 54.4. Derived: feasible integer sums 2501 to 2504, nearest feasible mean 54.3913 (absolute delta 0.0087). Verdict: clean.

Additional derived values were computed but were not run as verified checks: the Wald risk difference 25.94 with interval 12.17 to 39.70 (derived 25.935, 12.166 to 39.705, which matches print); the four subgroup Fisher P values 0.0093, 0.0425, 0.0038 and 0.0147 (printed .009, .043, .004 and .015); and the sex-row Fisher P of 1.0 (printed >.999).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed P value of .001 is reproduced by the exact test and by the uncorrected Pearson chi-square, which is the procedure named in the Table 2 footnote. The Methods name the Fisher exact test for the primary comparison. Both procedures give the same printed value, so the difference between them does not change the reported number. Had the Yates continuity correction been used on the same counts, the derived P value would be 0.00216, which would print as .002. The counts are integers, so no rounding bound applies to the chi-square or Fisher values.

For the odds ratio, the Woolf log-scale interval from the 2x2 counts is 2.058 to 133.025 (derived). The printed interval is 2.06 to 133.03. The lower limit agrees at two decimals. The upper limit differs in the last printed digit (133.025 rounds to 133.02 or 133.03 depending on the unrounded value), and it was not counted as a discrepancy.

For the defect-size comparison (printed P = .051), the printed means and SDs give a pooled two-sample t of 2.23 on 87 degrees of freedom, a derived two-sided P of 0.028. Taking the rounding corners of each printed mean and SD (plus or minus 0.05 for means and plus or minus 0.05 for SDs), the derived P ranges from 0.0125 to 0.0562, which contains the printed .051. The printed value is therefore inside the rounding envelope and was not counted as a finding. This comparison was not run as a verified check.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the Table 2 P value is the choice of test. The Methods name Fisher exact and the footnote names Pearson chi-square. Both produce .001, so this difference does not change the printed value. A second alternative is that the subgroup or primary analyses used a different denominator; the subgroup denominators in Table 2 sum to the printed arm totals (age groups 9 + 22 + 12 = 43 and 11 + 21 + 14 = 46; initial defect size groups 8 + 20 + 15 = 43 and 15 + 22 + 9 = 46), which supports the 43 and 46 denominators used here.

The GRIM checks assume that age is recorded as whole years. If ages were recorded with fractional values, the feasibility test would not apply, and a pass would be uninformative. The checks show only that the printed means are arithmetically possible, not that they are the true values.

Several inconsistencies were noted and not counted. (a) In the ICRS grade distribution, the microfracture grade 4 cell prints 13 (28.2), while 13/46 = 28.26 rounds to 28.3, the value printed in the adjacent Not improved row. (b) Table A3 totals 77 participants (38 + 39) against 73 in the text and in Table A4(B) (36 + 37). (c) Table A4(B) prints the 48-month interval for pain as "34.7 to 51,8", with a comma in place of a decimal point. (d) The upper odds ratio limit differs in the last digit, as described above.

## Limitations & Scope of Verdict

The verdict covers only four deterministic checks: the primary 2x2 outcome table, the printed odds ratio interval midpoint, and two GRIM feasibility tests on age means. The verdict does not assess the secondary histologic, pain, WOMAC, IKDC, or adverse-event tables, the follow-up Table A4 intervals, the trial conduct, blinding, or the ClinicalTrials.gov records. No figure was read and no figure value is used in this report. The Fisher and chi-square values, the Woolf interval, the pooled t, and the subgroup P values are derived from printed counts; the means, SDs, counts and P values quoted from the tables are printed. Supplementary material was not reviewed. The verdict is REPRODUCED_CLEAN on the four verified checks, scoped to the stated tables.
