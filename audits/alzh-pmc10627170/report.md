# Audit Report: Assessment of heterogeneity among participants in the Parkinson's Progression Markers Initiative cohort using α-synuclein seed amplification: a cross-sectional study

- Work ID: `alzh-pmc10627170`
- Track: `alzheimers-neuro` (from the scaffold)
- DOI: `10.1016/S1474-4422(23)00109-6`
- PMCID: `PMC10627170`
- Journal: The Lancet Neurology (author manuscript, NIHPA)

## Target Work & Canonical Source Anchors

The target is a 2023 cross-sectional study of CSF α-synuclein seed amplification assay (SAA) status in Parkinson's Progression Markers Initiative participants. The printed cohort comprises 545 people with Parkinson's disease (373 sporadic, 123 LRRK2, 49 GBA), 163 healthy controls, 54 participants with scans without evidence of dopaminergic deficit (SWEDD), 51 prodromal participants, and 310 non-manifesting carriers. The canonical source anchor is the JATS XML full text, `pmc_pmc10627170`, stored in the desk cache. The bundle's source snapshot records its hash.

The precheck summary reported three tables, two figures, one NCT identifier, and one supplement reference, with no flagged NHST, fabrication, or fragment items. The checks below use the printed counts in Tables 1 and 3 and the printed percentages in the Results and Table 2.

## Audited Claims & Verbatim Quotes

Four claims were checked. Each quote below was produced by `desk.py quote` and is stored as the source locator of its check.

1. Abstract: "Sensitivity for Parkinson’s disease was 87·7% (95% CI 84·9-90·5), and specificity for healthy controls was 96·3% (93·4-99·2)." Used for the first and second checks.
2. Results: "followed by sporadic Parkinson’s disease (93·3%; 90·8-95·8), and lowest for LRRK2 Parkinson’s disease (67·5%; 59·2-75·8; table 2 )." Used for the third check, which also uses the GBA percentage of 95·9% from the same sentence.
3. Results: "LRRK2 variant carriers with negative α-synuclein SAA results were more likely to be female (65% vs 35%; OR 2·9; 95% CI 1·3 to 6·5)." Used for the fourth check.
4. Table 3 header: "SAA positive (N=348) SAA negative (N=25) SAA positive (N=83) SAA negative (N=40) SAA positive (N=47)." The printed positive counts 348, 83 and 47 and the negative counts 25 and 40 come from this header.

The methods statement used as the falsification field reads: "Sensitivity and specificity with 95% Wald CIs were calculated for Parkinson’s disease, healthy controls, and SWEDD groups." The odds ratio statement reads: "odds ratio (OR) estimates with 95% Wald CIs for relevant categorical outcomes were reported."

## Deterministic Forensic Verification

Each of the four checks is a deterministic recomputation. The contingency checks recompute each percentage as count divided by denominator and compare the result, after rounding to the printed decimal, with the printed percentage. The odds ratio check compares the printed OR with the geometric midpoint of the printed 95% interval, which equals the point estimate under a Wald interval on the log scale.

Printed values used: 478 of 545 (87.7%); 6 of 163 healthy controls positive, so 157 negative (96.3%); 348 of 373 sporadic (93.3%), 83 of 123 LRRK2 (67.5%), and 47 of 49 GBA (95.9%); OR 2.9 with interval 1.3 to 6.5.

Derived values: 478/545 = 87.71%; 157/163 = 96.32%; 348/373 = 93.30%; 83/123 = 67.48%; 47/49 = 95.92%; the OR midpoint sqrt(1.3 x 6.5) = 2.907. The negative counts 67 (545 - 478), 25 (373 - 348), 40 (123 - 83), and 2 (49 - 47) were derived by subtraction from printed totals. The healthy-control negative count 157 is derived from 163 minus the printed 6 positives in Table 1.

The four checks reproduced at the printed precision. Wald 95% intervals derived from the same counts, computed as p ± 1.96 sqrt(p(1-p)/n), agree with the printed intervals to within 0.05 percentage points for sensitivity (84.95 to 90.46 against printed 84.9 to 90.5), specificity (93.43 to 99.21 against printed 93.4 to 99.2), sporadic sensitivity (90.76 to 95.84 against printed 90.8 to 95.8), and LRRK2 sensitivity (59.20 to 75.76 against printed 59.2 to 75.8). Those interval values are derived and were not used as check parameters.

No values were read from figure images. The mechanism diagram is an illustration of the method and contains no numbers.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a recount followed by rounding. A printed percentage at one decimal place is reproduced if the count-to-denominator ratio, rounded half up or half even, equals the printed value. For the healthy-control specificity, 157 of 163 gives 96.32 percent, which prints as 96.3 percent, whereas 156 of 163 gives 95.71 percent, which would print as 95.7 percent. The printed value therefore distinguishes the count 157 from its neighbour, and the match is evidence that the printed counts are the ones used.

For the odds ratio, the printed bounds 1.3 and 6.5 are rounded to one decimal. Across the rounding range of the printed bounds (1.25 to 1.35 and 6.45 to 6.55), the geometric midpoint lies between 2.840 and 2.974. That range contains the printed OR of 2.9, so the check reproduces at the printed precision, but the range is wide enough that this is weak evidence about the point estimate.

A second odds ratio in the Results, OR 7.0 with interval 4.9 to 9.2, does not reproduce under the same midpoint rule. The geometric midpoint is 6.714, with a rounding range of 6.662 to 6.767 across the printed bounds, while the printed point estimate rounds from 6.95 to 7.05. The closest gap between the rounding ranges is about 0.18 point, which is below the 0.2 point threshold for discrepancies, so it is recorded below and not counted.

Sensitivity to denominator choice was not tested for these four checks because each denominator is printed directly in Table 2 or Table 3.

## Falsification Checks & Alternative Explanations

Three alternative explanations were considered. First, the percentages could come from a different denominator, such as the number of participants with usable SAA results. The printed denominators 545, 163, 373, 123 and 49 match the group counts printed in Table 1 and Table 2, and the printed positive counts sum to the total of 478 across sporadic, LRRK2 and GBA groups (348 + 83 + 47 = 478). No alternative denominator is needed to reproduce the values.

Second, the sensitivity and specificity intervals could follow a different method, such as Wilson intervals. The paper states that Wald intervals were used for groups of at least 40 and Wilson intervals for groups smaller than 40, and every group in the checks has at least 40 participants, so the Wald method applies. Third, the odds ratio could be a model-adjusted estimate. The methods state that odds ratios were estimated for categorical outcomes with 95% Wald intervals and that CSF biomarkers were dichotomised, but no adjustment set is printed for OR 2.9, so the check compares the printed OR only with its printed interval.

Further items were recorded and not counted. The OR 7.0 with interval 4.9 to 9.2 falls short of reproduction by about 0.18 point, which is within the threshold for discrepancies. The GBA interval 90.4 to 100.0 caps the Wald upper bound, which is 101.46 when computed directly, so this is a printed cap rather than a mismatch. The Table 2 subgroup percentages for hyposmic, normosmic, male and female participants could not be recomputed because their positive counts are not printed in the extracted text, so they are not checked rather than counted as discrepancies. The statistic for SWEDD specificity, 90.7 percent with count 49 of 54, agrees with the printed value and was not added as a check to keep the verdict to the four verified items.

## Limitations & Scope of Verdict

The verdict covers four printed statistics: three percentages with printed counts and one odds ratio with its printed interval. It does not cover the age, sex, or biomarker comparisons, the post-hoc tests, the Table 2 subgroup percentages whose positive counts were not printed, or the SWEDD and prodromal analyses beyond the SWEDD specificity figure noted above. Supplementary material and the appendix tables were not part of the cached full text, so statistics that appear only there were not checked.

The verdict does not evaluate the assay chemistry, the choice of reference standard, the case definitions, or the clinical interpretation of seed amplification. It states only that the four counted statistics agree with the counts and intervals printed in the source at the printed precision. The OR 7.0 discrepancy and the GBA cap are recorded for transparency and do not change that statement.
