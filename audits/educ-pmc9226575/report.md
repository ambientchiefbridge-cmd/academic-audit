# Audit Report: Neural Correlates of Facial Emotion Recognition in Non-help-seeking University Students With Ultra-High Risk for Psychosis

- Work ID: `educ-pmc9226575`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.812208`
- PMCID: `PMC9226575`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The article reports a behavioural and fMRI study of facial emotion recognition in non-help-seeking students at ultra-high risk (NHS-UHR) for psychosis, compared with a control group (CG). Students were screened at Tongji University in two school-year cohorts using the PQ-16 or PQ-B, followed by the SIPS interview and the GAF. The final fMRI analysis included 44 participants: 21 NHS-UHR and 23 controls. The audited source is the PMC JATS XML record for PMC9226575, retrieved for this audit and anchored by its SHA-256 digest in the source snapshot. The article has two printed tables. Table 1 gives sociodemographic and SIPS/GAF summaries with F or chi-square statistics and p values. Table 2 lists whole-brain clusters with MNI coordinates, t values and p values. Figures 1 and 2 are cited; their image data were not retrieved, so no statistic printed only in a figure was tested. The paper reports no supplementary files in the retrieved record.

## Audited Claims & Verbatim Quotes

Table 1 prints, for age, "Age (year) 19.48 0.6 20.39 1.2 9.972 0.003 *", and the results text repeats the NHS-UHR and CG means and SDs as "NHS-UHR: M = 19.48, SD = 0.6; CG: M = 20.39, SD = 1.2; F = 9.972, p = 0.003, d = 0.976". The fMRI section gives the same two groups as "21 NHS-UHR (15 males, 6 females; M (age) = 19.48, SD = 0.13) and 23 controls (14 males, 9 females; age = 20.39, SD = 0.25)". The screening text states: "After the following SIPS interview, 29 participants met the criteria for being at UHR", and, one year later, "One participant was diagnosed with bipolar disorder, and nine other participants no longer presented ultra-high-risk symptoms. Only 10 participants still met the criteria for UHR status after the SIPS and participated in our fMRI experiment."

Table 1 also prints the gender row "Gender (M/F) 15/6 14/9 0.545 0.46", the handedness row "Handedness (R/L) 20/1 20/3 0.911 0.34", and the ethnicity row "Ethnicity (Han/another Chinese ethnicity) 18/3 19/4 6.95 0.224". The head-motion comparison reads "( t (df = 42) = -0.486, p = 0.63)". The correlation reads "( r = -0.459, p = 0.036)". The ANCOVA reads "[ F = 4.92, p = 0.03, effect size (η 2 ) = 0.11]", and the GAF comparisons read "t (df = 20) = 9.237; p < 0.001", "t (df = 20) = -5.64; p < 0.001" and "t (df = 20) = -6.94; p < 0.001". The sample statement reads "In total, 51 participants completed the fMRI experiment; four participants were excluded due to excessive head movement (≥3 mm)", and "three participants were excluded because of a low response rate".

## Deterministic Forensic Verification

Precheck reported no count-percentage leads and no estimate-CI leads, and its statistic scanner recorded zero statistics scanned. The tables and the body text were therefore read by hand, and every printed statistic was extracted. Eleven checks were sealed. Four are discrepancies and seven reproduce.

The four discrepancies are as follows. First, the age SD for the NHS-UHR group is 0.6 in Table 1 and the results text, but 0.13 in the fMRI section, for the same 21 participants and the same scale. Second, the age SD for the CG is 1.2 in Table 1 and the results text, but 0.25 in the fMRI section, for the same 23 participants. Both are sealed as matched-claim mismatches with the two locations. Third, the screening flow does not close: 29 minus 1 and minus 9 leaves 19, but the text reports 10 remaining. It is sealed as a supplement-conservation anomaly with the printed counts 29, 1, 9 and 10 and the declared exclusions, where the paper describes no exclusion that accounts for the 9-person gap. Fourth, the ethnicity row prints chi-square 6.95 and p = 0.224 for the 2 x 2 counts 18/3 and 19/4. Pearson chi-square without correction gives 0.079 (df = 1, p = 0.778), Yates gives p = 1.000, Fisher gives p = 1.000, and the likelihood-ratio form gives p = 0.778. None of these forms gives 0.224, so the printed p is sealed as a contingency margin impossibility.

The seven reproducing checks are as follows. The gender row 15/6 versus 14/9 reproduces the printed p of 0.46 with uncorrected Pearson chi-square (0.4605). The handedness row 20/1 versus 20/3 reproduces p = 0.34 (0.3399). The head-motion t of -0.486 with df = 42 gives p = 0.629, printed 0.63. The correlation r = -0.459 with df = 19 (N - 2 with N = 21) gives p = 0.0363, printed 0.036. The two F tests, age F = 9.972 and ANCOVA F = 4.92, are not sealed because their numerator degrees of freedom are not printed and cannot be bound to a printed token. By hand, they give p = 0.0029 with df (1, 42) and p = 0.0323 with df (1, 40), which agree with the printed 0.003 and 0.03. The three GAF one-sample t tests (9.237, -5.64, -6.94 with df = 20) each give p below 0.001. The mean, SD and n in the text GAF comparison reproduce the printed t values by hand: (75.38 - 57) / (9.119 / sqrt(21)) = 9.237, (75.38 - 86.6) / (9.119 / sqrt(21)) = -5.638 and (75.38 - 89.19) / (9.119 / sqrt(21)) = -6.940.

Checks run: 11 sealed checks, 4 discrepancies and 7 passes, with the count taken from the final verify output. Text-against-table comparisons were also made by hand: 3,121/4,040 = 77.3%, 3,498/4,364 = 80.2%, 1,364/3,498 = 39.0%, 16/1,364 = 1.2%, and 8,404 = 4,040 + 4,364 all reproduce. The Bonferroni threshold 0.05/12 = 0.0042 reproduces. The minimum detectable effect of d = 0.87 for n = 21 and 23 at alpha 0.05 and power 0.8 reproduces at 0.866 by hand with the noncentral t distribution.

Unsealed. The positive-symptom total in Table 1 is 6.95, but its five printed subscale means sum to 7.20 (2.00 + 1.86 + 0.67 + 2.29 + 0.38). With n = 21 the total 6.95 is consistent with integer scores (146/21), and the subscale means are each consistent with integer scores, but the subscale totals implied at n = 21 sum to 151, not 146. No kernel mode tests a total against a sum of subscale means, so this is listed as unsealed. The negative, disorganized and general subscales sum exactly to their printed totals (5.19, 2.62 and 3.57). The age effect size d = 0.976 is not testable: the printed SDs are rounded to one decimal, and the range of d over the rounding bounds is 0.891 to 1.006. The table-2 cluster p values are FWE-corrected, and the nhst kernel tests only unadjusted p values, so they were not tested. The figure data for Figure 1 (accuracy, sensitivity, specificity and reaction time) are not printed as numbers in the article, so those values were not tested. Figure 2 was not retrieved.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the age SDs, the text values equal the printed SDs divided by the square root of n: 0.6 / sqrt(21) = 0.131, which rounds to 0.13, and 1.2 / sqrt(23) = 0.250, which rounds to 0.25. A standard-error reading therefore reproduces both text values, but the paper labels them SD and does not state that they are standard errors. Because that reading is not a listed non-finding, both checks remain sealed as findings.

For the screening flow, the printed 10 is used consistently downstream: 10 + 14 = 24 NHS-UHR before fMRI exclusions, and 24 - 3 = 21, the printed NHS-UHR sample size. The unexplained 9-person gap therefore sits at the screening stage. If a further 9 participants had been removed at this stage without description, the printed 10 would follow; the text describes no such removal, so the gap is reported as unexplained rather than resolved.

For the ethnicity row, the printed pair chi-square 6.95 and p = 0.224 is reproduced by chi-square with 5 degrees of freedom (p = 0.2244). That would require six ethnic categories, but only two are printed. The printed two-category split cannot produce the statistic, and both p values are non-significant, so no decision flips.

## Falsification Checks & Alternative Explanations

For the age SD findings, the falsification tested whether the two sets of values describe the same sample. Both places give n = 21 and n = 23 for the same two groups and the same scale, so the matched context holds. The SE reading is recorded above and is not treated as a clearance.

For the screening flow, the falsification tested whether any exclusion described in the paper accounts for the 9-person gap. The paper describes the bipolar exclusion (1) and the nine participants who no longer met criteria (9), and it describes no further screening loss at that stage. The later exclusions (two dropouts for motivation, three for low response rate, four for head movement) are described at other stages and do not close this gap.

For the ethnicity finding, the falsification tested the Pearson, Yates, Fisher and likelihood-ratio forms. The paper names no test, so the rule requires that a finding be sealed when no form reproduces the printed p. The 5-degree-of-freedom explanation requires categories that are not printed, so it is not a benign alternative that the article supports.

The reproducing checks were tested with the degrees of freedom the paper prints or derives from a printed N. The correlation df of 19 was derived from N = 21, and the head-motion df of 42 is printed. The F tests were not sealed: the numerator df is not printed and the rules do not allow binding it to a printed token, and the ANCOVA denominator df of 40 would need a constant 4 that the article does not print.

## Limitations & Scope of Verdict

This verdict covers the text, Table 1 and Table 2 of the PMC JATS XML for PMC9226575. Figures 1 and 2 were cited but their image data were not retrieved, so no statistic printed only in a figure was tested. No supplementary files were retrieved. The raw behavioural and imaging data and the analysis scripts were not downloaded, so no recomputation from participant-level data was possible, and the whole-brain cluster statistics cannot be checked without the statistical maps.

The verdict is FINDING_CONFIRMED on four sealed discrepancies: two SD label conflicts, one screening-flow gap and one ethnicity p value that does not follow from the printed counts. The findings are limited to the printed values named here. They do not assess the design, the choice of tests, the interpretation of the fMRI results or the conclusions of the paper. The positive-symptom total and the age effect size are listed as unsealed because no kernel tests them deterministically at the printed precision.
