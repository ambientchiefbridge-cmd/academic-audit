# Audit Report: Association of virtual nursing implementation with documentation completeness and interruptions in emergency departments.

- Work ID: `appl-pmc13778328`
- Track: `applied-econ`
- DOI: `10.1093/jamia/ocag145`
- PMCID: `PMC13778328`
- Journal: Journal of the American Medical Informatics Association : JAMIA

## Target Work & Canonical Source Anchors

- `pmc_pmc13778328` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13778328&retmode=xml` (SHA-256: `08e060fb87e6b054cdb2e75a40c33d32ff16a81ecde44bf4c148d13b41ae9458`)

The target is a JAMIA Research and Applications paper (2026) reporting a non-randomised retrospective cohort of adult emergency department admissions at two hospitals in one health system, August 2022 to December 2023. Admission assessments were either conducted in person or by a virtual nurse (VN). Table 1 prints counts, percentages, means, SDs and medians for Hospital A (N = 3000: 2374 in-person, 626 VN), Hospital B (N = 12 783: 10 000 in-person, 2783 VN) and the overall cohort (N = 15 783: 12 374 in-person, 3409 VN). Table 2 prints generalized linear model estimates for assessment duration, tasks completed and interruptions by hospital. The supplementary Table S1 is cited but was not retrieved. No trial registration is listed. The precheck found two tables and one figure. Figure 1 is an image and was not audited. No value in this report was read off a figure.

## Audited Claims & Verbatim Quotes

The Methods state: "Categorical variables were summarized with the use of frequencies and percentages." They also state: "Continuous variables, except assessment duration, were presented as means with the SDs." Table 1 prints, for example, "Age (years), mean ± SD 66.9 ± 17.6 65.5 ± 17.3 68.3 ± 17.1 68.1 ± 16.6 68.0 ± 17.2 67.7 ± 16.8" and the sex row "Female 1287 (54%) 338 (54%) 4923 (49%) 1465 (53%) 6210 (50%) 1803 (53%)".

Two families of internal-consistency claims were tested. The first is that category counts within a partition sum to the printed column total, with printed percentages reproducing. The second is that each overall mean equals the n-weighted mean of the two hospital-level means at printed precision. The abstract's statement of an overall assessment-duration difference of 3.16 minutes, the Table 2 IRR and linear estimates, and the p values were not tested as sealed checks. Their status is given below.

## Deterministic Forensic Verification

Fourteen checks were sealed, all claiming REPRODUCED_CLEAN.

Count partitions (kernel mode `denominator_conservation`, check type `supplement_conservation`):

1. Preferred language, Hospital A in-person: 2286 + 54 + 34 = 2374 (printed column total). Printed shares 96, 2, 1 percent; derived 96.29, 2.27, 1.43.
2. Preferred language, Hospital B VN: 2729 + 27 + 27 = 2783. Printed shares 98, 1, 1 percent; derived 98.06, 0.97, 0.97.
3. Insurance, overall in-person: 11 556 + 818 = 12 374. Printed 93 and 7 percent; derived 93.39 and 6.61.
4. Weekday and weekend, Hospital A VN: 548 + 78 = 626. Printed 88 and 12 percent; derived 87.54 and 12.46.
5. Season, overall VN: 684 + 1009 + 1259 + 457 = 3409. Printed 20, 30, 37 and 13 percent; derived 20.06, 29.60, 36.93 and 13.41.
6. Time of day, Hospital B in-person: 2399 + 4156 + 3445 = 10 000. Printed 24, 42 and 34 percent; derived 23.99, 41.56 and 34.45.
7. Sex, Hospital A in-person: 1287 + 1087 = 2374. Printed 54 and 46 percent; derived 54.21 and 45.79.
8. Race, Hospital B VN: 6 + 39 + 648 + 1974 + 116 = 2783. Printed 0, 1, 23, 71 and 4 percent; derived 0.22, 1.40, 23.28, 70.93 and 4.17.

Each printed integer percentage in the sex, race, preferred-language, insurance, weekday, season and time-of-day blocks was recomputed from the printed counts for all six columns. All reproduce at integer precision. The largest deviation is 0.479 points (Hospital A VN, race, American Indian/Alaskan native: 3 / 626 = 0.479 against a printed 0 percent).

Overall means as subgroup-weighted conservation (kernel mode `subgroup_weighted_mean_conservation`, check type `table_ratio_and_subgroup`):

9. Age, in-person: (2374 x 66.9 + 10 000 x 68.3) / 12 374 = 68.03 derived, against printed 68.0.
10. Age, VN: (626 x 65.5 + 2783 x 68.1) / 3409 = 67.62 derived, against printed 67.7.
11. Tasks completed, in-person: (2374 x 14.5 + 10 000 x 14.0) / 12 374 = 14.10 derived, against printed 14.1.
12. Tasks completed, VN: (626 x 14.9 + 2783 x 14.8) / 3409 = 14.82 derived, against printed 14.8.
13. Interruptions, in-person: (2374 x 1.7 + 10 000 x 2.0) / 12 374 = 1.94 derived, against printed 1.9.
14. Interruptions, VN: (626 x 1.4 + 2783 x 1.5) / 3409 = 1.48 derived, against printed 1.5.

Rounding bounds (derived, not asserted). A printed one-decimal mean m admits an exact value in [m - 0.05, m + 0.05). Propagating those bounds through the weighted average gives feasible ranges of [67.98, 68.08] for check 9, [67.57, 67.67] for check 10, [14.05, 14.15] for check 11, [14.77, 14.87] for check 12, [1.89, 1.99] for check 13 and [1.43, 1.53] for check 14. The printed totals admit [67.95, 68.05), [67.65, 67.75), [14.05, 14.15), [14.75, 14.85), [1.85, 1.95) and [1.45, 1.55). Checks 9, 11, 12, 13 and 14 have overlapping feasible ranges with comfortable margin. Check 10 overlaps only on [67.65, 67.67]. The printed overall VN age of 67.7 is therefore reachable only if both VN hospital means sit in the upper part of their rounding intervals. It is consistent, but at the edge of the bounds.

Derived pooled SDs (not sealed as checks) are also consistent at printed precision: in-person age 17.21 against printed 17.2, VN age 16.76 against printed 16.8, in-person tasks 2.39 against 2.4 and in-person interruptions 1.49 against 1.5.

Not sealed as checks:

- The abstract's overall assessment-duration difference of 3.16 minutes does not appear in Table 2. Table 2 reports 3.42 minutes for Hospital A and 2.89 minutes for Hospital B. No pooled model is printed, so the figure cannot be recomputed.
- The Table 2 IRR and CI rows. On the log scale, the midpoint of the Hospital A tasks interval (1.00, 1.05) is 1.025, which lies at the lower edge of what the printed 1.03 admits. The Hospital A interruptions interval (0.82, 0.96) has a midpoint of 0.887, which is at the upper edge of what the printed 0.88 admits. Both are consistent at the rounding bounds. The Hospital A tasks p value of .035 is reachable within the rounding bounds of the printed IRR and CI, but the point estimate alone gives an approximate p of 0.018. The decision at alpha .05 is unchanged either way, and these rows were not sealed as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The audited quantities are sums and n-weighted averages of printed cells. A single count changed by one unit would break the partition checks, and a single subgroup mean changed by one tenth would move the weighted average by n_i / N times that change. For the Hospital A VN age row the weight is 626 / 3409 = 0.184, so a 0.1-year change in the Hospital A VN mean moves the overall mean by 0.018 years, which is below the printed precision. Overall means in this table are therefore sensitive mainly to the larger Hospital B cells.

Under the kernel tolerance rule, a row flags only when derived and printed values differ by more than 2 half-units. For integer percentages that threshold is 1.0 point, and for one-decimal means it is 0.10. The largest integer-percentage deviation observed is 0.479 points. The largest deviation of a derived overall mean from its printed value is 0.08 years (check 10, 67.62 against 67.7), which is below the 0.10 threshold but at the edge of the rounding range described above. No audited row would have flagged under that rule.

For the four one-unit gaps described below, no printed integer percentage changes whether the denominator is the printed column total or the sum of the categories. For the marital status row, the printed percentages match the sum of the categories and not the column total. No counterfactual value was needed to reproduce a printed figure in the sealed checks.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for the rows that do not reconcile. Marital status is the main case, and it is not counted. For each of the six marital columns, the printed counts sum to less than the column total: Hospital A in-person 2290 of 2374 (84 short), Hospital A VN 608 of 626 (18 short), Hospital B in-person 9905 of 10 000 (95 short), Hospital B VN 2760 of 2783 (23 short), overall in-person 12 195 of 12 374 (179 short) and overall VN 3368 of 3409 (41 short). The printed percentages reproduce on the reduced denominators. For example, Married 1067 divided by 2290 is 46.6 percent, which prints as 47. On the full column totals the same counts give 44.9 percent. The paper does not state that marital status was missing for any participants. This is a mismatch that disappears under a plausible denominator the paper does not disclose, so it is recorded here and not counted.

Single-unit gaps were also found in four cells. In Hospital A in-person, race sums to 2373 against 2374. In Hospital B in-person, sex sums to 9999 against 10 000. Overall in-person race and sex each sum to 12 373 against 12 374. Every printed percentage in those cells reproduces, so the gap does not change any printed value. These are single-count gaps the paper does not disclose as missing, and they are not counted.

Other discrepancies recorded but not counted:

- The Methods describe the Poisson outcome as "the number of uncompleted tasks", but Table 2 reports "Number of tasks completed" with IRRs above 1 favouring VN. This is a labelling inconsistency. The direction of the estimates is the same under either label.
- The duration medians in the Results text (Hospital A 25 against 28 minutes, Hospital B 25 against 30 minutes) match Table 1. The 0.4 fewer overall interruptions in the Results text matches the printed 1.9 and 1.5. These are consistent and recorded only for completeness.

No duplicated whole rows were found in Table 1, so no cloned-tuple concern arises.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the Table 1 counts, percentages and means that were sealed as checks (14 checks). It does not evaluate the GLM estimates, the abstract's pooled duration figure, the p values beyond the notes above, or the causal reading of VN as an intervention. The design is non-randomised and the paper says so. The supplementary Table S1 was not retrieved, and the patient-level data were not available, so no model could be rerun. Figure 1 was not audited. The marital status and one-unit gaps are not counted, and their status rests on the printed values alone. REPRODUCED_CLEAN here means that the sealed count and mean relations reconcile at printed precision. It is not a judgement on the treatment estimates.
