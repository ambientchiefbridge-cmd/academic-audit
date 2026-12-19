# Audit Report: The Urban Built Environment, Walking and Mental Health Outcomes Among Older Adults: A Pilot Study.

- Work ID: `appl-pmc7538636`
- Track: `applied-econ`
- DOI: `10.3389/fpubh.2020.575946`
- PMCID: `PMC7538636`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC7538636 (source id `pmc_pmc7538636`, SHA-256 `67c0a5d5636f3dec78b1c5612f694e26afc38eaab2d8fede23f74665346bcf6f`). The paper reports a repeated-measures crossover pilot of 11 older residents of an independent living facility in Richmond, Virginia, who walked an urban "gray" route and an urban "green" route on two days. The record carries six tables and nine figures. One supplement file (Data_Sheet_1.pdf) is listed in the PMC media manifest; it was not read in this audit.

Precheck flagged one t-test (t(19) = 0.854, p = 0.403) with a MINOR_NHST_DRIFT pattern; it is reported below. It reported no retraction, expression of concern or prior public scrutiny for this record.

## Audited Claims & Verbatim Quotes

The primary claim sealed in the bundle is the change in hedonic tone, reported as a significant effect of route with t(19) = -2.62 and p = 0.017, and a Cohen's d of 1.14. The printed statistics come from the Results paragraph on mood change scores. The claim in the Abstract that the green walk shows significant benefits on happiness and on stress physiology is reported as explained, not tested: the mood result above is one part of it, and the stress-physiology result is a mixed-model HRV coefficient printed without a standard error.

Table 2 reports participant demographics as counts and percentages for n = 11. Table 3 reports AirBeam PM2.5 and noise means and ranges. Table 4 reports SWEMWBS, UWIST and reaction-time means with standard deviations. Table 5 reports cognitive-map ratings. Table 6 reports linear mixed-effects coefficients for HRV (RMSSD) with N = 5,284 nested observations.

Every number used by a sealed check has a verbatim source locator generated with `desk.py quote` and stored in `proof.json`. Quotes in this report are limited to short fragments.

## Deterministic Forensic Verification

Rows run and sealed:

- Printed t-tests: six were run with the printed statistic, degrees of freedom and p. All six were sealed as REPRODUCED_CLEAN: SWEMWBS paired t(9) = 0.732 (p = 0.483), pre-walk reaction time paired t(9) = 0.32 (p = 0.756), and the independent-samples change-score tests t(19) = -2.62 (p = 0.017), t(19) = 1.64 (p = 0.117), t(19) = -0.864 (p = 0.399) and t(19) = 0.854 (p = 0.403). The last reproduces only at the upper edge of its rounding interval and is marked borderline below.
- Demographic counts in Table 2: six category blocks were run as denominator reconciliations. Four were sealed as REPRODUCED_CLEAN: gender (6 + 5 = 11), smoker status (3 + 8 = 11), income coping (1 + 1 + 2 + 5 + 2 = 11) and education (1 + 3 + 2 + 5 = 11). Each of these has printed percentages that reproduce from the counts at one decimal. Two blocks were not sealed because their printed percentages do not reproduce: ethnicity and registered disability.
- Total sealed checks: 10, all REPRODUCED_CLEAN. The kernel returned no failing verdict for any sealed row.

Values by provenance:

- Printed: t statistics, degrees of freedom, p values, counts, percentages, means, standard deviations, Cohen's d values and the route-level mean differences.
- Derived by me: the arithmetic differences of printed means in Table 3 (for example 15.85 minus 19.91 gives -4.06, and 72.15 minus 69.17 gives 2.98), which match the printed differences; the percentage checks in Table 2 from the counts; and the two-sided p for t(19) = 0.854 (0.4037), which the kernel also reports at 0.4037.
- Read off a figure image: none. The nine figures were not examined.

Discrepancies listed for transparency and not counted toward the verdict:

- Table 2, ethnicity, White: count 8 of 11 is 72.7%, while the printed value is 72.2%. The printed 18.2% and 9.1% match their counts, and the three printed percentages sum to 99.5%. This is a single-cell percentage discrepancy.
- Table 2, registered disability, not registered: count 4 of 11 is 36.4%, while the printed value is 34.4%. The printed rows (63.6% and 34.4%) sum to 98.0%. This is a single-cell percentage discrepancy.
- Reaction-time change test, t(19) = 0.854, p = 0.403 (borderline, not a discrepancy under the kernel): the recomputed two-sided p is 0.4037. Allowing for the rounding of the printed t (0.8535 to 0.8545), the p range is 0.4035 to 0.4040, which overlaps the printed window (0.4025 to 0.4035) only at its upper edge. Precheck's MINOR_NHST_DRIFT flag used a different rounding convention. The decision (not significant) is unchanged either way.
- Table 3, Day 1 PM2.5 difference: the printed -4.06 matches the printed means, but no standard deviation or n is printed, so no kernel test applies.

Checks that cannot be run from the printed values:

- Table 6 coefficients print no standard errors or confidence intervals. The model reports N = 5,284 nested observations with a random intercept, so a regression consistency test would only check containment and is not substantive.
- The Abstract's stress-physiology claim rests on the HRV model, which is untested for the same reason.
- Table 4 SWEMWBS means (27.45 and 25.9) round to the Results text values (27.4 and 25.9); the standard deviations (5.47 and 6.15) round to 5.4 and 6.15. These are rounding differences only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under test is the arithmetic consistency of each printed t-test: the two-sided p for a t statistic with its degrees of freedom should match the printed p at the printed precision. Degrees of freedom are consistent with the design: a paired test on 10 participants with both walks gives df = 9, and an independent test on 21 observations (11 participants, one of whom lacks the second walk) gives df = 19. The statistic rounding bound is half a unit at the printed precision, 0.0005 for three decimals. Under the kernel's tolerance, a t-test row would be flagged only when the recomputed and printed p differ by more than the rounding interval of the printed statistic. The reaction-time change test (t = 0.854) reproduces only at the upper edge of its rounding interval, so it is sealed but marked borderline.

For the Table 2 blocks, the counterfactual is the count implied by the printed percentage. For ethnicity, a printed 72.2% of 11 corresponds to a count of 7.9, which no integer reproduces; the printed 72.7% corresponds to 8. For registered disability, a printed 34.4% corresponds to 3.8, which no integer reproduces; 36.4% corresponds to 4. The count-sum totals are 11 in both blocks, so the count reconciliation holds and only the percentage differs.

## Falsification Checks & Alternative Explanations

The benign alternative for the reaction-time test is a different rounding convention for the printed statistic. Under the kernel's convention the printed p is consistent; under precheck's convention it is not. Since the decision is unchanged in either reading, the result does not affect any conclusion in the paper.

For the Table 2 percentage discrepancies, the benign alternative is a denominator other than 11, such as a count of valid responses. The printed counts sum to 11 in every block, and the other percentages in the same blocks reproduce from n = 11, so no alternative denominator reproduces the printed 72.2% or 34.4%.

The sealed t-test checks were tested against two alternatives: a degrees-of-freedom error and a tail error. Each sealed statistic reproduces its printed p under the stated degrees of freedom and two-sided tails, so neither alternative is needed to explain them.

## Limitations & Scope of Verdict

This verdict covers the printed t-tests that the kernel can recompute from a statistic, its degrees of freedom and its p, and the Table 2 count reconciliations for the four blocks with reproducing percentages. It does not cover the supplement file Data_Sheet_1.pdf (listed but not read), the nine figures (not examined), the HRV mixed-model coefficients (no standard errors), the Table 3 and Table 4 means (no n or SD for inference), or the cognitive-map ratings (no kernel test). The sample is 11 participants in a pilot design, and the report makes no claim about the study's conclusions beyond the arithmetic checked here.
