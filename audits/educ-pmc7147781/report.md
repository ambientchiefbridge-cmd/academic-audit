# Effects of peer tutoring on middle school students' mathematics self-concepts

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7147781/) in PloS one (2020, [DOI 10.1371/journal.pone.0231410](https://doi.org/10.1371/journal.pone.0231410)) with the authors’ [public deposit](https://osf.io/rk43g/). The files used here are `self_concept_scores.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Did students receiving peer tutoring report larger gains in mathematics self-concept? I examined average scores separately from the proportion who improved. These questions can yield different answers, particularly if a few scores change substantially.

## Audited Claims & Verbatim Quotes

The selected passages include “All 0.46 3.30” and “All 0.49 2.91”. The methods anchor reads “T-test (95% confidence level) was used in order to analyze the differences in gain scores”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Difference in mean gains. The paper gives 0.46. The calculation gives 0.4605117.
- Tutoring gain. The paper gives 0.49. The calculation gives 0.4934043.
- Control gain. The paper gives 0.03. The calculation gives 0.03289256.
- Improved controls. The paper gives 96. The calculation gives 96.
- Declining controls. The paper gives 92. The calculation gives 92.
- Tutoring before. The paper gives 3.65. The calculation gives 3.64594.
- Tutoring after. The paper gives 4.14. The calculation gives 4.139344.
- Control before. The paper gives 3.70. The calculation gives 3.700158.
- Control after. The paper gives 3.73. The calculation gives 3.73305.
- Tutoring increases sum to 157 and decreases to 31 versus 158 and 30. Even the latter counts imply 16% decreasing. The archive gives 133 increases and 55 decreases.
- The control counts sum correctly. For grade seven 33 and 29 out of 62 round to 53% and 47%, versus 54% and 46%.
- Pretest across grades. F (2, 185) = 0.46, p = .63 gives p = 0.632. Rounding permits 0.62887 to 0.63516.
- Posttest across grades. F (2, 185) = 0.02, p = .98 gives p = 0.9802. Rounding permits 0.97531 to 0.98511.
- Gains across grades. F (2, 185) = 0.55, p = .47 gives p = 0.57789. Rounding permits 0.57503 to 0.58077. The printed probability lies outside this range.

## Deterministic Forensic Verification

I paired each score with its follow-up on the same row. There are no ties. In the tutoring group 70.7% improved, compared with 51.1% of controls. Within groups the paired t statistics are 6.479 and 0.405 versus 2.91 and 0.21 in Tables 3 and 4. The independent comparison of gains gives 4.135 versus 3.30 in Table 5. The two-sided probability from the workbook is about 0.000044. The computed statistics and counts are returned in the replay output.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The pretest and posttest sample deviations are 0.799 and 0.670 for tutoring and 0.793 and 0.788 for controls. Table 1 gives 1.31, 1.28, 1.26 and 1.32 respectively. Changing the variance denominator by one cannot explain this. The mean gain divided by the standard deviation of individual gains is about 0.47. Standardizing the difference of gains by the pooled spread of gains instead gives about 0.43. These two estimands should be distinguished when interpreting the reported g of 0.48.

## Falsification Checks & Alternative Explanations

The raw data and the table agree on all four overall means, the two group sizes and both control counts. The grade totals cannot both be accurate even if the deposit reflects a different data version. Both independent and paired comparisons of the tutored scores give a t statistic above six. The gain ANOVA probability is about 0.58 for the printed statistic, still above the decision threshold.

## Limitations & Scope of Verdict

The workbook lacks a grade field. I did not assign grades from row order. The across-grade tests below check the paper’s own F statistics against their probabilities. They do not reproduce the grade models. Student-level tests also cannot measure dependence within tutoring pairs or classrooms without additional identifiers.

The reported prevalence of improvement is overstated relative to the workbook. The overall mean advantage remains positive and significant. Grade-specific benefits remain unverified.
