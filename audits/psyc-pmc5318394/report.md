# Audit Report: Evaluation of Field Map and Nonlinear Registration Methods for Correction of Susceptibility Artifacts in Diffusion MRI.

- Work ID: `psyc-pmc5318394`
- Track: `psych-behavior`
- DOI: `10.3389/fninf.2017.00017`
- PMCID: `PMC5318394`
- Journal: Frontiers in neuroinformatics

## Target Work & Canonical Source Anchors

- `pmc_pmc5318394` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5318394&retmode=xml` (SHA-256: `e3c4ed44c24268ab7e867595bb8fb630da9da469347782ae3f8de2895359c86c`)

The target is a 2017 methods article that compares no unwarping, field map unwarping, and nonlinear registration unwarping for diffusion MRI, scored by mutual information and by test-retest reliability after Tract-Based Spatial Statistics. It uses two datasets. The Udall dataset has 23 Parkinson's patients and 16 controls, so N = 39, with 16 females. The Boekel dataset has 32 undergraduate students, with 17 females. The cached JATS XML contains three tables and five figures. The precheck flagged one supplement reference and one linked code repository (danjonpeterson/dti_preproc). Neither the supplement nor the repository was fetched or executed, and no value in this audit depends on them. The five figures were not used for any value.

## Audited Claims & Verbatim Quotes

The methods describe the motion comparisons in these words: "We compared the mean absolute RMS displacement and mean relative RMS displacement across time points and studies using paired sample t-tests." The Results report that for Udall the relative RMS displacement comparison across two time points gave "t(38) = 0.82, p = 0.42." For Boekel the same comparison gave "t(31) = 0.45, p = 0.66."

The demographics paragraph states: "We conducted an independent-sample t-test to compare the ages of Udall and Boekel participants." It reports "t(69) = 21.76, p < 0.001."

The sex comparison is described as: "We used a Chi-square test to compare the percentage of males in each group." It reports "X2(1,N = 71) = 1.03, p = 0.31."

Table 1 prints N = 39 and 32, and sex counts of 23 (59%) and 15 (47%).

Four printed cells were selected for verification: the Udall relative-motion t test, the Boekel relative-motion t test, the age t test, and the sex chi-square with its counts. The mutual-information t tests reported in the Results (for example t(63) = 2.88, p = 0.005) were examined but not selected, for the reasons given in the falsification section.

## Deterministic Forensic Verification

Each reported test statistic was converted to a two-sided p-value using its printed degrees of freedom. The audit then compared that value with the printed p at the printed precision. Where the printed statistic is rounded, the audit also computed the range of p-values across the rounding interval of the statistic.

Check 1, Udall relative RMS motion, t(38) = 0.82, printed p = 0.42. The recomputed two-sided p is 0.417. Across the rounding interval 0.815 to 0.825, p runs from 0.415 to 0.420, so the printed 0.42 is reproduced across the whole interval. Verdict: REPRODUCED_CLEAN.

Check 2, Boekel relative RMS motion, t(31) = 0.45, printed p = 0.66. The recomputed two-sided p is 0.656. Across the interval 0.445 to 0.455, p runs from 0.652 to 0.659. Verdict: REPRODUCED_CLEAN.

Check 3, age comparison, t(69) = 21.76, printed p < 0.001. The recomputed two-sided p is about 1.3 times 10 to the minus 32. A pooled-variance t statistic recomputed from the printed means and standard deviations (64.59 and 10.53 for 39 Udall participants; 22.50 and 3.22 for 32 Boekel participants) is 21.77. Rounding of those four printed summary values gives a range of 21.750 to 21.784, which contains the printed 21.76. Verdict: REPRODUCED_CLEAN.

Check 4, sex chi-square, X2(1, N = 71) = 1.03, printed p = 0.31. The uncorrected Pearson statistic from the 2 by 2 table (Udall 23 males and 16 females; Boekel 15 males and 17 females) is 1.034, with p 0.309. The Yates-corrected statistic is 0.605 with p 0.437, which does not match the printed value, so the printed statistic is the uncorrected one. The printed percentages 59 and 47 follow from 23 of 39 (58.97 percent) and 15 of 32 (46.88 percent). Verdict: REPRODUCED_CLEAN.

Four checks were verified clean. No check produced an arithmetic impossibility, so no defect verdict is asserted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the analysis flow as the paper reports it. Unwarping method is the input, mutual information and test-retest reliability are the two outcome measures, and the motion t tests are a separate set of comparisons on the two datasets. The diagram does not model the datasets causally.

For the Udall relative-motion test, the printed p of 0.42 would reach 0.05 only if the statistic were about 2.02 at 38 degrees of freedom. The printed statistic is 0.82, so the result is not sensitive to rounding. The Boekel relative-motion test is likewise insensitive, since its statistic would need to be about 2.04 to reach 0.05 at 31 degrees of freedom. Rounding moves the reproduced p by less than 0.01 in both cases.

The age test and the chi-square test are far from any threshold. The chi-square p-value is sensitive to the choice of continuity correction (0.309 uncorrected against 0.437 corrected), and the printed value matches the uncorrected version. That choice is a reproduced fact, not a sensitivity concern about the verdict.

## Falsification Checks & Alternative Explanations

The motion and age tests were checked against the methods sentence that names a paired or independent t test, so the test family used is stated in the text. The chi-square test is named in the methods. The mutual-information t tests were not selected as checks, because the methods do not say which test produced t(77) and t(63), and because the mutual-information comparisons are not described in the statistics section. Their p-values are consistent with their printed magnitudes (for example t(63) = 2.88 gives p 0.0054, printed 0.005), but the test itself was not identified.

Several further observations were derived from the printed text and tables and are reported without being counted. First, the degrees of freedom for the mutual-information tests (77 for Udall, 63 for Boekel) equal twice the number of participants minus one, and the between-dataset motion tests (df 140) equal twice 71 minus 2. This pattern implies that the two sessions per participant were treated as separate observations. The methods do not state how repeated sessions were combined, and the audit cannot determine whether the independence assumption holds. Second, the signs of the printed t statistics do not follow one convention. The text says that no unwarping is better than nonlinear registration (t(77) = 17.14, positive) and that field map unwarping is better than no unwarping (t(77) = -4.15, negative), even though Table 2 shows field map mutual information 0.48 against 0.47 for no unwarping for Udall. The sign convention is not stated. Third, the Boekel dataset is described as drawn from a previous 43-participant study with two subjects omitted, which implies 41 participants, while the analysed sample is 32. The text does not describe the other exclusions. Fourth, Table 2 prints identical Boekel means of 0.39 for no unwarping and field map unwarping, while the text reports a significant difference between them (t(63) = 2.88). The difference is not visible at the printed precision.

None of these observations establishes a defect in the printed test statistics that were checked. They are recorded so that a reader can compare the analysis description with the source.

## Limitations & Scope of Verdict

The verdict covers four selected printed test results and the Table 1 sex counts. The audit did not have the voxel-level data, so the Pearson correlations, intraclass correlations, Mann-Whitney U tests, and the permutation-based paired t tests on FA difference maps in Table 3 and the Results could not be recomputed. The mutual-information means in Table 2 are not enough to reproduce the paired t statistics without the per-participant differences.

The supplement and the linked code repository were not fetched or run, so no conclusion is drawn about the implementation. The five figures were not read, and no value was taken from them. The reference retraction lookup returned an HTTP 400 error, so no reference retraction status was checked.

The verdict of REPRODUCED_CLEAN therefore means only that the four selected printed statistics are arithmetically consistent with their printed p-values and sample sizes. It does not address whether the sample is representative, whether the unwarping methods are correctly implemented, or whether the repeated-session data were analysed with appropriate independence assumptions.
