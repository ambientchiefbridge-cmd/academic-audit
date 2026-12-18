# Audit Report: Does Inclusion Help Students: Perspectives from Regular Education and Students with Disabilities

- Work ID: `educ-ej1140208`
- Track: `education-policy`
- Journal: Journal of the American Academy of Special Education Professionals (JAASEP), Summer 2006
- Source: open-access PDF from ERIC (EJ1140208)

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF retrieved from `https://files.eric.ed.gov/fulltext/EJ1140208.pdf` (SHA-256 `a08457ebbc46c4bd1ac8661f85a183a4a2f8a144bce2c1508a657f173208710b`). The paper is an 18-page survey study of high school students in inclusive classrooms. It reports ratings from 98 students with disabilities and 266 regular education students on a 15-item attitudinal survey, with a cumulative rating scored out of 75. The regular education group is split into an aware subgroup (ratings 3 to 5) and an unaware subgroup (ratings 0 to 2) on an item asking about students with disabilities in the class. No retraction, correction, or public scrutiny was surfaced by the precheck.

## Audited Claims & Verbatim Quotes

The audited claims are the awareness distribution in Table 3 (47.0 percent of regular education respondents report no awareness; 76.7 percent report a rating of 2 or lower), the group sizes implied by Table 3 and printed in Table 4 (204 unaware and 62 aware), and the cumulative rating means in Table 4 (26.45 for the unaware group and 43.29 for the aware group). The Results also state the regular education cumulative mean as "The mean Cumulative Attitudinal Rating was 30.38 of the maximum 75" and the students with disabilities mean as 60.2.

## Deterministic Forensic Verification

Three kernel rows were run and three were sealed, all with REPRODUCED_CLEAN verdicts. The rows are chk-01, a denominator conservation check of the Table 3 frequencies (125, 53, 26, 27, 14 and 21) against the printed total of 266, and chk-02 and chk-03, GRIM checks at two decimals on the Table 4 cumulative means for n = 204 and n = 62.

Derived values: the Table 3 counts sum to 266, and 125 + 53 + 26 = 204 and 27 + 14 + 21 = 62, which match the Table 4 group sizes. The printed valid percentages reproduce: 125/266 is 46.99 (printed 47.0), 53/266 is 19.92 (19.9), 26/266 is 9.77 (9.8), 27/266 is 10.15 (10.2), 14/266 is 5.26 (5.3), and 21/266 is 7.89 (7.9). For GRIM, 26.45 times 204 is 5395.8, and 5396/204 = 26.451 rounds to 26.45; 43.29 times 62 is 2683.98, and 2684/62 = 43.290 rounds to 43.29. Both means are feasible for integer sums of item ratings.

The Table 4 cumulative row also implies a Welch t of about 7.2 from the printed means, SDs and group sizes (difference 16.84, standard error 2.33), with p below .001. That is consistent with the printed 0.000, but no kernel check type takes these inputs, so it is recorded as a consistency observation and not as a sealed check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the audited counts feed the group comparison. The printed frequencies are the denominator for the awareness split, and the split sets the two group sizes used for the cumulative means. No counterfactual value changes the verdict, because the audited checks reproduce at the printed values. The values were taken as printed; none was read off a figure image. Figure 3 and Figure 1 were not used as numeric sources.

## Falsification Checks & Alternative Explanations

The Table 4 item rows are scrambled in the PDF extraction. The item means, SDs, and the one-item p-value of .058 cannot be bound to their item labels with confidence, so the item-level claims are recorded as inconclusive rather than verified.

The Results text states that every item had a correlation p-value of less than .001. The extracted right-most column contains a value of 0.003. If that value belongs to an item, it conflicts with the text. The row binding cannot be confirmed from the extraction, so no discrepancy is asserted and the item is recorded as inconclusive. A manual check against the original PDF layout would settle it.

The Table 1 cumulative N is 97, while the text gives 98 students with disabilities and Table 1 histogram text shows N = 98 for one item. This one-case difference is not explained in the paper and may reflect a missing item response.

The Table 2 caption refers to 15 items, but the table prints 16 item rows. The printed cumulative mean is 30.38. The sum of the 16 printed item means is 32.9, and removing any one row leaves a sum between about 29.7 and 32.0, so a sum check against 30.38 cannot identify the item set from this layout.

Table 1 and Table 2 item means are printed to one decimal. Under the substantive GRIM rule, one-decimal values at these sample sizes are not used as checks.

## Limitations & Scope of Verdict

The verdict covers the sealed checks only: the Table 3 denominator reconciliation and the two GRIM checks on the Table 4 cumulative means. It does not cover the item-level p-values, the Spearman correlations, or the Table 1 and Table 2 item means, because the PDF layout does not bind them deterministically. No supplement was located or retrieved. The audit does not evaluate the survey design, the sampling, the instrument, or the policy conclusions. The verdict is REPRODUCED_CLEAN for the audited checks only, and the inconclusive rows listed above remain open for manual verification against the original PDF.
