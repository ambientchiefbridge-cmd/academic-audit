# Audit Report: Sources and Changes in Medical Student Motivation: A Longitudinal Self-Determination Theory Analysis.

- Work ID: `psyc-pmc12967349`
- Track: `psych-behavior`
- DOI: `10.1177/23821205261431557`
- PMCID: `PMC12967349`
- Journal: Journal of medical education and curricular development

## Target Work & Canonical Source Anchors

The target is a single-institution, prospective repeated-measures survey of medical students at five timepoints (matriculation, 12, 18, 30 and 48 months), using the 18-item Work Extrinsic and Intrinsic Motivation Scale. The audited source is the PMC JATS full text (`pmc_pmc12967349`, retrieved from the NCBI efetch endpoint and cached locally). The checks in this bundle use only values printed in the article text and in Table 2: subscale means, standard deviations and N at each timepoint, the Methods scoring rule that each subscale is the mean of three items on a 7-point scale, and the Results P values for the External Regulation comparisons. The five printed N values are 600, 212, 323, 324 and 369. Their sum is 1828, which matches the total of 1828 surveys stated in the Results.

Figures 1 to 3 are image-only. No value was read from any figure for this bundle, so the figure-based means and confidence intervals are outside the scope of the checks. The supplemental files (sj-docx-1 and sj-pdf-2) were listed by the precheck but were not retrieved, so item-level responses and the omitted-item details are not available to this audit.

## Audited Claims & Verbatim Quotes

Three claims are audited. The first two are the printed subscale mean and standard deviation for External Regulation at 48 months (4.20, 1.46, N = 369) and for Intrinsic Motivation at matriculation (5.69, 0.88, N = 600). Both are tested against the three-item averaging rule stated in the Methods. The third is the Results statement that External Regulation increased from matriculation to 48 months at P < .0001, which is tested with a Welch t statistic that this audit derived from the printed summary values.

The Methods state that "Each subscale score was computed as the mean of its three constituent items and required at least 2 valid responses to generate a score." The Table 2 footnote states that "Each individual scale is on a 7-point Likert Scale." The Results state that External Regulation "increased significantly from matriculation (mean (SD): 3.68 (1.31)) to 18 months (4.20 (1.42), P < .0001)," and the remaining comparisons to 30 and 48 months are reported with the same P threshold. The Methods state that Welch's t-test was used for pairwise comparisons. Quotations are taken from the verified source locators in `proof.json`.

## Deterministic Forensic Verification

Check chk-1 (GRIMMER, External Regulation, 48 months) used the printed mean 4.20, printed SD 1.46, N = 369, three items per score and a 1 to 7 scale. Each respondent score is a multiple of one third, so the integer item-sum total K must satisfy 4.195 <= K/(3 x 369) < 4.205. This is derived from the printed two-decimal mean. The admissible integer sums are 4644 through 4654 (11 values). The check reports a feasible value, so no arithmetic impossibility is found.

Check chk-2 (GRIMMER, Intrinsic Motivation, matriculation) used the printed mean 5.69, printed SD 0.88, N = 600 and the same three-item rule. The admissible integer sums are 10233 through 10251 (19 values), derived in the same way from the printed mean. The check reports a feasible value.

Check chk-3 (NHST, Welch t) used a t statistic of 5.595 with 714.9 degrees of freedom. The statistic was derived by this audit from the printed means, SDs and Ns for External Regulation at matriculation (3.68, 1.31, N = 600) and at 48 months (4.20, 1.46, N = 369) with the Welch formula. The statistic is not printed in the article. The derived two-sided P value is approximately 3e-8, which is consistent with the printed P < .0001.

Values printed in the article were used for chk-1 and chk-2 directly. The chk-3 statistic is a derived value, and the check tests only whether the printed P threshold is consistent with that derived statistic. Derived values are labelled as derived throughout this report.

Four further arithmetic comparisons were computed and are reported here, but none is counted toward the verdict. First, the Methods define the Work Self-Determination Index as 3 x IM + 2 x INTEG + 1 x IDEN - 1 x INTRO - 2 x EXT - 3 x AMO. Applying this to the printed subscale means gives 15.32 at matriculation, 14.72 at 12 months, 12.15 at 18 months, 12.60 at 30 months and 13.58 at 48 months. The printed W-SDI values are 15.39, 14.64, 12.13, 12.50 and 13.59. Because the coefficients sum in absolute value to 12, rounding of the printed means alone permits a difference of at most 0.06. The differences at matriculation (+0.07), 12 months (-0.08) and 30 months (-0.10) fall outside that bound. Respondent-level missing items (described as under 2 percent per item) could make the composite and the subscale means use different respondent subsets, which would explain these differences. The article does not state this, so the difference is recorded as unresolved.

Second, the printed W-NSDM means are 3.19 and 3.16 at matriculation and 12 months. The mean of the printed INTRO, EXT and AMO values is 3.1833 and 3.1533 at those timepoints, which is outside the rounding bound of 0.005 for a mean of three rounded values.

Third, the Methods define W-SDM as IM + INTEG + IDEN and W-NSDM as INTRO + EXT + AMO, which are sums. The printed W-SDM values (for example 5.30 at matriculation) equal the mean of the three subscales (15.90 divided by 3), not the sum. The written formula and the printed scale therefore do not agree.

Fourth, the printed response rates are not reproducible from the printed N values with integer denominators at the printed precision for matriculation (73.29 percent with N = 600), 18 months (56.84 percent with N = 323) and 30 months (57.54 percent with N = 324). The rates for 12 months (53.5 percent, N = 212, denominator 396) and 48 months (64.74 percent, N = 369, denominator 570) can be reproduced. The denominators are not printed, and the N column may differ from the number of completed surveys, so this is recorded as unresolved.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow from the printed Table 2 values and the Methods scoring rule into the three checks. The admissible integer-sum intervals were computed under the three-item rule only: 11 values for chk-1 (4644 through 4654) and 19 values for chk-2 (10233 through 10251). The Methods also permit a two-item average for respondents with a missing item. The effect of that alternative on feasibility was not computed for this audit, so the GRIMMER results are stated under the three-item rule only.

For chk-3 the statistic is derived rather than printed, so the result depends on the Welch formula being the one the authors applied. A sensitivity recomputation over the rounding of the printed SDs was not performed for this audit. The printed Holm-adjusted P values cannot be reproduced without the family size, which the article does not state. The unadjusted Welch P value for the Amotivation comparison from matriculation to 30 months (t of about 3.46, df of about 502) is approximately 0.0006, while the printed value is P = .012. This is consistent with an adjustment, but the adjustment family is not stated, so the difference is recorded and not counted.

## Falsification Checks & Alternative Explanations

For the GRIMMER checks, the principal alternative explanation for any future mismatch would be missing item responses, which the article reports as under 2 percent per item and which the Methods accommodate by allowing scores from at least two valid items. The checks were run with the three-item rule, which is the stated scoring rule. The effect of two-item scoring for affected respondents was not computed. Each GRIMMER interval contains several integer sums (11 and 19 values), so a feasible outcome was the expected result and the checks have limited power to detect a mismatch. That limitation is part of the verdict scope.

For the derived Welch statistic in chk-3, the alternative explanation is that the article used a different test, a pooled variance or a model-based comparison. The Methods state that Welch's t-test was used, and the derived statistic is consistent with the printed P threshold under that test. The ANOVA omnibus F statistics are not printed, so the omnibus tests were not recomputed.

The unresolved differences in the W-SDI composite, in W-NSDM at two timepoints, in the W-SDM formula, and in the response rates have benign explanations that the article does not rule out, including respondent-level missingness, undisclosed denominators and differences in the subset used for each composite. None of these is an arithmetic impossibility, and none is counted toward the verdict. The Holm adjustment family and the Table S1 or S2 data were not available.

The composite, formula and response-rate differences are recorded as open questions for the authors, not as established defects.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the three checks above: two GRIMMER feasibility checks on printed means and SDs, and one derived Welch P-value consistency check. It does not assess the validity of the WEIMS instrument, the modified wording, the single-institution design, the handling of the omitted INTEG item from 2022 through 2024, the response-bias discussion, or the interpretation of the longitudinal trend. The figures were not used. The supplemental materials were not retrieved. Individual-level data were not available, so no check on respondent-level composites was possible.

The verdict does not state that the composite indices, the response rates or the Holm-adjusted P values are correct. Those are recorded above as unresolved. The scope is limited to whether the printed means, SDs, Ns and the stated P threshold are arithmetically consistent with one another and with the Methods scoring rule.
