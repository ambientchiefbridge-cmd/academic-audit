# Audit Report: OpenCap: Human movement dynamics from smartphone videos.

- Work ID: `psyc-pmc10586693`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pcbi.1011462`
- PMCID: `PMC10586693`
- Journal: PLoS computational biology

## Target Work & Canonical Source Anchors

The audited article describes OpenCap, a platform that estimates three-dimensional kinematics, ground reaction forces and joint moments from smartphone video. The validation study recorded ten healthy adults performing walking, squatting, sit-to-stand and drop-jump activities in a motion capture laboratory, with marker-based motion capture and force plates as the reference. The article also reports three clinical application analyses and a field study of 100 participants. The canonical source is the JATS XML record retrieved from PubMed Central (`pmc_pmc10586693`, SHA-256 `307625239b3bdce1a213a8c0b184949f446aa5538c8ba86cbd8fc0b28ec08f00`). The article prints one table, Table 1, which reports the mean absolute error (MAE) of kinematic and kinetic estimates by activity, with a mean column and, for the kinetic rows, a percentage of the range. The article also cites six supplementary files (S1 Appendix with Tables A and B, and S2 to S4 Tables) and six figures; none of the supplementary files were retrieved, and figure images were not read.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited claims are the ten printed averages in Table 1, the validation-cohort description in the Participants section, the abstract values for joint angle MAE (4.5 degrees) and joint moment MAE (1.2 percent of bodyweight times height), and the statistics reported in the applications. The Table 1 row for rotations reads, in the cached source: "Rotations (n = 18) [°] 4.1 (2.3-6.6) 4.1 (1.8-7.2) 4.7 (1.7-10.3) 5.1 (2.3-8.6) 4.5". The Table 1 footnote states: "Errors for each activity were averaged over trials and participants (n = 10), and the reported mean is an average over activities and degrees of freedom". The participant description reads: "we measured ten healthy adults (sex: 6 female and 4 male; age = 27.7±3.8 [23-25] years; body mass = 69.2±11.6 [59.0-92.9] kg; height = 1.74±0.12 [1.60-1.96] m; mean ± standard deviation [range])". The quotations keep the hyphen the extraction printed for each en dash; the source uses en dashes in these ranges. No quotation is used for a binding, so the hyphen form does not affect any check.

## Deterministic Forensic Verification

Eleven checks are sealed: ten checks that reproduce and one discrepancy. The ten reproducing checks are the Table 1 averages. For each of the ten rows, the printed overall value was compared with the unweighted mean of its four activity values, each based on n = 10 participants. The reported mean is explicitly an average over activities, and the footnote gives n = 10 for each activity, so the weights are equal. The total n is 40 (four activities of ten participants), which is derived from that footnote and is not printed. The kernel's weighted-mean test allows a gap of two half-units at the printed decimal. The table below summarises the rows run and their results, counted from the check list after the final seal.

| Row | Activity values (printed) | Printed overall | Unweighted mean (derived) | Result |
|---|---|---|---|---|
| Rotations, MAE (degrees) | 4.1, 4.1, 4.7, 5.1 | 4.5 | 4.5000 | reproduces, sealed |
| Translations, MAE (mm) | 12.3, 12.3, 13.2, 11.5 | 12.3 | 12.3250 | reproduces, sealed |
| Vertical force, MAE (%BW) | 8.2, 6.4, 5.7, 25.2 | 11.4 | 11.3750 | reproduces, sealed |
| Anterior-posterior force, MAE (%BW) | 2.1, 1.3, 1.9, 8.9 | 3.5 | 3.5500 | reproduces, sealed (gap at one half-unit boundary) |
| Medio-lateral force, MAE (%BW) | 1.1, 5.7, 3.2, 5.3 | 3.8 | 3.8250 | reproduces, sealed |
| Joint moments, MAE (%BW times height) | 0.75, 0.97, 0.68, 2.50 | 1.22 | 1.2250 | reproduces, sealed (gap at one half-unit boundary) |
| Vertical force, MAE as % of range | 7.5, 20.0, 13.4, 13.8 | 13.7 | 13.6750 | reproduces, sealed |
| Anterior-posterior force, MAE as % of range | 6.7, 37.5, 31.0, 17.3 | 23.1 | 23.1250 | reproduces, sealed |
| Medio-lateral force, MAE as % of range | 17.1, 85.4, 110.5, 29 | 60.5 | 60.5000 | reproduces, sealed |
| Joint moments, MAE as % of range | 19, 45, 60, 25 | 37 | 37.2500 | reproduces, sealed |

Ten rows were run, ten passed, and ten are sealed. No sibling row in Table 1 failed, so no failure was left out of the count. The force rows and the percentage rows each reproduce their printed overall values at the printed precision. The values in the two percentage columns are MAE as a percentage of each measurement's range, and the range itself is not printed, so the percentages cannot be recomputed from the measurements. The averages of those percentages are tested, and the per-activity percentages are not.

The discrepancy is in the participant description. The printed age of the validation cohort is 27.7 years with an SD of 3.8, and the printed range is 23 to 25 years. The kernel's bounded-distribution check (the sprite_milp check) tests whether any set of ten values confined to the printed bounds can produce the printed mean and SD. It returns BOUNDED_DISTRIBUTION_INFEASIBLE. The certificate is MEAN_OUT_OF_BOUNDS: the printed mean, 27.7 with its rounding interval 27.65 to 27.75, lies above the printed upper bound of 25, so no distribution within the bounds can have that mean. The certificate does not depend on whether scores are integer-valued, and it is the same under the population and sample SD conventions. The check is sealed as a tier 2 arithmetic discrepancy with no effect on the headline result.

The other sprite checks were run for the body mass and height rows of the validation cohort, and for the age, body mass and height rows of the field study. Six cases were run under two SD conventions, for twelve kernel runs in total. The field-study age and body-mass rows and the validation body-mass row are feasible under the kernel's model, and they were not sealed, because a feasibility result on a descriptive value is not a substantive test. The validation height row and the field-study height row return infeasibility certificates that come from the kernel's integer-valued score model (a GRIM check on an integer grid), not from the printed values. Height is a continuous measure printed to two decimals, so those two rows were not sealed. Five of the six cases were not sealed: validation body mass, validation height, field age, field body mass and field height.

The Participants section also prints sex counts of 6 female and 4 male in the validation cohort (total 10), and 41 female and 59 male in the field study (total 100). Both sums equal the printed sample sizes, and they are count-only sums, so they are not substantive checks.

The applications report Pearson correlations (r2 of 0.80 for the knee adduction moment and 0.65 for the knee extension moment), Wilcoxon and paired t-test p values with n = 10, and post-hoc power values of 92 percent and 65 percent. The printed text does not give the t or W statistic for any test, and the r2 values, the per-participant values and the observed effect sizes are not in the cached source. None of these can be recomputed, so they are listed as untested. The motion-capture P values for the chair-rise joint moments are printed as .002 to .003 in the Results text and as .001 to .002 in the Fig 4 caption. Each end differs by .001, which is exactly the rounding tolerance of two values printed to three decimals, so the kernel's matched check passes and the difference is noted here, not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

For the sealed age discrepancy, the printed mean cannot be reconciled with the printed range by any choice within the rounding of the printed values. The printed mean 27.7 lies 2.7 years above the printed upper bound of 25 (derived). The largest SD that any sample confined to [23, 25] can have, with n = 10, is sqrt(10/9) = 1.054 when the mean is at its most favourable value of 24 (derived). That is 3.6 times smaller than the printed 3.8. Under the population SD convention the maximum is 1.000, which is also below the printed value. Both conventions give the same infeasibility result, so the choice of SD convention is not an explanation.

A different interpretation would need a different range or a different variable. The paper labels the bracketed values as the range (the phrase "mean ± standard deviation [range]" appears in the same sentence). No alternative range is printed for this cohort, so no alternative is tested beyond the two SD conventions. The field-study age row, printed as 29.6 ± 9.2 with range 18 to 67, is feasible, so the problem is specific to the validation line.

For the Table 1 averages, the counterfactual is the unweighted mean of the printed activity values. Every row falls within the kernel's tolerance, and the two closest cases are the anterior-posterior force mean (3.55, printed 3.5) and the joint-moment mean (1.225, printed 1.22). Each is exactly one half-unit from the printed value at its decimal, so the result sits on the tolerance boundary; it does not exceed it. The percentage rows are within the kernel's half-unit tolerance of their printed values; the joint-moment percentage (37.25, printed 37) lies 0.25 from its printed value, inside the 0.5 tolerance at zero decimals. No row needs a sensitivity threshold beyond the kernel's own tolerance.

The abstract values are consistent with Table 1. The joint-angle MAE of 4.5 degrees matches the rotations mean, and the joint-moment MAE of 1.2 percent bodyweight times height matches 1.22 at one decimal. The ground reaction force MAE of 6.2 percent bodyweight is not printed in any table; it is derived as the mean of the printed direction means 11.4, 3.5 and 3.8, which gives 6.23 and rounds to 6.2.

## Falsification Checks & Alternative Explanations

Three alternative explanations were considered for the age discrepancy: a different SD convention, a different range, and an integer-valued scale. The sample and population SD conventions both give MEAN_OUT_OF_BOUNDS, so the convention does not matter. An integer scale does not matter either, because the certificate fires on the mean before any distribution is constructed. A different range would require the printed text to describe a different sample, and the paper does not state one. The finding is therefore not reconciled by any benign alternative the paper leaves open.

For the Table 1 averages, the alternative explanations considered were a different weighting (equal weights, which the footnote supports, against any other weights, none of which are printed), a different rounding rule (half-up and half-even, which agree on all ten rows except the joint-moment mean, where 1.225 gives 1.22 under half-even and 1.23 under half-up), and a different denominator for the percentages (none is printed). The anterior-posterior force mean of 3.55 rounds to 3.6 under both rules, against a printed 3.5; the activity values are themselves rounded, so the true mean can lie just below 3.55. Under half-up rounding the joint-moment mean would be 1.23, against a printed 1.22; the kernel's tolerance accepts the printed value, so it is not sealed as a discrepancy. The footnote does not state a rounding rule, so this row is recorded as a boundary case rather than a finding.

The sprite check for the height rows was rerun under the two SD conventions, with the same result. Because the result depends on the integer-valued score model, it is not a deterministic finding for a continuous measure, and it was not sealed.

The paper's applications report statistical tests with n = 10 and p values controlled by the Benjamini-Hochberg procedure. Without the test statistics and the adjusted p values, the nhst kernel cannot test them, so the results are listed as untested. The supplementary tables (S1 Appendix Tables A and B, S2 to S4) were not retrieved, so any value that appears only there is unavailable.

## Limitations & Scope of Verdict

This verdict covers the printed text and Table 1 of the cached JATS XML for this article. The supplementary files and the six figures were not retrieved or read, so values that appear only in them were not tested. The raw validation and field-study data were not retrieved. The verdict rests on one sealed discrepancy in the participant description, which has no effect on the headline validation results, and on ten Table 1 averages that reproduce. The kernel's integer-valued score model is not suited to continuous measures, so the height and body-mass rows of the participant description were not sealed. The verdict is FINDING_CONFIRMED on the basis of the sealed age discrepancy, with a tier 2 severity and no effect on the headline result. The check count is eleven: ten reproducing and one discrepancy.
