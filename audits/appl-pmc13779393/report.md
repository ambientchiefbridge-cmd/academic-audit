# Audit Report: Higher and Lower Intensity Outreach to Increase Enrollment in a Medicaid Food Is Medicine Program: A Randomized Controlled Trial.

- Work ID: `appl-pmc13779393`
- Track: `applied-econ`
- DOI: `10.1007/s11606-026-10558-5`
- PMCID: `PMC13779393`
- Journal: Journal of general internal medicine

## Target Work & Canonical Source Anchors

The audited article is a three-arm randomized controlled trial of letter-only and letter-plus-telephone outreach against usual care for enrollment in a Medicaid food-is-medicine program (Flexible Services, Flex) at one accountable care organization. The paper was published in 2026 in the Journal of General Internal Medicine. The canonical source is the cached JATS XML record `pmc_pmc13779393`, with the cached registry record NCT05972421 used for the outcome comparison below. The Supplement (eMethods and eTable) was not retrieved.

The trial randomized 255 participants, 85 per arm, which matches the registry's estimated enrollment of 255. Table 1 reports characteristics for each arm, and Table 2 reports the marginal-effect estimates from a logistic regression.

## Audited Claims & Verbatim Quotes

Seven passages carrying checked numbers were compared with Table 1 and with each other:

- Key Results: "131 (51%) were female" among 255 randomized participants.
- Results: "130 (51%) were female" for the same population.
- Table 1, Female row: 44 (52), 39 (46) and 47 (55) across the three arms of 85.
- Table 1, race block: "Two or more 5 (6) 6 (7) 4 (5) White 32 (38) 28 (33) 35 (41) Declined/unknown/missing 4 (5) 12 (14) 12", under a header of n = 85 for each arm.
- Results: "78% (66/85)" enrolled in the higher-intensity arm, "39% (33/85)" in the lower-intensity arm and "6% (5/85)" in usual care; receipt of services "75% (64/85)", "36% (31/85)" and "4% (3/85)".
- Results, process measures: "68/85 (80%)", "29/85 (34%)", "35 (41%)" and "33 (39%)" for the higher- and lower-intensity contacts.
- Results, program selection: "44 (42%)", "44 (42%)", "15 (14%)" and "one (1%)" of "the 104 participants who enrolled".

## Deterministic Forensic Verification

Rows run and dispositions:

1. Table 1 categorical rows: 24 rows across three arms (72 cells) were checked as count divided by 85, rounded half-up to whole percent. All 72 cells reproduce. Sealed as chk-2 (REPRODUCED_CLEAN).
2. Female row: the three arm counts sum to 130, while the Key Results print 131. The Results text prints 130. Sealed as chk-1 (CONTINGENCY_MARGIN_IMPOSSIBILITY), severity tier 3.
3. Race block: the arm sums are 85 (higher intensity), 95 (lower intensity) and 91 (usual care). Each arm has 85 participants. The paper does not state that the categories are mutually exclusive, so the two sums above 85 are not a finding and are listed as unsealed. The percentage in each race cell reproduces from its own count and is included in chk-2.
4. Ethnicity block: each arm sums to 85 with the declined, Hispanic, non-Hispanic and unknown rows. This block is a partition in the printed table and its percentages reproduce; it is included in chk-2.
5. Enrollment and receipt in the Results text: six count-and-percentage pairs, all reproduce. Sealed as chk-3 (REPRODUCED_CLEAN).
6. Process measures: four count-and-percentage pairs against 85 reproduce. Sealed as chk-4 (REPRODUCED_CLEAN).
7. Program selection: three counts against 104 reproduce. The fourth category is printed as the word "one" and cannot be bound. Sealed as chk-5 (REPRODUCED_CLEAN).
8. Unadjusted differences in Table 2: 66 minus 5 gives 61 of 85, or 71.8 percent; 33 minus 5 gives 28 of 85, or 32.9 percent; 66 minus 33 gives 33 of 85, or 38.8 percent. The secondary outcome counts (64, 3, 31) give the same three differences. These reproduce by hand. No check type tests a difference of two proportions, so they are not sealed.
9. Arithmetic in the text: 370 selected minus 115 excluded gives 255 randomized; 15 plus 4 months of 60 gives 255; 66 enrolled plus one declined and one ineligible gives 68 contacted; 27 enrolled plus six referred by the care team gives 33; 44 plus 44 plus 15 plus one gives 104. The pooled arm mean age, from means of 34, 34 and 31 with equal arms, is 33. These are count-only or by-hand checks and are not counted as substantive.

Sealed checks: one CONTINGENCY_MARGIN_IMPOSSIBILITY (chk-1, FINDING_CONFIRMED) and four REPRODUCED_CLEAN checks (chk-2 to chk-5).

Discrepancies seen but not sealed, with reasons:

- Race block sums. In Table 1 the race counts sum to 95 in the lower-intensity arm and 91 in the usual-care arm, against a printed n of 85 in each. The paper does not state that the race categories are mutually exclusive, and the "Two or more" and "Declined/unknown/missing" rows are not such a statement. The block is therefore not a partition, and a sum above n is not a finding.
- Adjusted confidence intervals for the secondary outcome. The adjusted point estimates are identical for the primary and secondary outcomes (71.9, 32.9 and 39.0 percent), but the intervals differ: 61.8 to 81.9 against 62.0 to 81.7 for higher versus usual care; 21.6 to 44.2 against 22.0 to 43.7 for lower versus usual care; and 25.6 to 52.4 against 25.4 to 52.6 for higher versus lower intensity. These are logistic marginal-effect estimates whose standard errors depend on a delta-method calculation that is not printed, so they cannot be recomputed from the printed data.
- Adjusted estimates and p-values in Table 2. The printed intervals are symmetric about the estimates, and each p-value below 0.001 is consistent with its interval. The adjusted estimates themselves depend on covariates and month effects that are not printed.
- Study dates. The Design paragraph states that the trial ran "between August 2023 and May 2024". The Methods state "from August 2023 to December 2023", and the Results describe a 5-month study period, which matches the Methods. No check tests dates.
- Power statement. The Methods state that the study "was powered a priori to > 80%" to detect "a 20% relative improvement" with a sample size of 250 and 30 percent control enrollment. Under a two-sided two-proportion test at alpha 0.05, a 20 percent relative improvement (30 to 36 percent) requires about 963 participants per group for 80 percent power, and a 20 percentage-point improvement (30 to 50 percent) requires about 93 per group. At 83 participants per arm, the power is about 0.13 for the first reading and about 0.75 for the second. The test and the reading of "relative" are not stated, so the claim is not deterministic and is not sealed.
- Registry outcomes. The cached registry record lists four primary outcomes (referral to Flex, enrollment, enrollment by vendor and utilization, each at 3 months) and six secondary outcomes (preventable emergency visits, avoidable inpatient admissions, outpatient no-show rate, BMI, HbA1c and blood pressure). The article reports enrollment and receipt of services as primary and secondary outcomes at up to 5 months, and does not report referral, vendor breakdown or the clinical secondary outcomes. The registry record is the current version; no first public version was available to establish when the outcomes changed, so the comparison is reported by hand and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, if the Key Results figure of 131 female participants were correct, one participant would be missing from the three arm counts in Table 1 and the Results text would be wrong by the same amount. If the arm counts are correct, the Key Results sentence is off by one. The printed percentage of 51 percent is the same for 130 or 131 of 255, so the percentage cannot resolve the difference. Neither value enters any outcome estimate, so the conclusions are unaffected.

For chk-3 to chk-5, the denominator of 85 is the only one that reproduces every printed percentage. For example, 66 divided by 84 gives 78.6 percent, which would print as 79 rather than 78. The enrollment count of 66 is therefore consistent with an arm size of 85 and not with a smaller analytic denominator.

For the adjusted estimates, the sensitivity to the model is not measurable from the printed data. The printed counts behind the unadjusted differences reproduce them exactly, so those rows do not depend on rounding of the percentages.

## Falsification Checks & Alternative Explanations

For chk-1, the alternative that Table 1 omits a participant with missing sex was tested against the table footnotes, which describe only obesity and diagnosis definitions, and against the Results text, which also prints 130. No missing-data category for sex is printed. The alternative that the Key Results were updated after the table was produced is not tested by the printed material.

For chk-2, the race rows were checked only for percentages against 85, with no totals, because the paper does not state that the categories are mutually exclusive.

For chk-3 to chk-5, the alternative of a different denominator was tested as described above. The methods statement that outcomes were summarized by arm is the basis for the arm-level denominators.

For the registry comparison, the alternative that the outcomes were changed with a documented amendment was not tested, because no amendment history is cached.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the main text, Tables 1 and 2, the Key Results and the Results text. The Supplement, including the eMethods and the eTable of program selection by arm, was not retrieved. Adjusted estimates were not recomputed because the covariates and model specification are not printed. The registry comparison is by hand and rests on the current registry version only. The single sealed count discrepancy, 131 against 130 female participants, is a one-participant difference and does not change any outcome.
