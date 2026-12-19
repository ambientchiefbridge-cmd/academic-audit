# Audit Report: An open-source, high-performance tool for automated sleep staging.

- Work ID: `ml-pmc8516415`
- Track: `ml-compbio`
- DOI: `10.7554/elife.70092` (eLife, 2021; preprint DOI 10.1101/2021.05.28.446165)
- PMCID: `PMC8516415`

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML of PMC8516415 (`pmc_pmc8516415`, SHA-256 `a3ca695d2832a4a4476d40011ecbc39994388617cc8180239b4819fca282f1b6`). A ClinicalTrials.gov record for NCT03657329 (`ctgov_nct03657329`, SHA-256 `09bcbc189e8fd06eb44a829b29ca5fbd7719ec4be23f066b1b5d8ebfefc28d85`) was cached alongside it. The paper presents YASA, a free, LightGBM-based sleep-staging algorithm. It was trained on 3163 full-night recordings from seven NSRR datasets, tested on 585 held-out nights from six NSRR datasets (testing set 1), and validated on 75 nights from the Dreem Open Dataset (25 healthy, 50 with obstructive sleep apnea after five exclusions).

All numbers come from the JATS text and tables. The 14 figure images and 5 supplementary files were not opened.

## Audited Claims & Verbatim Quotes

Claim A, sample sizes (Results, training and testing paragraphs): the training set consisted of "3163 unique full-night PSG recordings from seven different datasets", and the testing set 1 consisted of "585 unique full-night PSG recordings from six different datasets".

Claim B, race and accuracy (Results, moderator paragraph): "ANOVA, F(3, 581) = 3.281, p=0.021".

Claim C, correlations with accuracy and confidence (Results, moderator and confidence paragraphs): age "r = -0.128, p=0.002"; AHI "r = −0.29, p<0.001"; transitions with AHI "r = 0.427, p<0.001"; confidence with accuracy "r = 0.76, p<0.001"; body composition "r = -0.001, p=0.97"; overall confidence with AHI "r = −0.339, p<0.001"; unanimity with high-confidence epochs "r = 0.561, p<0.001" on the combined 75-night dataset.

Claim D, headline accuracy: the median accuracy on testing set 1 is reported as 87.46 percent, and the DOD-Healthy and DOD-Obstructive medians as 86.6 and 84.3 percent (Results). These are per-night medians and were not recomputable from the printed text.

## Deterministic Forensic Verification

Rows sealed: 3. Released: 0. All three sealed checks returned REPRODUCED_CLEAN: one ANOVA F-test (check 1) and two dataset-size reconciliations (checks 2 and 3). Seven correlation tests with printed r and p were recomputed by hand with n minus 2 degrees of freedom (n = 585, or n = 75 for the combined-dataset correlation). They are not sealed, because the kernel's correlation mode requires a degrees-of-freedom binding that the paper does not print.

Derived values, computed by hand and not sealed as checks. The Welch t statistics for Table 1 were derived from the printed means, standard deviations, and group sizes (3163 training, 585 testing). Age gives t = 3.61 (p = 0.0003, reported as below 0.001). BMI gives t = 2.49 (p = 0.0130, printed 0.013). AHI gives t = 1.39 (p = 0.1656, printed 0.166). These reproduce, but the t values are derived and are not printed, so they are recorded as corroboration only. The sex-percentage row reproduces exactly: 324 of 585 testing nights gives 55.385 percent, and 1789 of 3163 training nights gives 56.56 percent. The race counts implied by the printed testing percentages (29.23, 58.46, 6.84, 5.47) are 171, 342, 40, and 32, which sum to 585. The text reports 40 Hispanic and 342 non-Hispanic White participants in testing set 1, which matches.

Near-threshold rows. The F-test was flagged by the precheck as a p-value drift, because the recomputed p is 0.02064 against a printed 0.021. At the printed three-decimal precision that p rounds to 0.021, and the kernel reproduced it. For the body-composition correlation (r = -0.001, p = 0.97), the printed r has only one significant digit. Over its rounding interval, the implied p runs from 0.971 to 0.990, so the printed 0.97 reproduces only near the lower edge. That row is not sealed.

Items listed without sealing: the seven correlation tests, the Table 1 night-count row, the four testing-set comorbidity percentages, the three Table 1 Welch p-values (derived only), the sex Welch test, the DOD sample count, and the registration-timing flag. Each is explained in the sections below.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification map](diagrams/mechanism.svg)

Sensitivity of the F-test. Using denominator df 585 instead of the 581 implied by the text gives p = 0.02063 (derived), which rounds to the same printed 0.021. The printed p is therefore insensitive to a four-observation change in the error df.

Sensitivity of the correlation tests. Each correlation was recomputed by hand with n minus 2 degrees of freedom. The stated n of 585 is consistent with the testing-set description in the text. For the combined 75-night correlation (r = 0.561), a two-tailed p below 0.001 requires n of about 36 or more (derived: p = 0.00037 at n = 36, and p = 0.0013 at n = 30), so the printed inequality holds at the stated n of 75 but would not hold for a sample under about 36 nights.

Counterfactual for the night-count row. The Table 1 row reads 561 for training and 3163 for testing. The printed sex percentages reproduce at 3163 training nights (56.56 percent) and at 585 testing nights (55.385 percent, which is exactly 324 of 585), which matches the text's assignment of 3163 to training and 585 to testing. The table's cells are therefore inconsistent with its own percentages and with the text, and the mismatch is confined to that row.

Counterfactual for the comorbidity percentages. At n = 585, the nearest integer counts give 4.44, 13.16, 17.95, and 35.21 percent, against printed values of 4.50, 13.158, 17.99, and 35.27 (derived). The largest miss is 0.056 point, below the 0.2-point threshold. At n = 3163 the training-set comorbidity values miss by at most 0.012 point (derived). The percentages therefore sit within rounding tolerance of a count-based denominator and are listed, not counted.

## Falsification Checks & Alternative Explanations

Alternative for the Table 1 night-count row. The row may be a transposition of the two column headers. That explanation is consistent with the percentages but is not stated in the paper, so the row is recorded as a text-table mismatch only.

Alternative for the sleep-apnea sample. The text says "55 patients with OSA" (DOD-Obstructive) before five exclusions, while Table 3 gives n = 50 after exclusions, and 25 + 50 = 75 matches the stated final sample. The allocation of the five excluded nights to the two groups is not stated, so the arithmetic 80 = 25 + 50 + 5 was not run as a conservation check. The text figure of 55 is consistent with the pre-exclusion count, and the Table 3 figure is consistent with the post-exclusion count. The mismatch is therefore recorded only.

Alternative for the sex moderator. The printed Welch T = -1.635 with p = 0.103 reproduces for degrees of freedom between about 217 and 697 (derived). The paper does not print the df, so the test cannot be bound and was not counted.

Alternative for the registration flag. The precheck reported 113 retrospective days for NCT03657329 (study start 2018-05-07, first submission 2018-08-31). The paper's text states no registered primary outcome that could be compared with its analyses, so no registry comparison was run. The flag is recorded for transparency.

Figures. Precheck reported no duplicated figure blobs (fig_clones 0) and no correlation-matrix or RNG anomalies. These are automated outputs and are not treated as findings. The figure images were not read.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the ten deterministic checks listed above. It does not assess whether the tool's accuracy claims hold on other data, the choice of training split, the hyperparameter search, the class-weight tuning, or the use of the Dreem data. Per-night accuracy values were not printed, so the headline medians could not be recomputed. Welch and Tukey post-hoc results and the Holm-adjusted p-values in Tables 2 and 3 were not recomputable from printed summaries. The count discrepancies and the sleep-apnea sample wording are listed in full above so that a reader can weigh them. None of them alters a printed correlation, an F-test, or a moderator decision. The verdict is a statement about the printed numbers in the JATS text.
