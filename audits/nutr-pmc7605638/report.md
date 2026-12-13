# Audit Report: Performance of nucleocapsid and spike-based SARS-CoV-2 serologic assays.

- Work ID: `nutr-pmc7605638`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0237828`
- Journal: PLoS ONE (2020)

## Target Work & Canonical Source Anchors

The target is a 2020 PLoS ONE diagnostic-performance study of three in-house ELISAs (trimer spike IgG, trimer spike IgA and nucleocapsid IgG) and several commercial serologic assays for SARS-CoV-2 antibodies. The study used 100 PCR-confirmed COVID-19 plasma samples as positives and 300 pre-epidemic samples as negatives, a sample set summarised in Table 1, where the three sources sum to 300 negatives (66 HIV-infected, 70 vaccinated healthy controls and 164 blood donors) and the total is 400. The canonical source is the PMC-hosted JATS XML cached for PMC7605638, which carries the PLoS ONE DOI above. The XML lists four tables and one figure; the supplementary appendix and the spreadsheet were listed as separate files and were not analysed, so every value below comes from the main text and the printed tables.

## Audited Claims & Verbatim Quotes

The audit targeted the performance values that can be recomputed from printed true and false counts: sensitivity, specificity and accuracy for each assay at the cutoff the paper selected. The methods define sensitivity and specificity from true-positive and true-negative rates, and state that borderline results were excluded from the commercial-assay calculations. The verified quotes used are:

- Table 2 caption: "Performance of the in-house ELISAs using different calculated cutoff values".
- Table 3 caption: "Performance of commercial assays".
- Methods on the commercial assays: "the borderline results were excluded from calculation".
- Methods on the selected cutoff: "the cutoff with the highest accuracy", defined in the text as the percentage of true positive and negative results divided by the total.
- Text on the trimer spike IgG false positives: "the one sample that was repeatedly false positive turned negative with spiking".

## Deterministic Forensic Verification

Nine checks were recorded in `proof.json`, all of type `contingency`. Each check takes the printed true and false counts for one assay at its selected cutoff, with the indeterminate counts placed in a separate column, and recomputes sensitivity, specificity and accuracy at one decimal place. Printed values are the numbers in the paper. Derived values were computed from the counts. No value was read from a figure image.

Three in-house checks use the ROC-based cutoffs that the text selects: trimer spike IgA at 0.15 (90 of 100 true positives, 300 of 300 true negatives, derived accuracy 97.5), trimer spike IgG at 0.28 (90 of 100, 298 of 300, derived specificity 99.33 and accuracy 97.0), and nucleocapsid IgG at 0.19 (89 of 100, 295 of 300, derived specificity 98.33 and accuracy 96.0). Six checks cover the Table 3 commercial columns: EDI IgG (82 of 97 sensitivity 84.54, 274 of 288 specificity 95.14, accuracy 356 of 385 giving 92.47), EDI IgM (70 of 95, 299 of 299, accuracy 369 of 394 giving 93.65), Euroimmun IgA (95 of 100, 266 of 284, accuracy 361 of 384 giving 94.01), Euroimmun IgG (82 of 99, 297 of 298, accuracy 379 of 397 giving 95.46), ChemBio IgG (92 of 100, 280 of 300, accuracy 372 of 400 giving 93.00) and ChemBio IgM (82 of 100, 275 of 300, accuracy 357 of 400 giving 89.25). Each printed value matches the derived value at one decimal place, with the ChemBio IgM accuracy at the boundary: 89.25 derived, 89.3 printed.

Each check also confirms the row totals of 100 positives and 300 negatives, which means the indeterminate counts in the table are consistent with the group totals. For example, the EDI IgG indeterminate count of 15 in Table 3 equals 3 indeterminate positives plus 12 indeterminate negatives. All nine checks returned REPRODUCED_CLEAN, with no percentage mismatch and no margin impossibility.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the three-step pattern used in the other bundles: printed counts go in, derived percentages are computed, and the derived values are compared at printed precision. Rounding bounds were computed where the printed value sat close to a boundary. For the ChemBio IgM accuracy, the exact value is 89.25, so the printed 89.3 holds only under round-half-up; under round-half-even the printed value would be 89.2, and the check was recorded against the half-up convention. For the EDI IgM sensitivity, the exact value of 70 of 95 is 73.68, which rounds to the printed 73.7 with a margin of 0.03 to the nearest rounding boundary.

Counterfactual values were computed for the confidence intervals, which are the only printed quantities that do not reproduce under one method. For the 295 of 300 nucleocapsid specificity, the Wald interval gives 96.9 to 99.8 and the Wilson interval gives 96.2 to 99.3, while the printed intervals are 96.8 to 99.8 in one block and 97.8 to 99.8 in the other. The 97.8 value would need a Wald-type lower bound of 97.8, which no standard method gives for this count. For the 300 of 300 trimer spike IgA specificity, the Wald interval is 100.0 to 100.0, while the Wilson interval is 98.7 to 100.0 and the Clopper-Pearson interval is 98.8 to 100.0; the printed interval of 98.7 to 100 matches the Wilson lower bound. The paper does not state the interval method, so none of these is counted as a finding.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries a methods_quote field. For the in-house checks the quote is the highest-accuracy cutoff rule, and for the commercial checks it is the exclusion of borderline results. The following items were checked as possible discrepancies and were not counted.

The nucleocapsid specificity CI in the ROC block (97.8 to 99.8) disagrees with the same count of 295 of 300 printed elsewhere as 96.8 to 99.8, and the Wald lower bound of 96.9 matches neither exactly. The two printed values differ by one digit in the lower bound, which is recorded as a single-cell typo. The trimer spike IgA specificity CI in the first block (96.8 to 99.8) differs from its Wald lower bound of 96.9 by 0.1 point, which is within the 0.2-point tolerance and was not counted. The Table 3 EDI IgM sensitivity interval upper bound of 82.6 differs from the Wald upper bound of 82.5 by 0.1 point and was not counted.

Table 4 and the text disagree in two places. The text states that one trimer spike IgG false positive turned negative with spiking, while the table lists 4 samples at 100 percent for that row; the text states that four nucleocapsid IgG false positives turned negative, while the table lists 1 sample at 100 percent. The two counts appear transposed, and this is recorded as a single-pair typo and not counted. The text also states that only one Euroimmun IgA false positive, out of 18, decreased substantially to negative, while the table lists 2 of 18 turning negative; this may reflect a difference between substantial decrease and conversion to negative, and it is not counted. The other Table 4 rows reconcile with Table 3: the 14 EDI IgG and 18 Euroimmun IgA false positives match the negative-group arithmetic, and the 8 of 22 EDI IgG false positive and indeterminate samples stated in the text equal 4 plus 4 in the table.

## Limitations & Scope of Verdict

The verdict covers nine recomputations of printed counts. Area-under-curve values were not recomputed, because the ROC coordinates were not printed in the text or tables. The Table 4 spiking counts were not checked as checks, because the number of samples tested in each row is not stated in a form that fixes a denominator. The supplementary appendix and the spreadsheet were not available as text, so the individual-sample data behind the counts could not be inspected. The interval method for the Table 2 and Table 3 confidence intervals is not stated, and the printed intervals are not consistent with a single standard method, so no interval check is counted. The verdict is therefore limited to the sensitivity, specificity and accuracy values and the margin arithmetic of Tables 2 and 3. It does not assess the sample design, the spike and nucleocapsid antigen choices, the reference standard or the clinical interpretation, which are outside a recomputation audit.
