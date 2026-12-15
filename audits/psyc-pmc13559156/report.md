# Audit Report: Digital Aids for Social Media in Adults With Traumatic Brain Injury: Longitudinal Evaluation Study.

- Work ID: `psyc-pmc13559156`
- Track: `psych-behavior`
- DOI: `10.2196/83639`
- PMCID: `PMC13559156`
- Journal: JMIR rehabilitation and assistive technologies

## Target Work & Canonical Source Anchors

- `pmc_pmc13559156` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13559156&retmode=xml` (SHA-256: `4b17e49295c284cfa9d645463a6791ad4bd37cbafa0ad543c1a8a236620d3fdd`)

The target is a longitudinal in-the-wild evaluation of five social media accessibility aids for adults with traumatic brain injury. The JATS metadata gives a received date of 2025-09-11, an accepted date of 2026-07-13, and a published date of 2026-08-26. The text states that 39 users with TBI took part over 4 to 7 weeks and that all 39 completed all five evaluation phases. The article contains two tables and five figures. Table 1 is a qualitative overview of data collection methods and contains no counts. Table 2 lists four paired-samples test results for pre-post perceptions of emotional support, social connection, self-esteem, and life satisfaction. This audit recomputes Table 2 and checks the sample size stated in the text. No value in this report was read off a figure image. The precheck counted two supplement files; their contents were not used.

## Audited Claims & Verbatim Quotes

The Methods state the analysis: "1-tailed paired-samples t tests with Bonferroni correction showed a statistically significant increase in participant ratings of satisfaction with life" (quoted by the extraction tool, which inserts spaces around inline tags).

The Table 2 caption states: "A statistically significant increase was only found in perceptions of life satisfaction."

The sample size statement reads: "A total of 39 users with TBI engaged in this study over the course of 4 to 7 weeks."

The life satisfaction row of Table 2, as extracted, reads: "Life satisfaction 3.449 (0.94) 3.705 (0.88) -2.666 (38) .02 -∞ to -0.094 -0.278". The other three rows were read from the same table (Emotional support: t -0.851, df 38, corrected P .80; Social connection: t -0.406, df 38, corrected P >.99; Self-esteem: t -1.441, df 38, corrected P .32).

Values in this section are printed. The number 39 is printed in the text. The number 38 is printed as the t-test degrees of freedom. The sign convention for t is not stated in the paper and is discussed below.

## Deterministic Forensic Verification

Four `nhst` checks were run, one per outcome in Table 2. Each recomputes a one-tailed p from the printed t statistic and df = 38 using the Student t survival function. The printed corrected p is the Bonferroni value, so each recomputed uncorrected p was multiplied by 4, the number of outcomes in the table, and capped at 1. The `nhst` kernel compares uncorrected p values, so each kernel input is the printed corrected p divided by 4 (derived, not printed). For the social connection row, the printed ">.99" gives a lower bound of 0.99 / 4 = 0.2475 and the check uses the inequality operator.

| Outcome | Printed t (df 38) | One-tailed p (computed) | Times 4, capped (computed) | Printed corrected p | Kernel input (derived) |
|---|---|---|---|---|---|
| Emotional support | -0.851 | 0.200050 | 0.800200 | .80 | 0.20 |
| Social connection | -0.406 | 0.343510 | 1.000000 (1.374 before cap) | >.99 | >= 0.2475 |
| Self-esteem | -1.441 | 0.078887 | 0.315549 | .32 | 0.08 |
| Life satisfaction | -2.666 | 0.005605 | 0.022420 | .02 | 0.005 |

Each printed corrected p is reproduced at two decimals. Allowing the printed t values to move by their rounding half-unit of 0.0005 changes the times-4 values only within these ranges: emotional support 0.799652 to 0.800749, self-esteem 0.315269 to 0.315830, and life satisfaction 0.022393 to 0.022448. Each range stays inside the printed rounding interval.

Degrees of freedom: a paired test on 39 participants has 38 degrees of freedom, which matches the printed df and the sample size in the text. The kernel's df conservation check passed on this basis.

Cohen d (derived, not a kernel check). The paper does not state the denominator for Cohen d. Under the average of the pre and post SDs, the printed values for emotional support (-0.091), social connection (-0.055), and self-esteem (-0.153) fall within the bounds allowed by the rounded means and SDs. Life satisfaction does not: the point value is 0.2813 (bounds 0.2787 to 0.2840), while the printed value 0.278 has an upper rounding bound of 0.2785. This is recorded under discrepancies below and is not counted.

Confidence bound arithmetic (derived, not a kernel check). The one-sided upper 95% bound was recomputed as the mean difference (pre minus post, from the printed means) plus t(0.95, 38) times the implied standard error, where t(0.95, 38) = 1.68595. Results: emotional support 0.07555 (printed 0.075; bounds 0.07448 to 0.07662), social connection 0.16078 (printed 0.162; bounds 0.15737 to 0.16420), self-esteem 0.01700 (printed 0.017; bounds 0.01679 to 0.01721), life satisfaction -0.09411 (printed -0.094; bounds -0.09451 to -0.09371). All four printed bounds fall inside the bounds derived from the rounding of the means and t values. The same arithmetic shows the t values and intervals refer to pre minus post.

GRIM was not applied. The number of items per scale is not disclosed, so the integer-sum constraint cannot be set.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The only assumption that changes the recomputed values is the multiplier applied to the uncorrected p. Holding the printed t values fixed, each printed corrected p constrains the multiplier k to a range (computed). Emotional support requires k between 3.974 and 4.024, so k = 4. Self-esteem requires k between 3.993 and 4.120, so k = 4. Life satisfaction requires k between 2.676 and 4.460, so k = 3 or 4. The social connection value ">.99" is reproduced for any k of 2.882 or more, because the capped value is 1.000. The only integer that satisfies all four rows is 4, the number of outcomes in Table 2.

Two alternative corrections were tested and do not reproduce the printed values. A Holm step-down adjustment (computed) gives 0.0224 for life satisfaction, 0.2367 for self-esteem, and 0.4001 for both emotional support and social connection, against printed values of .02, .32, .80, and >.99. Holm therefore fails on three of four rows.

Without any correction, the one-tailed p for life satisfaction is 0.005605, which rounds to .01, not the printed .02. A two-tailed test with the same Bonferroni factor gives 0.0448 for life satisfaction, which rounds to .04.

What value would reproduce the printed figure: for life satisfaction, a printed .02 corresponds to an uncorrected one-tailed p between 0.00375 and 0.00625. The computed 0.005605 lies inside that range.

## Falsification Checks & Alternative Explanations

The `methods_quote` falsification field is supplied for each check with the Methods sentence on the Bonferroni-corrected one-tailed tests. The four `nhst` checks are the substantive checks. Each one reproduces its printed corrected p under the stated analysis, and the kernel verdict for each is REPRODUCED_CLEAN.

Alternative explanations considered: uncorrected one-tailed p (rejected, rounds to .01); two-tailed Bonferroni (rejected for life satisfaction, gives .04); Holm step-down (rejected, see above). The significance decision is consistent with the text. Only life satisfaction is significant after correction (0.02 below 0.05), and the text says the same.

Discrepancies seen but not counted:

1. Life satisfaction Cohen d is printed as -0.278. Under the average-SD denominator the lowest value the rounding permits is 0.2787, which exceeds the printed upper rounding bound of 0.2785 by 0.0002. That gap is 0.2 of the printed last digit. The denominator is not stated in the paper, and a pooled-SD denominator gives 0.2812. Not counted.
2. The social connection corrected p is printed as ">.99". Bonferroni times 4 gives 1.374, capped at 1.000. Reporting ">.99" for a capped value is a presentation choice and is consistent with the computed value.
3. The paper does not state the number of comparisons for the Bonferroni correction, nor the sign convention for t. Both are inferred from the table (four outcomes, and negative t values with an upper bound that matches pre minus post).

## Limitations & Scope of Verdict

The verdict covers only the Table 2 statistics, the Bonferroni correction stated in the Methods, and the sample size stated in the text. Table 1 has no counts and was not recomputed. Figures were not used for values. The two supplement files counted by the precheck were not examined, and no item-level or raw data were available, so the printed means and SDs were taken as given.

The `nhst` kernel compares uncorrected p values at the stated precision. The corrected values were therefore reproduced through derived inputs (printed corrected value divided by the stated factor of 4). At two decimals the kernel tolerance on the uncorrected scale is plus or minus 0.005, which is wider than the derived interval of about plus or minus 0.00125 for the printed two-decimal values. The checks show consistency with the printed values under the stated analysis. They do not independently confirm the number of comparisons beyond the multiplier analysis above.

REPRODUCED_CLEAN means the printed Table 2 statistics are internally consistent with the stated tests. It makes no statement about the aids themselves, the measurement instruments, the recruitment, or the validity of the design.
