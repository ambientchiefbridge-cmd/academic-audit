# Audit Report: Internalizing Symptoms in Developmental Dyslexia: A Comparison Between Primary and Secondary School

- Work ID: `educ-pmc7105858`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2020.00461`
- PMCID: `PMC7105858`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The target is a two-part study of self-reported internalizing symptoms in students with developmental dyslexia (DD) and matched controls. Experiment 1 uses the SAFA questionnaire in 234 students (169 controls and 65 DD students) attending primary or secondary school, with a clinical or school setting as a factor. Experiment 2 uses the CBCL/YSR, the Melbourne Decision Making Questionnaire and the Clipper test in an upper secondary technical school cohort of 95 students (51 controls and 44 DD students). The canonical source is the PMC JATS XML for PMC7105858, retained as `pmc_pmc7105858` and hashed in `source_snapshot.json`.

The printed tables audited are Table 1 (Experiment 1 sample), Table 2 (estimated marginal means and F values for the SAFA scales), Table 3 (percentages of clinically relevant scores), Table 4 (Experiment 2 descriptive statistics) and Table 5 (generalized linear model effects). The Supplementary Material, which the paper says contains the full SAFA subscale analyses and the MANOVA assumption checks, was not retrieved. No figure images were read.

## Audited Claims & Verbatim Quotes

The sample description in the Methods reads, as extracted from the source XML: "Participants The sample was composed of 234 subjects (127 male, 207 female) aged between 8 and 16 years. The control group (C) was composed of 169 students (90 males".

The Results give the F tests for the Experiment 1 model in the form "Somatic Symptoms: F (1,226) = 7.75; p = 0.006", and the sentence with the school-level somatic effect is quoted as: "secondary than in primary school [Depression: F (1,226) = 11.52; p = 0.001; partial η2 = 0.048; Somatic Symptoms: F (1,226) = 7.75; p = 0.006; partial η2 = 0.033]. Anxious symptoms were also higher in secondary school although not significantly".

The same sentence family reports "Somatic Symptoms: F (1,226) = 4.82; p = 0.028; partial η2 = 0.021]". The Table 2 row for somatic symptoms, with its legend, is quoted as: "50.0(1.9) 55.7(1.4); F = 1.2 53.1(1.6) 52.6(1.8); F = 6.3** Overall 51.9(0.7) 49.8(1.1) 54.0(1.0); F = 7.5** 50.3(0.9) 53.5(1.2); F = 4.8** *p < 0.05. **p < 0.01."

The Methods describe the model as: "Statistical Analysis First, a multivariate analysis of variance (MANOVA) was performed on Anxiety, Depression and Somatic Symptoms global scales, considered as dependent variables, using the".

## Deterministic Forensic Verification

Eight checks are sealed, and each is a kernel failure. Their verdicts are in the `checks` list of the bundle.

The first is a text-internal count. The sample is given as 234 subjects, split into 127 males and 207 females. The two sexes partition the sample, so the parts should sum to the total. They sum to 334. This is the check `chk-sample-sex-counts`, verdict CLAIM_CONSISTENCY_MISMATCH.

The second compares the school-level somatic F in Table 2 (7.5) with the text value (7.75, p = 0.006) for the same MANOVA effect, using the matched-claim comparison with the two printed decimal places. The gap is 0.25, and the combined half-unit tolerance is 0.055. This is the check `chk-t2-somatic-school-F`, verdict CLAIM_CONSISTENCY_MISMATCH.

The third is a recomputed p value. The kernel reproduces F(1,226) = 4.82 with p = 0.02915 (derived). Over the rounding bounds of F the p lies between 0.02907 and 0.02923, so the printed 0.028 is not reproduced. This is the check `chk-t-somatic-setting-p`, verdict MINOR_NHST_DRIFT.

The other five are significance stars in Table 2. The legend defines ** as p < 0.01. Each starred F was run through the nhst kernel with the printed degrees of freedom (1, 226) and the claim p < 0.01. All five return MINOR_NHST_DRIFT, and the text prints its own p for the same effect:

| Effect | Table 2 | Recomputed p (derived) | p in the text |
|---|---|---|---|
| Anxiety, group | 5.7** | 0.0178 | 0.018 |
| Depression, group | 5.1** | 0.0249 | 0.024 |
| Anxiety, group by school level | 6.0** | 0.0151 | 0.015 |
| Depression, setting | 6.4** | 0.0121 | 0.012 |
| Somatic symptoms, setting | 4.8** | 0.0295 | 0.028 |

Counts for the remaining checks are as follows. Table 2 and the text give twelve F values for the same model. The matched comparison was run on all twelve pairs: eleven agree within tolerance, and the somatic school pair is the sealed mismatch. Two of the eleven agree at the edge of tolerance (anxiety school-level 3.1 against 3.15, and depression setting 6.4 against 6.45, with a gap of 0.05 against 0.055). The twelve F-with-p pairs in the text were recomputed with the nhst kernel: eleven are consistent within rounding, and the somatic setting pair is the sealed drift. Table 3 gives eighteen count and percentage cells; the kernel reproduces all eighteen on the printed or derived denominators (61, 19, 108, 46, 169 and 65). The Table 1 sums are checked by hand: the sexes, groups, grades and settings add to the printed totals, and the weighted age means (11.17, 11.37, 9.64 and 12.05) reproduce from the group means and n values (derived).

Four Fisher p values are stated in the text. The p values of 1.00 for primary-school anxiety and 1.0 for secondary-school somatic symptoms, and p below .01 for secondary-school anxiety, reproduce by hand. The p value of 0.01 for secondary-school depression does not; see the falsification section.

For Table 4, the Experiment 2 IQ mean for the DD group (104.44, n = 44) is not possible as a mean of whole-number scores at that n; it is possible at n = 43, or at n = 44 if half points occur. The comprehension-test means at their implied n values are not possible under whole-number scores. Table 1 IQ means reproduce under the same assumption in all four cells (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each of the first three sealed checks has a single value that reconciles it with the rest of the paper. For the sample count, the female figure that makes the parts sum to 234 is 107. The Table 1 group counts give 79 females in the control group and 28 in the DD group, a total of 107 (derived). This agrees with 127 males and 234 participants, and it differs from the printed 207 by one digit.

For the somatic school-level F, the text value 7.75 gives p = 0.00583, which rounds to the printed 0.006. The printed 7.5 gives p = 0.00666, which rounds to 0.007. The value 7.8 is the value that rounds to the printed text F of 7.75 at one decimal. The kernel gap of 0.25 is larger than the combined half-unit tolerance of 0.055, so rounding of the printed values does not explain the difference.

For the somatic setting p value, the reconciling value is 0.029. The exact two-sided p at F = 4.82 is 0.02915 (derived), and the bounded range is 0.02907 to 0.02923 (derived). A one-sided p would be about half that value, and would not give 0.028. The decision at alpha = 0.05 is the same for the printed and recomputed p values.

The sensitivity of the headline is as follows. The discrepancies sit in a sample description, one marginal F in Table 2, the third decimal of one p value, and five stars in Table 2. For the stars, one star in place of two would match both the recomputed and the printed p values. The significance decision for each is unchanged at p < .05, so the headline direction of the Experiment 1 comparisons is not affected by any of them.

## Falsification Checks & Alternative Explanations

For the sample count, the alternative that the sample is larger (334) is ruled out, because the group sizes in Table 1 (169 and 65, totaling 234) and the setting counts (184 and 50, totaling 234, derived) both fit 234 and not 334. The alternative that the sexes overlap is not stated by the paper, and it is not consistent with the printed male total of 127 matching Table 1.

For the somatic F, the alternative that the table and text refer to different models is ruled out by the five other F values that agree within rounding for the same model. The star in Table 2 is consistent with either F, so the star does not settle which value is printed correctly. The p value given in the text matches F = 7.75 and not 7.5.

For the somatic setting p value, the alternative of a correction for multiple comparisons cannot produce a lower p, so it does not reproduce 0.028. The alternative that the p is one-sided is also ruled out, since an F test is two-sided and a one-sided value would be about 0.0146.

For the stars, a different legend or a different model was considered. The legend is printed directly under Table 2, and the F values match the text values for the same effects within rounding, so the p values in the text apply to the starred cells.

Unsealed item one: two further stars. F = 6.3 and F = 4.7 in the clinical-setting column for the DD group also carry **, but they have no matching sentence in the text and no printed degrees of freedom. At F(1,226) their p values would be about 0.013 and 0.031 (derived).

Unsealed item two: the secondary-school Fisher p for depression. The text gives p = 0.01 for DD 7 of 46 against controls 4 of 108. The two-sided Fisher p from these counts is 0.0173 (derived), which rounds to 0.02. The chi-square without continuity correction gives 0.011, which would round to 0.01, but the text names Fisher's exact test, so it is not the stated test. The non-case counts (104 and 39) depend on the group totals 108 and 46, which are not printed as single values, so the table cannot be bound to the source and the mismatch is not sealed.

Unsealed item three: Table 4 means. The DD IQ mean of 104.44 at n = 44 is impossible for whole-number scores, and it reproduces at n = 43, or at n = 44 with half-point scores. The paper says that raw scores were converted to standard scores. It does not say that these are whole numbers or whether a score is missing, so the result is not sealed. The comprehension-test means (4.93 at n = 51; 4.78 at n = 44) are impossible under whole-number scores. The scoring of that test is not stated, so those results are not sealed either.

Unsealed item four: the likelihood-ratio chi-square values in the generalized linear models (43.6, 55.7, 47.7 and 51.6). The degrees of freedom are not printed, so the p values cannot be recomputed. Table 5 gives unlabelled coefficients with stars and no test statistics, so no kernel check applies.

Three passing comparisons are recorded here without being sealed. The Fisher p values of 1.00 and 1.0 and below .01 reproduce by hand, and the Table 3 cells reproduce on derived denominators. Near-threshold agreements for anxiety school-level F (3.1 against 3.15) and depression setting F (6.4 against 6.45) were within the combined tolerance.

## Limitations & Scope of Verdict

The verdict covers the sealed discrepancies: the Methods sentence on sample counts, the somatic school-level F in Table 2, the somatic setting p value in the Results, and five significance stars in Table 2. It does not cover the paper's main conclusions about dyslexia and internalizing symptoms, which depend on the full model. The MANOVA model was not refitted, because the individual data are not reproduced in the source, and the paper says the data are available on request.

The outcomes are self-reported on the SAFA questionnaire, and the Experiment 2 sample is a single technical school in which most students are male. The Supplementary Material, which contains the SAFA subscale analyses and the assumption checks, was not retrieved, so statements that depend on it are not tested. No figure images were read. Every number in this report is either printed in the source, derived from printed values as stated, or read from a table cell.
