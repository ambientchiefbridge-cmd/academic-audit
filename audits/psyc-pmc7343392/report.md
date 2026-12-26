# Audit Report: Dynamic behavior of the locus coeruleus during arousal-related memory processing in a multi-modal 7T fMRI paradigm.

- Work ID: `psyc-pmc7343392`
- Track: `psych-behavior`
- DOI: `10.7554/elife.52059`
- PMCID: `PMC7343392`
- Journal: eLife

## Target Work & Canonical Source Anchors

- `pmc_pmc7343392` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7343392&retmode=xml` (SHA-256: `dee148aebbb25803704fd14d52adff1dded753c8b53c0b24b8169df815105a48`)

The source is the PMC JATS XML for PMC7343392. The paper reports 7T fMRI, salivary alpha-amylase and heart-rate measurements from 27 young adults during an emotional face-name memory task. Its analyses use paired tests, robust regression, linear mixed-effects models, repeated-measures correlations and coherence analyses. The audit compares the results text with Table 1, and recomputes the p values that the printed statistics and degrees of freedom allow. Supplementary files were not retrieved, so the supplementary p values are outside this audit. Figure panels were read through their captions only, and no value taken from a figure image is used in any sealed check.

## Audited Claims & Verbatim Quotes

The audited claims are the behavioural recognition and recollection results (Table 1 and the recognition paragraph), the recognition response-bias tests, the repeated-measures correlations linking LC variability and coherence to heart-rate variability and alpha-amylase change, and the mixed-model contrasts for coherence and alpha-amylase.

The sealed quotes are the following. The results text reads "(Median = 13.63% (IQR = 9.09, 22.78); Figure 2B)". Table 1 reads "Recognition False Alarm Rate (New faces) 22.73 (18.18, 34.09) 13.64 (9.09, 22.73)". The response-bias sentence reads "(t(27)=2.49, p-value=0.019, Figure 2C)". The LC structure sentence reads "caudal (r = 0.43, p=0.034) parts of the LC, not rostral (r = 0.37, p=0.074)", and the Figure 8 caption reads "caudal (r = 0.523; p-value=0.034)" and "LC rostral (r = 0.523; p-value=0.074)". The misclassification sentence reads "(t(27)=5.34, p-value<0.001, Figure 2B)".

The methods statements that govern the unsealed rows are "All p-values were two-sided", "these results were corrected with the Tukey's test" (for contrasts for interactions within the linear mixed-effects models) and "Separate models, including correlations and regressions, were corrected for multiple comparisons using the False Discovery rate (FDR)-approach."

## Deterministic Forensic Verification

Seven checks were sealed. Five fail: chk-1, chk-4 and chk-5 are matched-value comparisons, and chk-6 and chk-7 are interval checks. Two pass: chk-2 and chk-3 are paired t-test p values.

The rows run were as follows. Eight median and IQR sets in the recognition paragraph were compared with Table 1 at printed precision. Five agree exactly or after conversion of the recollection proportions (0.5 (0.43, 0.54) against 50 (43.43, 54.01), and 0.45 (0.38, 0.59) against 44.83 (37.97, 58.77)). Two agree within the 0.01 tolerance of two-decimal values, at 67.79 against 67.78 and 18.19 against 18.18. One set fails at its upper bound: the text prints 22.78 and Table 1 prints 22.73 (chk-1). Twelve Wilcoxon Z and p pairs were recomputed with the normal approximation. Ten agree at printed precision, and two do not (Z = -3.16 with printed p below 0.001, approximate p 0.0016; Z = -0.43 with printed p 0.68, approximate p 0.667). Thirteen mixed-model and regression t and p pairs were recomputed from the printed df. Five agree, and eight do not, by factors of about 2 to 30 over the unadjusted value. Twelve repeated-measures correlations were recomputed from the printed r and df. All twelve reproduce within rounding. One Pearson correlation (r = 0.452, N = 18) reproduces (p between 0.0594 and 0.0600, printed 0.059). Two sex contrasts and two robust-regression statistics were also reviewed. The first sex contrast (z = 1.18, p = 0.24) reproduces. The sex-by-valence contrast (z = 0.91, p = 0.91) does not. The robust-regression statistics have no printed df. Two paired t-tests (t(27) = 2.49 and 5.34) were sealed.

Sealed checks. chk-1 is a claim_consistency check in matched mode, with the text value 22.78 and the Table 1 value 22.73. The gap is 0.05, and the matched tolerance is 0.01. chk-2 recomputes p = 0.019 from t(27) = 2.49, and it reproduces. chk-3 recomputes p below 0.001 from t(27) = 5.34, and it reproduces. chk-4 and chk-5 compare the segment correlations. The text prints r = 0.43 (caudal) and r = 0.37 (rostral), while the Figure 8 caption prints r = 0.523 for the caudal, medial and rostral segments alike, with p values of 0.034, 0.009 and 0.074. With N = 24, r = 0.523 gives p of about 0.009, so the caption value fits only the medial segment. chk-6 and chk-7 test whether an estimate lies inside its printed interval. Figure 5 supplement 1F prints -0.05 with [-0.38, -0.29], and supplement 3F prints 0.199 with [-0.14, -0.5]. Neither interval contains its estimate, and both would if the second limit were positive. The t-test checks use two tails, as the methods state. With df 26 the first p is 0.0195, which also rounds to 0.019, so the printed p does not distinguish the two df values.

The printed df of 27 for the paired tests is itself a point to note. A paired test on 27 pairs has df 26, and the stated sample is 27 participants. The behavioural sample size is not stated separately from the fMRI sample. The printed p values cannot decide between the two df values, so this observation is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The derived gap for chk-1 lies between 0.040 and 0.060 at printed precision. The lower bound is 22.775 minus 22.735. The upper bound is 22.785 minus 22.725. The matched tolerance for two-decimal values is 0.005 on each side, so 0.010 in total. Every value inside the printed rounding leaves the gap outside tolerance. The mismatch would close if the second decimal were changed by one digit in either print (3 to 8, or 8 to 3), which the diagram shows. Nothing in the paper distinguishes the two values, so the mismatch is recorded without assigning it to either print.

The sealed t-test checks have a sensitivity of their own. A change of the printed p from 0.019 to 0.020 would fall outside the rounding of the recomputed p, so the printed value is the one that matches the printed t and df. Table 1 also prints a neutral correct-rejection range of 77.27 to 90.91, whose complement is 9.09 to 22.73, so the table is internally consistent at 22.73. The overall headline of the paper does not depend on chk-1, because no test result in the paper is computed from the neutral false-alarm upper IQR bound.

## Falsification Checks & Alternative Explanations

For chk-1, a different percentile algorithm could change an IQR bound, but it cannot produce two different printed values for the same neutral-face quantity in one paper. The paper states no subset, footnote or alternative denominator for either value. A lower-bound or median difference of 0.01 falls inside the rounding tolerance and is not counted.

For chk-4 and chk-5, the text and the caption print the same p value for each segment, so a different sample or model does not explain the two correlations. For chk-6 and chk-7, the methods describe bootstrapped correlations. A bootstrap interval can be asymmetric, but one that excludes zero does not fit a printed p of 0.773 or 0.246, and an upper limit cannot lie below the lower limit.

The unsealed rows, with reasons, are as follows. The text prints one correlation as r = 602; read as 0.602 with N = 18 it gives the printed p of 0.008. The correlation r = 0.506 with N = 24 gives an unadjusted p of 0.012 against a printed 0.019, and FDR correction may apply. The Wilcoxon p values for Z = -3.16 and Z = -0.43 do not reproduce under the normal approximation. The paper names the Wilcoxon signed-rank test but does not say whether its p values are exact or asymptotic, so the discrepancy cannot be assigned to a specific test. The mixed-model and regression p values exceed their unadjusted values by factors of about 2 to 30. The methods state Tukey correction for contrasts within the mixed models and FDR correction for correlations and regressions, and the family size for those corrections is not reported, so the adjusted values cannot be recomputed. The repeated-measures correlations all reproduce from their printed r and df, which is the unadjusted calculation. The methods state FDR correction for correlations, so the printed values and the stated method do not agree, and the adjustment cannot be reproduced without the family of tests. The printed df for these correlations (34, 35, 38 and 63) also differ between analyses that the captions describe with the same N and observation counts, and the paper states no df rule. The sex-by-valence z of 0.91 would give p of about 0.36 unadjusted, against a printed 0.91. Its model is not named, so an adjustment may apply. The robust-regression statistics have no printed df.

Text and table values that agree only within rounding are not findings. These are the 67.79 and 67.78 pair, the 18.19 and 18.18 pair, and the 13.63 and 13.64 median. The recollection proportions in the text (0.50, 0.45) agree with the percentages in Table 1 after conversion.

## Limitations & Scope of Verdict

The verdict covers the printed values in the PMC XML, the two Table 1 entries cited, and the statistics printed in the results text and figure captions. The verdict does not cover the supplementary tables, the raw fMRI or physiological data, or any value read from a figure image. The five sealed discrepancies are printed values recorded at tier 2 with no headline impact. The sealed pass checks are two paired t-tests. The unsealed rows are listed above with their reasons, and none of them is treated as cleared. The remaining verdict depends on the supplementary p values, which were not retrieved, and on the adjustment family that the paper does not report.
