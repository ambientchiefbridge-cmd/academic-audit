# Audit Report: Neural network analysis of sleep stages enables efficient diagnosis of narcolepsy.

- Work ID: `ml-pmc6283836`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-018-07229-3`
- PMCID: `PMC6283836`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6283836` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6283836&retmode=xml` (SHA-256: `106979f5db76fac2b59c06cd6a6961e2aa7f639fd1c987438daf7235b4e451c1`)

The target is a 2018 Nature Communications article describing a neural-network scorer for sleep stages (Wake, N1, N2, N3, REM) and a narcolepsy marker. The JATS editorial metadata in the cached source lists a received date of 2017-10-01, an accepted date of 2018-10-15, and a published date of 2018-12-06. The abstract states that sleep stage scoring was validated in 70 subjects assessed by six scorers. The cached JATS file contains four tables and six figures. This audit uses only the printed numbers in Table 1 (scorer accuracy, Cohen's kappa, and paired t-test statistics), Table 3 (the ensemble confusion matrix, with 53,009 unweighted and 36,032 weighted analyzed epochs), and the abstract. Table 2 and Table 4 were read but no check was run on them. No figure values were read from images, and no value below is taken from a figure. The linked code repository (`stanford-stages/stanford-stages`) was not executed.

Values in this report are labelled as printed (copied from the JATS text), derived (computed from printed values in this audit), or counterfactual (a hypothetical recomputation). Derived values were computed with Python and SciPy in the audit working directory.

## Audited Claims & Verbatim Quotes

The abstract states: "Accuracy of sleep stage scoring was validated in 70 subjects assessed by six scorers." It also states: "The best model performed better than any individual scorer (87% versus consensus)."

The Table 3 footnote states: "The number of analyzed epochs were 53,009 (unweighted) and 36,032 (weighted)." The Methods tie rule states: "In the event of no majority vote for an epoch, the epoch was counted equally in all classes in which there was disagreement."

The unweighted rows of Table 3 are printed as percentages of all analyzed epochs, with a precision column and a sensitivity row. The Wake row reads 14.08% (Wake to Wake), 0.35%, 0.88%, 0.007%, 0.08%, with precision 0.91. The N2 row reads 0.29%, 0.59%, 52.58%, 1.27%, 0.66%, with precision 0.95. The REM row reads 0.54%, 1.17%, 0.78%, 0%, 13.45%, with precision 0.84. The sensitivity row for the unweighted block reads 0.88, 0.46, 0.89, 0.79, 0.92, and 0.87.

Table 1 reports paired t-test statistics and p values for each scorer against the model. The first accuracy entry reads 9.5 (3.8 x 10^-14) and the entry for scorer 3 reads 18.3 (6.0 x 10^-28). The stated design is 70 subjects, as quoted in the abstract.

## Deterministic Forensic Verification

Three checks of type `stem_metrics_forensics`, mode `classification_metric_algebra`, were run on the unweighted block of Table 3. Each class was treated one-vs-rest. The printed percentages were multiplied by 1000 to give integer units of 0.001 percent, so the total is 100,001 units. The Wake check used TP 14,080, FP 1,317, TN 82,642, and FN 1,962. The N2 check used TP 52,580, FP 2,810, TN 37,821, and FN 6,790. The REM check used TP 13,450, FP 2,490, TN 82,961, and FN 1,100.

Wake: derived precision 0.9145 against printed 0.91, with rounding bounds 0.9135 to 0.9154. Derived sensitivity 0.8777 against printed 0.88, with bounds 0.8768 to 0.8786. Both printed values reproduce.

N2: derived precision 0.9493 against printed 0.95, with bounds 0.9489 to 0.9496. Derived sensitivity 0.8856 against printed 0.89, with bounds 0.8780 to 0.8934. Both printed values reproduce.

REM: derived precision 0.8438 against printed 0.84, with bounds 0.8173 to 0.8720. Derived sensitivity 0.9244 against printed 0.92, with bounds 0.8928 to 0.9583. Both printed values reproduce.

Two further derived values were computed but not counted as checks. The unweighted diagonal sums to 86.76 percent of 100.001 percent, which is consistent with the 87 percent headline after rounding. The weighted diagonal sums to 93.95 percent of 99.963 percent. The weighted total differs from 100 by 0.037 percentage points, which is consistent with cell rounding.

Table 1 paired t-test p values were recomputed as two-tailed Student t tail probabilities. With 68 degrees of freedom, all twelve printed p values fall within a band of plus or minus 0.05 on the printed t statistic and plus or minus 5 percent on the printed mantissa. With 69 degrees of freedom, three entries fall outside that band: scorer 3 accuracy (t 18.3, printed p 6.0 x 10^-28, derived band 3.0 x 10^-28 to 4.1 x 10^-28), scorer 3 kappa (t 15.4, printed p 7.0 x 10^-24, band 4.3 x 10^-24 to 6.1 x 10^-24), and scorer 6 kappa (t 13.2, printed p 2.0 x 10^-20, band 1.2 x 10^-20 to 1.8 x 10^-20). These Table 1 p-value recomputations were not submitted as kernel checks, because the nhst kernel rounds recomputed p values to eight decimals and cannot distinguish values below 10^-8.

Discrepancy not counted as a check: the weighted block of Table 3 prints a precision of 0.91 for the N3 row. The printed weighted N3 row is 0%, 0%, 1.09%, 4.23%, 0%, which gives a derived precision of 0.7951 (4.23 / 5.32). Under two-decimal rounding of each cell, the maximum reachable precision is about 0.796, so the printed 0.91 is not reproducible under that convention. If the printed zero cells are read as anywhere up to 0.5 percentage points, 0.91 becomes reachable. The reading of the zero cells is therefore unresolved.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Precision for a row equals the diagonal cell divided by the row sum. Sensitivity for a column equals the diagonal cell divided by the column sum. For the weighted N3 row, the printed diagonal (4.23) and off-diagonal sum (1.09) give 0.795. A precision of 0.91 would need the off-diagonal sum to be 0.418 (counterfactual), which is a change of about 0.67 percentage points in the N2 cell. Changing only that cell to 0.42 (counterfactual) brings N3 precision to 0.9097, but it moves the weighted N2 sensitivity from the printed 0.95 (derived from 56.30 / 59.39 = 0.948) to 0.9588 (counterfactual). That value would then disagree with the printed 0.95. A single-cell correction therefore does not reconcile all printed values in the weighted block.

For Table 1, a degrees-of-freedom counterfactual was computed. If the paired test used n = 70 subjects (df 69), three printed p values would not reproduce at the printed t statistics. If the test used n = 69 pairs (df 68), all twelve printed p values reproduce within the stated bands. The data do not show which subject count was used. Exclusions are described in the Methods only as recording-level exclusions ("a few recordings"), with no subject count after exclusion.

## Falsification Checks & Alternative Explanations

Rounding. Every checked printed value in the unweighted block lies inside its derived rounding bounds, so rounding alone accounts for all three counted checks.

Table 3 cell transcription. The three counted checks use only cells printed in the unweighted block. A transcription error in a cell of that block would show up as a mismatch in the printed precision and sensitivity. None was found. The weighted N3 precision mismatch is not counted because it can be explained by a transcription error in one of the printed cells, by a different convention for zero cells, or by an error in the printed precision.

Subject exclusion for Table 1. The 68 degrees of freedom agree with a pairing of 69 subjects. The text describes recording-level exclusions only, so a subject-level exclusion is an unverified explanation for the difference from 70.

Different denominators. Precision and sensitivity could be computed over a different denominator, such as the consensus-agreement weighting. This was tested by comparing the unweighted and weighted blocks separately, and the unweighted block is internally consistent. The weighted block is discussed above.

Figures. The six figures were not used. Figure-based values such as hypnodensity plots are outside this audit.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for three checks on the unweighted block of Table 3. These checks show that the printed precision and sensitivity values match the printed cells within rounding. The verdict does not cover Table 2, Table 4, the figures, the supplementary tables, or the code repository, none of which were recomputed. The audit did not re-run the neural network or check the training and test partitioning.

Two discrepancies remain open and are reported for review rather than counted. The first is the weighted N3 precision of 0.91, which the printed weighted row does not reproduce under two-decimal rounding. The second is the Table 1 degrees-of-freedom mismatch, where the printed p values fit 68 degrees of freedom while the abstract states 70 subjects. Neither discrepancy changes the three counted checks. Neither is a judgment about the model's clinical value or the authors' reporting.
