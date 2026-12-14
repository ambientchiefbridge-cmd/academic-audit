# Audit Report: Adaptation and Evaluation of A Child Version of the Attention Bias Questionnaire.

- Work ID: `psyc-pmc13814950`
- Track: `psych-behavior`
- DOI: `10.1007/s10862-026-10342-z`
- PMCID: `PMC13814950`
- Journal: Journal of psychopathology and behavioral assessment

## Target Work & Canonical Source Anchors

- `pmc_pmc13814950` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13814950&retmode=xml` (SHA-256: `390fad36141060ce55a6df85f644d727e2bb1d042e5aa7b30d6955b4dced7aec`)
- `ctgov_nct03932032` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03932032` (SHA-256: `c52c5101150a38543fe7e5bb5197fcb5b55071080696a0d728e5b9d26cc3d759`)

The paper reports two studies of a child self-report version of the Attention Bias Questionnaire (ABQ-C). Study 1 is a community sample of 265 children aged 10 to 14 (printed in the Participants section and Table 1). Two cases were excluded as outliers, and the concurrent-validity table uses N = 263 (printed, Table 4). Study 2 has N = 78 children aged 9 to 14, split into 39 clinic-referred and 39 community children (printed). The community subsample completed the ABQ-C a second time about 8 weeks later.

The paper has six tables and no figures (precheck figure count 0), so no value in this report was read from a figure image. Values are labelled P (printed in the paper) or D (derived by recomputation from printed values). The registry record NCT03932032 was retrieved as a canonical source; no registry outcome was compared against the paper.

## Audited Claims & Verbatim Quotes

- Study 2 clinic-referred and community groups differ on SCARED anxiety: "t (76) = 6.86, p < .001" (P).
- Two-factor CFA in Study 1: "χ 2 ( 26) = 73.33, RMSEA = 0.08" (P).
- One-factor alternative: "χ 2 ( 27) = 131.91, RMSEA = 0.12" (P).
- Satorra-Bentler difference between the two models: "ΔSB-χ²( 1 ) = 42.46, p = .000" (P).
- Convergent correlations in Table 5 with asterisked or stated p values: "(Engagement with Threat: p = .03; Difficulty to Disengage from Threat: p = .02)" (P); "( p = .01)" (P); "not significantly associated with total dwell time ( p = .05)" (P).
- Sample sizes: "Participants were 265 nonreferred children" (P); "Two cases were identified as outliers and excluded from analyses" (P); "( N = 263)" in the Table 4 header (P); "Participants were N = 78 children ages 9 to 14 years" (P); "Of the 78 participants, 39 (50%) were clinic-referred" (P).

## Deterministic Forensic Verification

Ten checks were run. All ten return REPRODUCED_CLEAN.

1. nhst, t, stat 6.86, df 76, two-tailed, printed p < .001. Recomputed p = 1.6e-09 (D). Consistent.
2. nhst, chi-square, stat 42.46, df 1, printed p < .001. Recomputed p = 7.2e-11 (D). Consistent. The printed statistic is the Satorra-Bentler scaled difference; only its p value was checked.
3. nhst, correlation r = 0.29 with df 75 (N = 77, the angry-happy sample after one outlier), printed p = .01. Recomputed p = 0.0105 (D). Consistent at two decimals.
4. nhst, r = -0.25, df 75, printed p = .03. Recomputed p = 0.0283 (D). Consistent.
5. nhst, r = -0.27, df 75, printed p = .02. Recomputed p = 0.0176 (D). Consistent.
6. nhst, r = 0.22, df 75, printed p = .05. Recomputed p = 0.0545 (D). Consistent. The unasterisked 0.22 cell in Table 5 matches a p value above .05.
7. SEM/CFA RMSEA, two-factor model: chi-square 73.33, df 26, N = 265, printed RMSEA 0.08. Recomputed RMSEA is 0.0830 with N - 1 and 0.0829 with N (D). The df of 26 matches the stated model: 45 unique covariances minus 19 free parameters (D). Consistent.
8. SEM/CFA RMSEA, one-factor model: chi-square 131.91, df 27, N = 265, printed RMSEA 0.12. Recomputed RMSEA is 0.1213 with N - 1 and 0.1211 with N (D). Consistent. The df of 27 matches 45 minus 18 free parameters (D).
9. Denominator conservation, Study 2: main-text N 78 against subgroup counts 39 and 39 with nothing declared missing. The subgroups sum to 78 (D). The sex figure of 37.2 percent male reproduces as 29 of 78 (D, 37.18 percent). The race percentages 62.8, 21.8, 9.0, 3.8 and 2.6 sum to 100.0 (P) and reproduce as counts 49, 17, 7, 3 and 2 summing to 78 (D).
10. Denominator conservation, Study 1: main-text N 265 against an analysed N of 263 in Table 4, with 2 declared exclusions. 263 + 2 = 265 (D). Consistent.

Substantive checks in this bundle: ten, all of them recomputed p values, RMSEA values, or sample-count reconciliations.

Discrepancies seen but not counted. Each is either below the 0.2-point threshold or has an alternative explanation the paper does not rule out.

- Table 3, SCARED total in Study 2: printed mean 27.64 and SD 17.56. The subgroup means 38.48 and 16.85 with equal n = 39 give a derived pooled mean of 27.665 (D), with rounding bounds [27.66, 27.67]. The derived pooled SD is in [17.525, 17.539] (D). The misses are 0.02 each.
- Study 2 group t: from the printed means and SDs, the derived t(76) lies in [6.899, 6.910] (D). The printed 6.86 misses by about 0.04. The p less than .001 decision is unchanged.
- GRIM: a clinic-referred SCARED mean of 38.48 with n = 39 has no integer total that rounds to it. The nearest feasible means are 38.462 and 38.487 (D). The 38.487 value differs from the printed value by 0.007, inside 2 times the half-unit at two decimals (0.01).
- Implied clinic-referred mean: the printed total mean 27.64 and the community sum of 657 (from 16.85 x 39) imply a clinic-referred mean of 38.44 (D), against the printed 38.48. The difference is 0.04.
- Table 3, first fixation dwell time for disgust: the printed range maximum is 8778.00 ms. The methods state that each matrix stayed on screen for 6000 ms and that dwell is averaged across matrices, so an average cannot exceed 6000 ms. A single value of 8778 would also raise the SD to at least about 964 (D), against the printed 140.79. This reads as a single range cell that the other cells contradict.
- Study 1 race percentages (78.9, 13.2, 3.0, 1.5, 7.9 and 1.9) sum to 106.4 (D). The paper does not state whether the categories allow more than one selection.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed values to the verdict. Each check takes one printed statistic and its printed inputs, recomputes the value, and compares it with the printed figure.

Sample-size sensitivity for the correlation p values. Using N = 77, the recomputed p values for rows 3 to 6 are 0.0105, 0.0283, 0.0176 and 0.0545 (D). Using N = 78 they are 0.0100, 0.0273, 0.0168 and 0.0529 (D). Using N = 76 they are 0.0110, 0.0294, 0.0183 and 0.0562 (D). Under the kernel's two-decimal rule, a printed p is consistent when the derived value lies within 0.005 of it. The N = 76 value for row 6 (0.0562) lies outside that band for the printed .05, so that row reproduces only with N = 77 or N = 78. The other rows reproduce under all three denominators.

RMSEA sensitivity. With N = 263 instead of 265, the recomputed RMSEA values are 0.0833 (two-factor) and 0.1218 (one-factor) (D). Both still round to the printed values. A printed RMSEA would be flagged by the kernel only if the derived value differed by more than 0.015, which would require a derived value below 0.065 or above 0.095 for the two-factor model.

Mean and SD sensitivity. Across the rounding bounds of the four printed Study 2 subgroup values, the derived t varies between 6.899 and 6.910 (D), and the derived pooled SD between 17.525 and 17.539 (D). Neither range reaches the printed values. Given the 0.2-point rule, none of these gaps is a finding.

## Falsification Checks & Alternative Explanations

- Denominator for the correlations. The paper states one outlier for the angry-happy trials, which gives N = 77 and df = 75. The alternatives N = 78 and N = 76 were tested in the sensitivity section above. Only N = 76 breaks a printed value (row 6).
- Satorra-Bentler test. The test uses scaled robust chi-square values that the paper does not print in full, so the scaling factors cannot be recomputed. The difference of the printed chi-square values (131.91 minus 73.33 = 58.58 (D)) does not equal the printed 42.46. This is consistent with a scaled test and was not counted.
- Estimator. The CFA used MLR with robust standard errors. The RMSEA checks used the printed chi-square as if it were the value entering the RMSEA formula. Both possibilities give printed values under the two denominators tested.
- Race categories. The Study 1 total of 106.4 percent is consistent with multi-select reporting, which the paper does not describe. The item was not counted.
- Whole-row duplication. No row in Tables 2 to 6 repeats another row's full value tuple. No cloned-tuple finding was considered.
- Registry timing. The precheck found that the NCT03932032 record was first submitted (2019-04-26) before its start date (2019-07-01), and that the last update was 252 days after the primary completion date (2026-01-15). These are registry metadata, not verdict inputs. No outcome comparison was made, and the timing was not assessed further.
- Quantities not recomputed. CFI, SRMR, the coefficient omega values, and the correlation between the two factors (0.75, with no printed standard error) cannot be recomputed from printed values. The test-retest correlations of 0.59 and 0.53 (n = 39) imply t values of 4.44 and 3.80 (D), which correspond to the printed p less than .001. This hand check was not sealed as a check.
- Reference lookup. The reference integrity lookup returned HTTP 429 and checked zero references. Citation integrity was not evaluated.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the JATS text and tables only. Raw data were not available. The supplement (one file listed by the precheck, including Tables S1 and S2 that the text cites) was not analysed. The ten checks cover p values, RMSEA values, and sample-count reconciliations. The Table 3 descriptive values were checked only for internal consistency against the subgroup values, and the discrepancies listed above are below the threshold for counted findings.

REPRODUCED_CLEAN here means that the ten printed values reproduce under the stated analyses. It does not assess the measurement model, the choice of analyses, the adequacy of the sample sizes, or the validity of the scale.
