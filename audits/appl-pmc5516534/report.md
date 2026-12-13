# Audit Report: Age and sex specific prevalences of cerebral β-amyloidosis, tauopathy and neurodegeneration among clinically normal individuals aged 50-95 years

- Work ID: `appl-pmc5516534`
- Track: `applied-econ`
- DOI: `10.1016/s1474-4422(17)30077-7`
- PMCID: `PMC5516534`
- Journal: The Lancet. Neurology

## Target Work & Canonical Source Anchors

- `pmc_pmc5516534` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5516534&retmode=xml` (SHA-256: `70d14be0c69c3188c219aaf1a691d6904d0bf7424f30ecc421d1fe5def37b26f`)

The target is a 2017 cross-sectional study by Jack and colleagues (NIHPA author manuscript, PMC5516534). It uses the Mayo Clinic Study of Aging, a population-based cohort of Olmsted County, Minnesota residents. The Findings sentence gives an analysis sample of 435 clinically normal participants who had amyloid PET, tau PET and MRI. The Methods add 1113 further participants with amyloid PET and MRI but no tau PET, for a stated total of 1548. Imaging is dated October 11, 2006 to October 5, 2016. The cut points are SUVR 1.42 for amyloid PET, SUVR 1.23 for tau PET and 2.67 mm for cortical thickness. These three dichotomies define eight ATN groups.

The scaffold metadata lists the track as `applied-econ` and the subfield as Economics. The paper is a neuroimaging epidemiology study. The track label was carried through unchanged and was not used in the checks.

The audit used the cached JATS full text only. The statistical supplement, Table S1, Table S2 and the census weighting files that the paper cites were not in the bundle. Each value in this report is one of three kinds. Printed values are copied from Table 1, Table 2 or the Findings sentence. Derived values were computed by the auditor from printed values. No values were read from a figure image.

## Audited Claims & Verbatim Quotes

Claim A states that the eight printed group sizes make up the 435-person analysis sample. The Findings sentence reads: "There were 165 A-T-N-, 35 A-T+N-, 63 A-T-N+, 19 A-T+N+, 44 A+T-N-, 25 A+T+N-, 35 A+T-N+, and 49 A+T+N+ individuals." Table 1 also prints a row labelled "Age, years" whose eight values are 38%, 8%, 14%, 4%, 10%, 6%, 8% and 11%. Those values are group shares of 435, which tests the same counts a second way.

Claim B states that each male percentage in Table 1 equals the printed male count divided by the printed group size, rounded to the nearest integer. The printed row reads: "Male gender, no. (%) 83 (50%) 19 (54%) 45 (71%) 9 (47%) 16 (36%) 15 (60%) 22 (63%) 27 (55%)". The paper also describes the Table 1 counts as unweighted: "The data in Table 1 represent unweighted summaries in our ATN sample (n=435)." That sentence is the methods basis for treating the Table 1 counts as unweighted.

## Deterministic Forensic Verification

Check chk-1 (type `contingency`) tests the male counts against the printed group sizes. The female count in each group was derived as the group size minus the male count: 82, 16, 18, 10, 28, 10, 13 and 22, which total 199 (derived). The male total is 236 (derived), and 236 plus 199 equals the stated 435. The exact male percentages are 50.30, 54.29, 71.43, 47.37, 36.36, 60.00, 62.86 and 55.10 (derived). Each rounds to the printed integer: 50, 54, 71, 47, 36, 60, 63 and 55. The verifier returned no anomalies. Verdict: REPRODUCED_CLEAN.

Check chk-2 (type `contingency`) tests the printed group shares against the group sizes. The exact shares are 37.93, 8.05, 14.48, 4.37, 10.11, 5.75, 8.05 and 11.26 (derived). Each rounds to the printed value: 38, 8, 14, 4, 10, 6, 8 and 11. The eight group sizes sum to 435 (derived), which matches the stated sample size. Verdict: REPRODUCED_CLEAN.

Two substantive clean checks are the minimum for a REPRODUCED_CLEAN verdict. Both checks rest on unweighted printed counts, which the methods sentence describes as unweighted.

For completeness, the men-minus-women peak-age differences in Table 2 were compared with the rounding bounds of the printed integer peaks (derived). Every printed difference lies inside those bounds. For example, the A-T-N+ peaks are 86 for women and 84 for men, so the difference is -2 with bounds of -3 to -1, and the printed value is -1.8. This comparison is recorded here and is not counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used in chk-1. A printed group size and a printed male count give an exact percentage, which is compared with the printed integer under a rounding bound of plus or minus 0.5 points. The check is informative because single-count changes move the printed value. In the A-T-N+ column, 45 of 63 men gives 71.43 percent, which prints as 71. Forty-six men would give 73.02 percent and forty-four would give 69.84 percent, so neither would reproduce the printed 71 (derived).

Sensitivity to rounding is small but not zero. The male percentage closest to a rounding boundary is the A-T-N+ value at 71.43, which is 0.07 points below the 71.5 boundary. The group share closest to a boundary is the A-T-N+ share at 14.48, which is 0.02 points below 14.5. Both remain inside their bounds, so neither changes the verdict.

Five printed APOE e4 percentages do not round from the printed counts over the printed group sizes. The paper does not state a missing-data exclusion. Each printed APOE value is reproduced under an implied denominator, with implied denominators of 154 to 162 for the A-T-N- group, 33 or 34 for A-T+N-, 58 to 60 for A-T-N+, 19 to 22 for A-T+N+, 41 for A+T-N-, 25 for A+T+N-, 34 for A+T-N+ and 48 or 49 for A+T+N+ (all derived). These values are reported in the discrepancy list below and were not counted.

## Falsification Checks & Alternative Explanations

The methods quote required for each clean check is the unweighted-summary sentence quoted above. Three alternative explanations for the matching male percentages were considered. The first is that the printed percentages came from weighted data. The paper says that the weighted summaries appear in Figure 1, so weighting is a plausible alternative in general. However, the printed percentages match the unweighted counts in all eight columns, so for these cells the printed values are unweighted. The second alternative is that the percentages were truncated rather than rounded. Truncation would give 62 for the A+T-N+ column where the printed value is 63 (derived: 62.86), so the printed values are consistent with standard rounding. The third alternative is that the group sizes were rebuilt from a different denominator. The eight printed shares sum to the stated 435 and match each group size, so no alternative denominator is indicated.

The Results text prints p-values for sex, APOE and other comparisons. The sex and APOE values were tested and are not counted, for the reasons given in the discrepancy list. Their tests are not named, and at least one would change a significance decision if it were an unweighted test.

## Limitations & Scope of Verdict

The verdict covers only two arithmetic checks on the printed counts and percentages in Table 1 and the group sizes in the Findings. It does not verify the model-based prevalence estimates, the weighted summaries, the confidence intervals, the peak ages, the prevalence curves, the reported p-values or the statistical supplement, which was not available. The paper's conclusions about tau PET and neurodegeneration discordance were not audited.

Printed values were used for the Table 1 counts and percentages and for the Table 2 peak ages. Derived values were computed by the auditor from those printed values. No figure values were read.

Discrepancies seen but not counted:

1. APOE e4 percentages. Five printed percentages (19, 15, 22, 49 and 41) do not round from the printed counts over the printed group sizes (18.18, 14.29, 20.63, 45.45 and 40.00). All eight printed values are reproduced under the implied denominators given above. The paper does not disclose a missing-data exclusion, but the mismatch disappears under those denominators, so it was not counted.
2. APOE p = 0.04. An uncorrected chi-square on the eight printed APOE counts over the printed group sizes gives p of about 1e-5 (chi-square 35.27, df 7, derived). Under the implied denominators the range is about 3e-6 to 2e-5. The paper does not name the test. Both values are below 0.05, so the significance decision is unchanged, and the mismatch was not counted.
3. Sex p = 0.21. An uncorrected chi-square on the printed male counts over the printed group sizes gives p = 0.026 (chi-square 15.95, df 7, derived). This would change the decision at 0.05. The test is not named. The paper says the other group comparisons used survey weighting, and the weights are not in the bundle, so a weighted test that reproduces 0.21 cannot be checked. Not counted. This item is flagged for review.
4. Peak-age differences in Results. The text gives 24.9 and 21.8 years for A+T-N+ and A-T-N+ relative to A-T+N-. Averaging the printed sex-specific peaks in Table 2 gives rounding bounds of 22.5 to 24.5 for A+T-N+, so 24.9 falls outside, and 20.0 to 22.0 for A-T-N+, so 21.8 falls inside (derived). The method behind the text values is not stated, and the cited Table S2 is not in the bundle. Not counted.
5. Table 1 row label. The row labelled "Age, years" contains group-share percentages rather than ages. This is a labelling discrepancy only.
6. Age at which A+T+N+ becomes most prevalent. The Results give the early 80s, the Discussion gives the late 70s, and the Abstract gives after about age 80. The wording differs across sections. Not counted.
7. Weighted estimates. Values such as 78% women in A+T-N- (95% CI 64 to 93) and 57% men in A-T-N+ (95% CI 37 to 77) are model outputs. They cannot be recomputed from printed values. The unweighted Table 1 values are 64% women (28 of 44, derived) and 71% men (45 of 63, derived) for the same groups. Not counted.
