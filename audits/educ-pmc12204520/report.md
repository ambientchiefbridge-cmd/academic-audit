# Audit Report: The development of numerical mapping in preschool children

- Work ID: `educ-pmc12204520`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0325209`
- PMCID: `PMC12204520`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12204520 (`pmc_pmc12204520`, `jats_xml`, SHA-256 `9857b37bf01b5039a4598b87d5fc12530f51830e564a8fc5d56f2e80f18f073c`, retrieved 2026-12-14T08:27:07Z). The paper reports two experiments in which children aged 2 to 4 years, recruited from preschools in China, were tested with six mapping tasks (digit to number word, array to number word, digit to array, and their inverses) on numbers 1 to 6. Experiment 1 tested 122 children (40 two-year-olds, 45 three-year-olds, 37 four-year-olds) without a counting reminder. Experiment 2 tested 93 children aged 3 and 4 years (49 and 44) with a counting reminder. Each mapping path is scored out of 12 trials, with six trials per number-size range. The audit uses only the printed values in Tables 1 to 7 and the printed body-text statistics. No value was read from a figure image, and the one supplement reference that the precheck reported was not retrieved.

## Audited Claims & Verbatim Quotes

Three kinds of printed claim were tested. First, the age-specific means in Table 2 (group sizes 40, 45 and 37 from the Experiment 1 participant description) are stated to collapse into the all-children means in Table 3. The Table 3 caption reads "Wilcoxon test of the mapping directions after collapsing number size and age," and the Table 2 row for digit to number word reads "DN-ND 2 3.15 3.20 -0.052 0.958 3 6.00 6.24 -0.920 0.357 4 11.08 11.19 -1.300 0.194." Second, the printed Z and p values in Tables 1, 4 and 6 and in the body text are tested against their stated two-sided normal-approximation p. Third, the Kruskal-Wallis statistics in the age comparison are tested against their printed p values. The body text reads "H = 78.032, p < 0.001" for path 2, and Table 1 prints "-2.020 * 0.043" for the DA-AD comparison (path 3) at age 2 with small numbers, the only starred value in that table.

## Deterministic Forensic Verification

Eleven checks were registered and all eleven reproduce within printed precision.

Six checks (chk-1 to chk-6) test the n-weighted mean of the three age-specific means in Table 2 against the printed all-children mean in Table 3, for each of the six directional columns. The weights 40, 45 and 37 are printed. The n-weighted means are derived as 6.6062 (digit to number word, first direction), 6.7445 (second direction), 6.0837 (array to number word, first direction), 5.7604 (second direction), 4.6046 (array to digit, first direction) and 4.5178 (second direction). The gaps to the printed totals are 0.0038, 0.0055, 0.0037, 0.0004, 0.0054 and 0.0022. Each Table 2 mean carries a half-unit of 0.005, so the weighted mean carries at most 0.005 and the kernel tolerance is 0.01. All six gaps fall inside that tolerance. These six checks share the same Table 2 inputs and are not independent of one another.

Four checks (chk-7 to chk-10) recompute the two-sided p from a printed Z under the normal approximation. The printed Z of -2.020 gives a derived p of 0.04338 against the printed 0.043. The printed Z of 2.783 gives 0.00539 against 0.005. The printed Z of 1.288 gives 0.19775 against 0.198. The printed Z of 1.820 gives 0.06876 against 0.069. The largest absolute gap is 0.00039, inside the half-unit of 0.0005 at three decimals. The degrees of freedom are not needed for a Z test.

One check (chk-11) recomputes the Kruskal-Wallis p for H = 78.032. The degrees of freedom of 2 are derived from three age groups (k minus 1). The derived p is about 1.1 x 10^-17, which is consistent with the printed p < 0.001.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that is tested is arithmetic. The all-children mean in Table 3 equals the average of the three age-specific Table 2 means weighted by group size (40, 45 and 37, total 122). A printed total would be flagged only if it differed from that weighted average by more than two half-units at two decimals, which is 0.01. The largest observed gap is 0.0055, so no printed total crosses the threshold. The second digit-to-number-word total (6.75) sits near the edge of that bound: the weighted mean is 6.7445, a gap of 0.0055 that is still inside the 0.01 threshold.

For the p-value checks the flag threshold is the kernel half-unit at three decimals, 0.0005. The largest gap is 0.00039, from the chk-8 Z of 2.783, so no printed p is flagged. Under the stated normal approximation, no change to the printed p value would be needed to reproduce the printed Z values.

Derived consistency, not counted as checks: the Table 1 small-number and large-number values add to the Table 2 values in 15 of 18 printed cells at two decimals. The three remaining cells (array to number word at age 2 and age 3, second direction, and array to digit at age 2, second direction) differ by 0.01, and each difference lies inside the rounding interval implied by the printed inputs.

Discrepancies seen but not counted, as they are p mismatches that do not change any significance decision or are reporting conventions:

- Five pairwise p values are printed above 1.0 (1.257, 1.440, 1.113, 1.374 and 2.607). Each is three times the two-sided p recomputed from the printed Z (1.2556, 1.4387, 1.1140, 1.3743 and 2.6068 respectively), which is consistent with the stated Bonferroni multiplication by three. The adjusted values are not capped at 1.0.
- Three further printed Bonferroni-adjusted p values differ from three times the recomputed p by 0.0008 to 0.0015: 0.147 against 0.1455 (Experiment 1, age 4, digit to number word versus digit to array, small numbers), 0.114 against 0.1151 (Experiment 2, age 3, small numbers), and 0.108 against 0.1072 (Experiment 2, age 4, small numbers). None of these comparisons is significant after correction.
- The Results text describes age-3 performance on path 2 and path 3 for large numbers in Experiment 1 as "below the chance level." Table 4 prints Z = 1.347 (p = 0.178) for path 2 and Z = -0.215 (p = 0.830) for path 3. Neither result is significant, and the path 2 sign is positive. The Experiment 2 results section describes the same Experiment 1 values as "at chance level." The printed test values support neither description as a below-chance finding.

## Falsification Checks & Alternative Explanations

The first alternative is that Table 3 uses a different sample than Table 2. The printed totals reproduce exactly as the n-weighted average of the printed Table 2 means with n = 40, 45 and 37, so the printed values are consistent with one shared sample. The paper does not state the denominator of Table 3 in words, so this rests on the arithmetic alone.

The second alternative is that the printed p values come from an exact Wilcoxon test rather than the normal approximation. The printed Z values and p values agree under the normal approximation, which is what the check tests. An exact p could differ, particularly with ties and zero differences, and was not computed because the child-level scores are not in the source.

The third alternative is a different Bonferroni convention. The three-times multiplication reproduces the pairwise p values above 1.0 within 0.0015, and the paper states that convention in its Results section. An alternative convention, such as a cap at 1.0, would change the printed value only for the five values above 1.0, and none of those comparisons is significant.

The fourth alternative is that the below-chance wording reflects a one-sided reading of the printed Z values. For path 2 at age 3 with large numbers the printed Z is positive (1.347), which is the direction of above-chance performance, so a lower-tail reading does not support the wording.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the eleven checks above, all of which reproduce within printed precision. Child-level scores are not in the source, so the paper's own Wilcoxon tests on individual differences cannot be recomputed; only the printed Z and p values and the printed means were checked. Figure values (Figures 2 to 4) were not read, and no supplement was retrieved.

The verdict makes no statement about the study's design, sampling, the interpretation of the developmental order, or the comparison with earlier studies. The discrepancies listed above are reported as observations and are not findings. The audit does not assess whether the Experiment 2 counting reminder was implemented as described, and it does not evaluate the sample composition beyond the printed counts.
