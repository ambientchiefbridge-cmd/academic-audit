# Audit Report: Device-assessed physical activity and sedentary behavior in a community-based cohort of older adults.

- Work ID: `nutr-pmc7436994`
- Track: `nutrition-epi`
- DOI: `10.1186/s12889-020-09330-z`
- PMCID: `PMC7436994`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

The target is a descriptive cohort report from the ACT-Activity Monitor sub-study of the Adult Changes in Thought cohort, a population-based cohort of adults aged 65 and older receiving care at Kaiser Permanente Washington. Devices (ActiGraph wGT3X+ and activPAL) were worn for seven days after biennial visits between April 2016 and July 2018. The canonical source is the PMC JATS XML record, retrieved and hashed as recorded in `source_snapshot.json` (SHA-256 `e39308822c9f9f0a1ede25f84b128283dc7c30c23b2573a35efc442bf695c05f`). The paper reports 1,885 eligible participants, 1,151 ActiGraph consenters, 1,135 activPAL consenters, and 1,054 consenters to both devices. The publication timeline in the XML lists receipt on 2019-11-11, acceptance on 2020-08-03, and publication on 2020-08-18. The paper contains three tables and one flow figure. Table 2 reports activPAL-derived patterns (N = 997 analysed) and Table 3 reports ActiGraph-derived patterns (N = 1,044 analysed).

## Audited Claims & Verbatim Quotes

The audited claims are the printed subgroup means and sample sizes in Tables 2 and 3, and the printed participant counts in the Results text. Every quoted number below was located with `desk.py quote` against the cached JATS XML and is carried into `proof.json` as a verified `source_locator`.

The Results text states that "Among participants that wore devices, 1088 (95%) Actigraph wearers and 1039 (92%) activPAL wearers had at least 4 days of valid data." The Methods text states that "Participants were included for analysis of physical activity if they had ≥4 adherent days" and that "To be included in analysis of sedentary behaviors, participants were required to have at least 4 days of valid data." The Table 2 row labelled Overall reads "Overall 997 610 (603, 618)", and the Table 3 row labelled Overall reads "Overall 1044 571 (565, 577)". The Table 2 gender row reads "Female 552 593 (583, 604)" and "Male 445 631 (621, 642)". The Table 2 race row reads "People of color 106 607 (583, 631)" and "Non-Hispanic white 891 610 (603, 618)". The Table 3 gender row reads "Female 582 551 (544, 559)" and "Male 462 597 (589, 605)". The Table 3 race row reads "People of color 118 576 (559, 594)" and "Non-Hispanic white 926 570 (564, 576)".

The Methods text states that "Linear regression was used to provide estimated means (and 95% confidence intervals) of each average daily device-based pattern metric overall and by participant characteristics." The footnotes to Tables 2 and 3 state that the means are "adjusted for wear time and demographic factors (age, gender, race/ethnicity, and education) and weighted to account for selection due to factors related to device-wear consent." These footnotes define the estimand that the printed subgroup means describe, and they bear directly on how the subgroup identities below can be read.

## Deterministic Forensic Verification

Two checks were run and both returned REPRODUCED_CLEAN. An earlier version of this bundle also counted four subgroup weighted-mean checks; they were removed in review for the reason given in the next section.

Both counted checks are denominator conservation checks (`supplement_conservation`, mode `denominator_conservation`). The main-text analysed-sample count is reduced by the declared missing-covariate exclusion, and the result is compared with the sum of the mutually exclusive age-category Ns in the printed table.

- Check 1 (ActiGraph). The main text gives 1088 ActiGraph wearers with at least 4 valid days. Subtracting the 44 participants excluded for missing covariates gives 1,044. The Table 3 age-category Ns (129, 317, 250, 185, 112, 51) sum to 1,044. Result: exact conservation, discrepancy 0.
- Check 2 (activPAL). The main text gives 1039 activPAL wearers with at least 4 valid days. Subtracting the 42 excluded for missing covariates gives 997. The Table 2 age-category Ns (126, 300, 235, 173, 114, 49) sum to 997. Result: exact conservation, discrepancy 0.

The printed percentages in the same sentence also reproduce from the printed counts. My computed values are 1088/1151 = 94.53% (printed 95%), 1039/1135 = 91.54% (printed 92%), 1151/1885 = 61.06% (printed 61%), 1135/1885 = 60.21% (printed 60%), and 1054/1885 = 55.92% (printed 56%).

Subgroup weighted means were tested by hand and are not counted. For each split, the printed subgroup means were weighted by their printed Ns and compared with the printed overall mean. The two-level splits come close: Table 2 gender gives 609.961 and race/ethnicity 609.681 against a printed 610, and Table 3 gender gives 571.356 and race/ethnicity 570.678 against a printed 571. The six-level age splits do not. Table 3 age (129 at 547, 317 at 547, 250 at 566, 185 at 567, 112 at 605, 51 at 628) gives 565.273 against the printed 571, and Table 2 age (126 at 585, 300 at 583, 235 at 606, 173 at 608, 114 at 625, 49 at 696) gives 603.368 against the printed 610. Because the identity fails for the age split in both tables, it is not the estimator the paper used, and the close agreement of the two-level splits is not evidence about the printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed denominators are built up from the consent counts. The mechanism for the denominator checks is a simple subtraction: consenters, minus those without four or more valid days, minus those excluded for missing covariates, equals the analysed N. Under the printed exclusions, the ActiGraph chain is 1,151 minus 63 without four valid days equals 1,088, then minus 44 equals 1,044. The activPAL chain is 1,135 minus 96 equals 1,039, then minus 42 equals 997. The printed Table 1 consent counts are the starting points, and the 63 and 96 values are derived by subtraction.

For the subgroup means, the counterfactual question is what overall mean would have been printed under a different weighting. The N-weighted identity is exact only if the printed subgroup means are unadjusted and the weights are the printed Ns. The footnotes say the means are regression-adjusted and survey-weighted, so the identity is a consistency test and not a derivation of the printed estimator.

The kernel rule for a subgroup-mean row is that it flags only when the derived and printed values differ by more than 2 times the half-unit. At integer precision that threshold is 1.0 minute. Under that threshold, the Table 3 age row (gap 5.727 minutes) and the Table 2 age row (gap 6.632 minutes) would be flagged, and the two-level rows (gaps 0.039, 0.319, 0.356, and 0.322 minutes) would not. A test that passes or fails depending on how many levels the split has is not a valid check of this estimator, so none of these rows is counted either way.

Sensitivity to the denominator rule was also checked. If the wear threshold were read as applying to all consenters rather than to the analysed sample, the printed counts of 1,088 and 1,039 would not be reproduced, so the printed wording is the operative rule.

## Falsification Checks & Alternative Explanations

The age-category mean discrepancies in Tables 2 and 3 have two plausible benign explanations that the paper discloses. First, the age-specific means are adjusted for gender, race/ethnicity, education, and wear time, so an age-only N-weighted average need not equal the adjusted overall mean. Second, the table is survey-weighted by inverse probability of consent, so the printed Ns are unweighted and do not reproduce the weighted total. Both explanations are stated in the footnote and the Methods text. Because the printed estimator is not reproducible from printed values, I did not count these rows as findings.

The two-level subgroup rows reproduce under the same unadjusted N-weighting, but the age rows show that this weighting is not the paper's estimator. The two-level agreement is therefore not counted as a check.

Discrepancies seen but not counted. The Table 2 p-value row for coronary artery disease ends with "< 0.007" in the sitting-bouts-of-30-minutes column, while the other entries in that row are "< 0.001" or plain decimals. A printed p-value of less than 0.007 is consistent with the other entries, so this is a formatting variant and not a number that fails to reproduce. The printed Table 1 age-category percentages sum to 101 for consenters to ActiGraph, which is within the 3-point bound for six rounded categories and is not a discrepancy.

Whole-row duplication was checked before any clone claim. No whole rows of Tables 2 or 3 are duplicated, and no test statistic repeats across rows, so no cloned-tuple finding was considered.

Benign alternatives for the denominators were also ruled out. The printed exclusion counts (44 and 42) match the footnotes, and the valid-day rule is stated in the Methods. No alternative denominator is needed to reproduce the printed Ns.

## Limitations & Scope of Verdict

The verdict covers the two checks listed in `proof.json`. It is limited to the printed values in the cached JATS XML and does not cover the supplementary files, the raw device data, or the figure, which was not recomputed. The figure was not read off as image data.

The printed adjusted, survey-weighted means in Tables 2 and 3 were not verified. The adjusted regression estimates are not reproducible from the printed tables, and an unadjusted N-weighted average is not a valid test of them.

The Table 2 and Table 3 age-category discrepancies are recorded and not counted. It cannot be resolved from printed values, and the paper does not provide the adjusted age-specific estimates in a form that would allow recomputation.

The verdict is REPRODUCED_CLEAN for the two listed denominator checks, which is a narrow basis. It does not assert that the study is free of other issues, and it does not evaluate the study design, the measurement validity of the devices, or the causal interpretation of the associations.
