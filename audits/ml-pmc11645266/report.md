# Audit Report: A foundation model for clinician-centered drug repurposing

- Work ID: `ml-pmc11645266`
- Track: `ml-compbio`
- PMCID: `PMC11645266`
- Journal: Nature Medicine (2024)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC11645266, cached under the work identifier and anchored in `source_snapshot.json`. The paper introduces TxGNN, a graph neural network trained on a medical knowledge graph that ranks drugs as possible indications and contraindications for 17,080 diseases, and reports a pilot human study of its explanation module with 12 participants. The two supplementary files listed for the article were not retrieved, and the supplementary tables that hold the raw benchmark scores and trial logs were not checked. The main text contains no data table in the JATS record, so the verifiable content is the printed percentages, counts and test statistics in the Results and the figure legends.

## Audited Claims & Verbatim Quotes

Two questionnaire percentages in the Results were checked against their printed denominators. The first is "with 11 of 12 (91.6%) agreeing or strongly agreeing that the predictions and explanations provided by TxGNN were valuable". The second is "8 of 12 (75.0%) disagreed or strongly disagreed with relying on TxGNN’s predictions". The Figure 4 legend states that "The statistics are computed using a two-sided Tukey’s HSD test without multiple-test adjustments." The human study is described as "five clinicians, five clinical researchers and two pharmacists", and the Results report "192 trials (16 predictions × 12 participants)".

Other printed statements read in the Results were: the abstract claim of 49.2% and 35.1% gains; the zero-shot gains of 19.0% and 23.9% over the next best method; the standard-benchmark sentence "TxGNN achieved a 4.3% increase in AUPRC (0.913) over HAN", where HAN is given as 0.873; and the user-study P values for accuracy, confidence and time.

## Deterministic Forensic Verification

Two contingency rows were run and both fail. Each is sealed as a CONTINGENCY_MARGIN_IMPOSSIBILITY check (chk-1 and chk-2). The contingency kernel requires a percentage to equal the exact value rounded to the printed decimals, with half-up and half-even rounding allowed and no slack.

- Row 1, 11 of 12 printed as 91.6%. The exact value is 11 / 12 = 91.667%, which rounds to 91.7% at one decimal. A printed 91.6% can only come from values in the interval 91.55 to 91.65, and 91.667 lies outside it. The kernel also finds no integer denominator that yields 91.6% from the count 11. Sealed as chk-1.
- Row 2, 8 of 12 printed as 75.0%. The exact value is 8 / 12 = 66.667%, which rounds to 66.7%. A printed 75.0% requires a value in the interval 74.95 to 75.05, and 66.667 lies outside it. The kernel finds no integer denominator that yields 75.0% from the count 8. The count 9 of 12 gives exactly 75.0%, so a one-digit change to the count would close the row. Sealed as chk-2.

Rows run: 2 contingency rows, both failing, both sealed. Sibling rows were checked as well: the 11 of 12 and 8 of 12 rows are the only printed counts with percentages in the Results, and the 14.9% and 85.1% edge-importance shares sum to 100.0% with no counts printed.

Printed counts consistent with arithmetic: 16 predictions times 12 participants is 192 trials; 5 + 5 + 2 = 12 participants; 7 + 5 = 12 participants by sex.

Items that do not seal are listed in the next section, each with the arithmetic or the reason no kernel applies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, a printed value of 91.7% would match the count 11 of 12 at one decimal. A 91.6% value would require either truncation rather than rounding or a denominator that the kernel does not find. The paper does not state its rounding convention, so truncation is an unstated alternative. It is not a listed non-finding: the difference between 91.6 and 91.667 is 0.067, which is outside the half-unit tolerance of 0.05 at one decimal. The check therefore stands.

For chk-2, a printed value of 75.0% would match the count 9 of 12 exactly. Under the printed count 8, the exact value is 66.7%, and no integer denominator from 11 upward gives 75.0%. The sensitivity is therefore a single count: the count that the printed percentage implies is 9.

All values in this section were computed from the printed counts. The rounding bounds (91.55 to 91.65 and 74.95 to 75.05) are derived from the printed decimals. No value was read off a figure image.

Derived values, not sealed. The relative AUPRC gain of 4.3% over HAN was recomputed as (0.913 - 0.873) / 0.873 = 4.58%. Propagating the three-decimal rounding of both AUPRC values gives bounds of 4.46% to 4.70%, so the printed 4.3% lies outside them. The absolute difference is 0.040, or 4.0 percentage points. No kernel mode computes a relative gain from two printed values, so this row is reported here and not sealed.

## Falsification Checks & Alternative Explanations

The two sealed checks were rerun against the benign alternatives that the paper leaves open. Neither check is cleared.

- A different denominator. No denominator other than 12 is printed for the questionnaire, and the study's participant count of 12 is printed in three places. No integer denominator reproduces the printed percentages.
- A footnote-explained subgroup. The Figure 4 legend names the statistical test and gives no subgroup or missing-response footnote for the questionnaire.
- A rounding convention. The legend and the text print no convention. Half-up, half-even and truncation were considered. Half-up and half-even give 91.7%, and truncation gives 91.6%. Truncation is the only alternative that reproduces the printed value, and the paper does not state that it was used.
- Missing responses. No missing-response statement is printed. The denominator of 12 is taken as the full sample, as the paper states the participant count.

Items that were not sealed, with the reason for each:

- The paired t statistic t(11) = 3.64 with P < 0.01 is named as a Tukey HSD test. The legend says the test is two-sided and unadjusted. The unadjusted two-sided p for t = 3.64 with 11 degrees of freedom is 0.0039, which is consistent with P < 0.01 under that reading. Tukey HSD does not yield a t statistic, so the test identity is not settled and the row is not sealed as a clean check.
- The accuracy, confidence and time P values (0.0443, 0.0041, 0.0014) have no test statistic, degrees of freedom or base value printed, so no kernel can test them. The legend gives P = 0.0013 for time, against 0.0014 in the text. The gap is 0.0001, which equals the sum of two half-units at four decimals and is within tolerance.
- The abstract claims of 49.2% (indications) and 35.1% (contraindications) do not state a baseline. The main text's zero-shot gains are 19.0% and 23.9% over the next best method. No printed baseline makes the abstract figures recomputable, so the row is not sealed.
- The disease-area averages (25.72% and 18.67%) depend on per-area values in Supplementary Tables 1 and 2, which were not retrieved.
- The edge-importance AUPRC values (0.890, 0.886 and 0.628, each with a standard deviation) have no sample size printed in the main text, so no kernel can recompute a reported spread.

## Limitations & Scope of Verdict

The verdict covers only the printed percentages and counts in the Results and the figure legends of the cached main text. It concerns arithmetic consistency of those printed values. It does not assess the predictive performance of TxGNN, the validity of its benchmark, the choice of baselines, or the study's conclusions about clinical usefulness. The supplementary files were not retrieved, so any value that depends on them remains untested. The two sealed rows concern questionnaire percentages in a pilot study of 12 participants and are recorded as provisional findings. Severity is tier 2 (table arithmetic). The headline impact is recorded as not affecting the headline claim, because the two miscounts change the magnitude of a questionnaire comparison without changing its direction.
