# Audit Report: Early life factors, blood pressure percentile trajectories, and elevated blood pressure in children.

- Work ID: `nutr-pmc13417913`
- Track: `nutrition-epi`
- DOI: `10.1038/s41390-025-04307-3`
- PMCID: `PMC13417913`
- Journal: Pediatric research

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMCID PMC13417913, retrieved 2026-12-12 and recorded in `source_snapshot.json` with SHA-256 `dfa4aa3d77a0135c0d0c81d615d1876334271fd5e363f8ed03bf3302d6e61fde`. The study analyzes offspring from the Newborn Epigenetic Study (NEST) cohort who have blood pressure records at ages 3 to 9 years. The printed analysis sample is n = 1040 (Methods and Table 1). The printed recruitment waves of 936 and 1745 sum to 2681 (derived). The printed exclusion of 1641 children with fewer than two years of measurements leaves 1040 (derived), which matches the printed sample. The printed systolic trajectory counts (174, 434, 313, 119) and diastolic trajectory counts (166, 157, 717) each sum to 1040 (derived). The complete-case n for Table 3 is 836 (printed), and 836 plus the printed 204 excluded equals 1040 (derived).

No value in this report was read from a figure image. Each number is either printed in the paper text or tables, or derived by arithmetic on printed values. Derived values are labelled as such.

## Audited Claims & Verbatim Quotes

Claim A (Results, diastolic trajectory section) reports the odds ratio for female offspring sex in the lower increasing diastolic trajectory group as 1.93 with a 95% CI of 1.35 to 2.36. Verbatim: "birth had higher odds of lower increasing trajectory group (odds ratio (OR) = 1.93, 95% CI: 1.35-2.36), an association that we did detect for SBP trajectory. Children of Black birthing parents"

Claim B (Table 5) prints the same comparison as 1.93 (1.35-2.76). Verbatim: "Female 1.93 (1.35-2.76) 0.95 (0.66-1.37) 57". Claim A and Claim B print two different upper bounds for the same point estimate and lower bound. Only one of the two satisfies the symmetric log-scale convention, as the checks below show.

Claim C (Table 3, adjusted association for obesity) prints 1.56 (1.18-2.05). Verbatim: "Obese 1.56 (1.18-2.05)".

Claim D (Table 2) prints elevated blood pressure counts and percentages by age. Verbatim: "Age 3 ( N = 714) 618 (86.6%) 96 (13.4%)".

Methods statements used as falsification anchors: "We used multinomial logistic regression to compute odds ratios (ORs) and 95% confidence intervals (CIs) estimating unadjusted associations" and "We then used generalized estimating equations (GEE) to estimate the population average effect of participant characteristics on elevated BP status".

## Deterministic Forensic Verification

Three counted kernel checks were run on the printed values. Their ids match proof.json. A fourth computation, on the Results-text interval, is reported first but is not counted, for the reason given below.

Uncounted text interval: the text values 1.93, 1.35 and 2.36 at two decimals do not satisfy the symmetric log-scale convention. Derived: the log-scale midpoint of the text interval is sqrt(1.35 x 2.36) = 1.7849. Across rounding of the three printed values (half-step 0.005), that midpoint lies in 1.7797 to 1.7901. The printed estimate 1.93 sits 0.1349 above the top of that range.

chk-2 (same mode) uses the Table 5 values 1.93, 1.35 and 2.76. The kernel verdict is REPRODUCED_CLEAN. Derived midpoint: sqrt(1.35 x 2.76) = 1.9303, which lies inside the rounding range for the printed estimate (1.9250 to 1.9356, derived).

chk-3 (same mode) uses the Table 3 Obese values 1.56, 1.18 and 2.05. The kernel verdict is REPRODUCED_CLEAN. Derived midpoint: 1.5553, with rounding range 1.5539 to 1.5567.

chk-4 (contingency) uses the seven age rows of Table 2 as counts of no and yes elevated blood pressure. The kernel verdict is REPRODUCED_CLEAN. Derived row totals equal the printed N for all seven ages, and all 14 printed percentages reproduce at one decimal place.

Overall verdict: REPRODUCED_CLEAN, based on chk-2, chk-3 and chk-4. Review note: an earlier version of this bundle counted the text interval as a defect. On review it was reclassified as uncounted, because Table 5 prints the same estimate and lower bound with an upper bound (2.76) that reproduces, so a transcription difference between the text and the table is a plausible benign explanation that the source cannot exclude.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two printed intervals for the same point estimate and the derived log-scale midpoint of each. Under log-scale symmetry, a point estimate of 1.93 with a lower bound of 1.35 implies an upper bound of 2.7592 (derived). Rounding of the printed values places that implied bound in 2.7348 to 2.7838 (derived). The Table 5 value 2.76 lies inside that range, and the text value 2.36 does not. If the upper bound were 2.36 with the printed estimate of 1.93, the lower bound consistent with the symmetric convention would be 1.5783 (derived), not the printed 1.35.

The rounding width of the text interval midpoint is 0.0104 (derived), which is small relative to the 0.1349 gap between the printed estimate and the top of the rounding range. Rounding of the printed values therefore does not account for the difference. The sensitivity statement is limited to the printed numbers and to the symmetric log-scale convention. The Table 3 and Table 5 entries tested here satisfy that convention within rounding (chk-2 and chk-3), which supports applying it to the Table 5 row.

## Falsification Checks & Alternative Explanations

Three alternatives were considered.

First, an asymmetric interval method. The Methods name odds ratios and 95% confidence intervals but do not name an asymmetric method such as a profile-likelihood or bootstrap interval. A text search of the canonical XML for those terms returned no matches, and the kernel flag asymmetric_method_disclosed was set to false. Table 5 itself satisfies the symmetric convention, which argues against a different convention for the same row.

Second, missing covariate data. Table 5 reports 57 offspring with missing sex, and the printed sample is n = 1040. Missingness changes which records enter a model. It does not change the arithmetic relation between a printed point estimate and printed bounds, so the text-interval computation does not depend on which sample was analyzed.

Third, a transcription difference between the text and the table. The value 2.36 also appears as an upper bound elsewhere in the printed results (Table 4, Black, lower increasing trajectory, 1.61 (1.10-2.36)). This is recorded as an observation. The origin of the text value was not tested.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers in the canonical PMC XML. The raw NEST data, the supplementary tables (S1 to S10), the trajectory model fit statistics (BIC, log likelihood, average posterior probabilities), and the group-based trajectory estimates were not available for recomputation and were not audited. The REPRODUCED_CLEAN verdict covers the three counted checks. The text-to-table mismatch in the female-sex interval (2.36 in the Results text, 2.76 in Table 5) is recorded as an uncounted discrepancy; the Table 5 interval itself is internally consistent.

Discrepancies observed but not counted as checks:

- The text reports 5.5% for pre-eclampsia and 6.5% for gestational diabetes. Table 1 gives 57 of 1026 (5.6%) and 68 of 996 (6.8%) (derived from printed counts). The text values equal 57/1040 (5.5%) and 68/1040 (6.5%) (derived), so the text uses the full sample as the denominator for these two items. This is a denominator convention, not an arithmetic impossibility, and it was not counted.
- The text reports 21.7% for Hispanic or other. The printed counts give 225 of 1040, or 21.6% (derived). The printed component percentages 18.4% and 3.3% sum to 21.7% (derived), so the difference comes from rounding the components.
- Table 5 prints the smoking row without a separator as 0.710.47-1.08 and 0.580.37-0.92. These were read as 0.71 (0.47-1.08) and 0.58 (0.37-0.92). This is typesetting, and the midpoints of those readings are consistent with the printed estimates within rounding (derived).
- Table 4 contains a stray space in one interval, 3.76 (2.40-5.89 ). This has no numerical effect.
