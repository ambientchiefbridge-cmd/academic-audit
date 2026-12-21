# Audit Report: EcoEvo-MAPS: An Ecology and Evolution Assessment for Introductory through Advanced Undergraduates

- Work ID: `educ-pmc5998322`
- Track: `education-policy`
- DOI: `10.1187/cbe.17-02-0037`
- PMCID: `PMC5998322`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc5998322` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5998322&retmode=xml` (SHA-256: `6d3526f940dfb3a7619e279b2a33b95393aa28e0ec91639e4b624ae56c8f1948`)

The target is a psychometric and assessment-development paper describing EcoEvo-MAPS, a 63-statement likely/unlikely instrument on ecology and evolution concepts, with 9 question stems. The final version was administered online to 3,237 students in 38 courses at 22 institutions (Methods, printed). After exclusions, 2,142 responses were analyzed (Methods, printed). The paper prints six tables and two figures. The audit used the JATS full text. The two figures were not read, and the supplementary files were not available, so no image or supplement value is used in this report. Precheck found no retraction, expression of concern, registry record, or linked code. Printed values are labeled as printed; values computed from them are labeled as derived.

## Audited Claims & Verbatim Quotes

Rows run and sealed. Diagnostic rows run: 34 (Table 3, 23 rows; Table 4, 11 rows) for percent-correct differences, plus 22 institution rows of Table 2 and the Table 5 coefficients and the Tukey and ANOVA statistics. Sealed as checks: 3. Those are E01, E02, and E03.

Claim 1 is the Methods sentence "we administered the final version of EcoEvo-MAPS online through the Qualtrics platform to 3237 introductory to advanced students enrolled in 38 courses at 22 institutions." Table 2 prints the final-administration counts in brackets. The 22 bracketed values sum to 3,237 (derived), which matches the Methods total. This is check E01.

Claim 2 is the Results sentence "t(445) = 7.751; p < 0.001" for the 100-level versus 300-level Tukey comparison, and the sentence "t(453) = 13.377; p < 0.001" for the 100-level versus 400-level comparison. Both are sealed as E02 and E03. Each is a two-tailed t test with the printed degrees of freedom.

Claim 3 is the sample flow: 3,237 administered, 2,750 consenting and 18 or older (printed; 84.96% of 3,237, derived, printed as 85%), and 2,142 analyzed (printed; 77.89% of 2,750, derived, printed as 78%). Both printed percentages reproduce. This flow was not sealed as a check.

Claim 4 covers Tables 3 and 4. Table 3 lists 23 topics with percent correct for entering first-year students (n = 363) and seniors (n = 235), with the difference printed as a column. Table 4 lists 11 topics under a below-50 rule. The printed differences were recomputed as diagnostics. The rounding bounds for each difference are the senior bound minus the first-year bound, taken as the printed integers plus or minus half a unit. Every printed difference lies inside those bounds.

Claim 5 is Table 5, the linear mixed model with N = 2142. Estimate, SE, and p are printed for 10 factors. No t value or confidence interval is printed, so these rows were not sealed.

## Deterministic Forensic Verification

E01 is a claim_consistency check in flow mode with partition set to true. The parts are the 22 bracketed final-administration counts from Table 2, the unit is students, and the reported total is 3,237 from Methods. The sum of the parts is 3,237 (derived), with no difference. The methods quote is the Methods sentence above.

E02 and E03 are nhst checks with test type t, two tails, alpha 0.05, and three-decimal rounding. E02 has t = 7.751 with 445 df and a printed p below 0.001. E03 has t = 13.377 with 453 df and a printed p below 0.001. Both recomputed p values are below 0.001, so both reproduce. The methods quote is the Methods sentence "To compare student scores among courses at different levels within one institution, we conducted a one-way analysis of variance (ANOVA) with a Tukey post hoc test."

Diagnostic results, derived and not sealed:
(a) Table 3 and Table 4 differences. Across 34 rows, no printed difference lies outside its rounding bounds. Under the rule that a row flags only when derived and printed values differ by more than two half-units, which is more than 1.0 for integer percentages, zero rows flag. Derived differences differ from printed by 1 in four rows: Tree-reading D (13 derived, 12 printed), Matter not created or destroyed (11, 10), Punnett square (5, 6), and Reading trees top to bottom (6, 5).
(b) Table 2 course counts sum to 38 (derived), matching the Results text.
(c) The sample flow in Claim 3 reproduces (derived percentages 84.96 and 77.89).
(d) The Table 5 estimate/SE ratios (derived) are 6.40, 4.33, 4.80, 7.33, 4.00, 3.40, and 2.83 for gender, URM status, biology major, GPA, first-generation status, AP Biology, and transfer status. Their two-sided p values are consistent with the printed p values after rounding. Without a printed t value, beta and SE alone test nothing, so these are not counted.

Discrepancies seen but not counted, listed as the brief requires:
(a) The Results text says 2,622 students at 23 institutions took the pilot versions. Table 2 lists 34 institution rows. The first-number column sums to 5,892 across all 34 rows and to 5,191 across the 22 final rows (both derived), and the difference between the two figures is not explained by the printed columns. This cannot be reconciled from the printed values.
(b) Table 2 has two rows with the same values, Diverse Fields in the Rocky Mountains with 173 students and 173 final, but the course counts differ (3 and 1). The whole row is not duplicated, so this is not a cloned-tuple finding.
(c) The Table 3 caption states differences greater than 10%. Three rows print a difference of 10: primary production (73 to 83), matter (56 to 67), and food web interpretation (68 to 78). Derived bounds for these rows are 9 to 11, 10 to 12, and 9 to 11, so the printed value cannot settle the threshold.
(d) The Table 4 caption states seniors below 50% correct. The toxicants row prints seniors at 50, which is not below 50.
(a2) The abstract refers to more than 3000 students at 34 institutions. The 34 institutions match the 34 rows of Table 2, while the Results text gives 23 pilot institutions. This difference is not counted.
(e) The Tukey comparisons print three different degrees of freedom (445, 453, and 104). A single Tukey error df would be shared across comparisons, so the paper's test variant or the df reporting may differ. The Methods name the Tukey test only.
(f) The Results print t(104) = 2.520 with p = 0.001. The recomputed two-tailed p is 0.0133 (derived). The decision at alpha 0.05 is unchanged.
(g) The ANOVA F = 96.916 with df = 2 and p below 0.001 does not print its error df. The eta-squared of 0.279 implies an error df of about 500 (derived, range 499.7 to 502.2), which cannot be confirmed from printed values.

Near-threshold rows: three Table 3 rows printing a difference of 10, and one Table 4 row with seniors at 50. None of these is a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For E01, the sum of the 22 printed counts is exactly 3,237. A one-unit change in any single bracketed count would move the sum to 3,236 or 3,238 (derived), which differs from the printed total, so the partition check would flag a single-cell change of one student. Counts of this kind carry no rounding band.

For E02 and E03, the sensitivity is the t statistic. A two-tailed p of 0.001 at 445 df corresponds to a t value near 3.3 (derived), so the printed t of 7.751 sits far above the threshold for the stated p bound. Changing the df within any plausible range does not move either p across 0.001.

For the Table 3 and Table 4 diagnostics, the rounding bounds are the printed integers plus or minus half a unit at each end. The derived differences in the four rows noted above fall within those bounds. Under the two-half-unit flag rule, no row would be flagged. The mechanism diagram shows the sample flow and the sealed checks.

## Falsification Checks & Alternative Explanations

For E01, the alternative explanation tested is that some brackets are omitted because they belong to the pilot or to non-final institutions. The printed Table 2 bracket values are only shown for final institutions, and their sum matches the 3,237 total printed in Methods exactly, so no omitted final bracket is implied. The non-final rows carry no brackets and are excluded from the sum by the table's own layout.

For E02 and E03, the alternative tested is a different tail or df. Two-tailed p values reproduce. A one-tailed reading would yield smaller p values, which would not change the reported bound. No alternative df within the range of the Tukey comparisons changes the bound.

The discrepancies (a) to (g) above were not counted. For (a) the printed columns do not reproduce the pilot count under any stated definition, so the item is unresolved rather than shown to be an error. For (b) and (c), the printed values are consistent with the stated rules at the rounding bounds. For (d) the printed value is at the boundary of a caption rule. For (e) and (g) the test variant or the df is not printed. For (f) the decision is unchanged.

## Limitations & Scope of Verdict

The verdict covers the printed JATS text, Tables 2 through 5, and the Methods and Results sentences that cite them. No individual-level data, codebook, or analysis script was available, so the mixed model, the IRT models, and the DIF analysis could not be re-estimated. Only three checks were sealed, all of them count-sum or Tukey-statistic checks. The percent-correct difference columns were recomputed as diagnostics but not sealed, and Table 5 supplies no test statistic. The two figures and the supplemental tables were not read. The verdict does not assess the content validity of the instrument, the faculty review process, or the choice of IRT or classical test theory.
