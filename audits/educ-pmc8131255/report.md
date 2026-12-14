# Audit Report: Application of Artificial Intelligence powered digital writing assistant in higher education: randomized controlled trial

- Work ID: `educ-pmc8131255`
- Track: `education-policy`
- DOI: `10.1016/j.heliyon.2021.e07014`
- PMCID: `PMC8131255`
- Journal: Heliyon

## Target Work & Canonical Source Anchors

The target is a 2021 randomized controlled trial in Heliyon. The Methods state that 180 students were assessed and 120 met the eligibility criteria. The canonical source is the JATS XML record `pmc_pmc8131255`, retrieved from NCBI efetch and recorded with SHA-256 `ab30db2324236e68290d97c9bb5943ffcda5258e5efe22ecf0463306e1c75e27` in `source_snapshot.json`. The record contains three tables and one figure. Precheck reported no supplement files.

The trial compares an AI-equipped writing course with a non-equipped AI (NEAI) group. The analysis plan states an intention-to-treat approach, last observation carried forward for missing data, an independent t-test for baseline equivalence, and ANCOVA at post-intervention. Table 1 reports baseline characteristics for the total sample.

## Audited Claims & Verbatim Quotes

The Methods sentence states: "Of these, 120 (53 females, 67 males) met all eligibility criteria." The Results give arm-level counts: "The AI included 52% women ( n = 31) and 48% men ( n = 29)" and "The NEAI included 46.7% females ( n = 28) and 53.3% males ( n = 32)."

The Table 1 Gender row, as printed, reads "Women 59 (48)" and "Man 61 (52)", under the heading "Item (N = 120)". The Field row reads "Humanity 29 (24.2)", "Technology 42 (35.0)", and "Health 49 (40.8)". The Continuous variables block prints six independent t-tests at t(118) with two-decimal or three-decimal p-values.

The counted claims are the Table 1 Field row and four of the six baseline t-tests. The Gender row was examined and is described below as an uncounted reporting inconsistency.

## Deterministic Forensic Verification

Printed values are the Table 1 counts, percentages, t-statistics, and p-values, and the arm-level counts in the Results text. Derived values are the exact percentages (100k/N) and the exact two-tailed p-values.

The Field row reproduces: 29/120 = 24.17% (printed 24.2), 42/120 = 35.00% (printed 35.0), and 49/120 = 40.83% (printed 40.8), and the counts sum to 120. The `contingency` kernel check returned REPRODUCED_CLEAN.

Four baseline t-tests (df = 118, two-tailed) reproduce at their printed precision: Age (t = 0.63, exact p = 0.530, printed .53), DRAE (t = -1.63, exact p = 0.106, printed .11), Self-efficacy (t = -1.95, exact p = 0.0535, printed .054), and Negative emotion (t = 0.99, exact p = 0.324, printed .32). The `nhst` kernel returned REPRODUCED_CLEAN for each. Two further rows were recomputed but not entered: Engagement (t = 0.12 gives p = 0.905, printed .91) and Positive emotion (t = -0.39 gives p = 0.697, printed .69). Both fall inside the range implied by rounding the printed t to two decimals (p from 0.901 to 0.909 and from 0.694 to 0.701), so neither is a discrepancy. The Field chi-square of 5.15 with 2 degrees of freedom gives p = 0.0762, matching the printed .076.

Uncounted reporting inconsistency in the Gender row. At N = 120, the printed counts give 59/120 = 49.17% and 61/120 = 50.83%, not the printed 48 and 52. The Methods counts (53 and 67) give 44.17% and 55.83%. The arm-level counts in the Results, 31 + 28 = 59 women and 29 + 32 = 61 men, agree with the Table 1 counts, so the counts are corroborated by two independent places in the paper and the printed percentages and the Methods sentence are the cells out of line. The printed 52 and 48 also appear in the Results as the AI-arm percentages (31/60 = 51.67%, 29/60 = 48.33%), which suggests the Table 1 percentages were carried over from the arm-level figures in reversed order. That is a transcription-type error, not an arithmetic impossibility in the data, so it is not counted as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for the counted checks is how far a printed value would have to move to flag. Under the kernel tolerance of two half-units, a one-decimal percentage flags when the derived and printed values differ by more than 0.10 point. The Field percentages differ from the derived values by 0.03, 0.00, and 0.03 point. For the t-tests, the printed p-values sit inside the intervals implied by the printed t-statistics, so none is near the threshold.

For the Gender row, percentages of 48 and 52 would hold at N = 120 only with counts of 58 and 62 (48.33% and 51.67%). Since the arm-level counts sum to 59 and 61, the inconsistency is located in the printed percentages and in the Methods sentence rather than in the counts. The gender chi-square (.04, p = .85) could not be recomputed from the table, because the arm split is given only in the Results text; with that split (31 and 28 women of 60 each) the uncorrected chi-square is 0.30 (p = 0.58) and the Yates-corrected value is 0.13 (p = 0.71), neither of which matches the printed .04 and .85, but the paper does not state which correction or test was used, so this is not counted.

No value in this report was read off a figure image. Figure 1 is a CONSORT-style flow diagram and was not used for any number. The diagram in this bundle is schematic.

## Falsification Checks & Alternative Explanations

The falsification field for the Field-row check is the Methods sentence stating that 120 participants met eligibility, which fixes the denominator. The field for the t-test checks is the Methods quote on the baseline equivalence test, which confirms that the t-tests are independent two-group tests on the full sample of 120, giving 118 degrees of freedom. For the Field row, the alternative of a denominator other than 120 was not needed, because the printed counts sum to 120 and reproduce every percentage.

For the Gender row, the alternatives considered were a different denominator, an undisclosed exclusion, and a transcription error. No denominator from 100 to 399 reproduces both printed count and percentage pairs. The arm-level counts in the Results confirm a total of 59 women and 61 men among 120 participants, which rules out an exclusion. The remaining explanation, carry-over of the AI-arm percentages into the total row and a separate error in the Methods sentence, is a reporting inconsistency that the paper's own numbers contradict, so it was left out of the checks.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers five checks: the Table 1 Field row and four baseline t-tests. It does not state that the trial's ANCOVA results or the Table 3 means and standard deviations are correct. Table 3 does not print group sizes beside the means, so those values were not recomputed. The Gender row inconsistency is reported above and is not part of the verdict. The supplement was not opened, and precheck reported none.
