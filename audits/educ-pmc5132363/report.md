# Audit Report: Fostering 21st-Century Evolutionary Reasoning: Teaching Tree Thinking to Introductory Biology Students

- Work ID: `educ-pmc5132363`
- Track: `education-policy`
- DOI: `10.1187/cbe.15-06-0127`
- PMCID: `PMC5132363`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The canonical source is one JATS XML record for PMC5132363, retrieved from the NCBI E-utilities endpoint. The source snapshot records SHA-256 `5f28f74bd3c4320f1424c5c6158b2df81fec3e56819ecdb43eaad390be714706` for that file. The article reports a quasi-experimental pretest and posttest study in a second-semester introductory biology course for science majors. Two course sections received a research-based tree-thinking instruction and two received business-as-usual instruction. Students completed the same 37-item tree-thinking assessment before and after instruction.

The printed enrolment is 135 students (66 business-as-usual and 69 experimental). The text states that 18 students who took only one test were excluded, leaving 55 and 62 students with complete data. The derived total of 117 matches the sample sizes printed in the chi-square footnotes. The precheck counted five tables, three figures and one supplementary file. The reference-integrity lookups returned HTTP 429 and were not completed.

Printed values are labelled as printed. Values labelled as derived were computed in this audit from printed counts, percentages or statistics. No value was read from a figure image, and no figure was used in any check.

## Audited Claims & Verbatim Quotes

Three claims were tested. The first is the demographic comparison in Table 2, where the sample is described as 55 business-as-usual and 62 experimental students, with major percentages printed to the nearest whole percent. The text supports the same group sizes with the sentence "We obtained complete data from 55 and 62 students in the business-as-usual and experimental conditions, respectively." The second and third claims are the printed F tests from the Results section. The text reports the condition main effect as "F (1, 115) = 9.03, p < 0.01" and the condition-by-time interaction as "F (1, 115) = 10.02, p < 0.01". The methods sentence that describes the analysis is "The ANOVA on the composite tree-thinking scores yielded significant main effects of condition and time of test".

The Table 2 footnote prints a chi-square for majors, "χ2 (3, N = 117) = 7.15, p > 0.06", and a chi-square for sex, "χ2 (1, N = 117) = 1.81, p > 0.15". These two footnotes are the only inferential tests on the demographic table.

## Deterministic Forensic Verification

Four checks were run and all four reproduce.

- Majors by condition (contingency). The eight printed percentages were recomputed from the counts 26, 20, 4 and 5 out of 55, and 16, 32, 3 and 11 out of 62. Each one reproduces at zero decimals (for example 26/55 = 47.3 percent, printed 47; 32/62 = 51.6 percent, printed 52). The chi-square test on the 2 x 4 table gives 7.15 on 3 degrees of freedom, p = 0.067 (derived), which is greater than the printed bound of 0.06.
- Sex by condition (contingency). The printed female percentages of 47 and 60 reproduce from 26 of 55 and 37 of 62. The uncorrected chi-square on the 2 x 2 table gives p = 0.179 (derived), which is greater than the printed bound of 0.15. This check is counted for its p value only.
- Condition main effect (nhst). The printed F(1, 115) = 9.03 gives p = 0.0033 (derived), consistent with the printed p < 0.01. The residual degrees of freedom of 115 equal 117 students minus 2 groups (derived).
- Condition-by-time interaction (nhst). The printed F(1, 115) = 10.02 gives p = 0.0020 (derived), consistent with the printed p < 0.01.

Two further printed statistics were checked and are consistent but not counted. The year-in-school F(1, 115) = 2.47 gives p = 0.119 (derived), consistent with the printed p > 0.10. The Table 5 composite gain for the experimental condition is printed as 1.16. The printed endpoints (1.59 and 2.76) give 1.17, but the rounding bounds of those endpoints allow a difference between 1.160 and 1.180, which includes 1.16.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The contingency checks depend on the counts. The percentages in Table 2 constrain each count to a single integer. For the business-as-usual group of 55, a printed 47 percent corresponds only to 26 students (25 would give 45.5 percent and 27 would give 49.1 percent), and the same uniqueness holds for every other cell in the table (derived). The reconstructed counts are therefore the only integers consistent with the printed percentages, and the majors chi-square is computed from them.

The F-test checks depend on the residual degrees of freedom. Using 115 gives p values of 0.0033 and 0.0020. At 113 residual degrees of freedom the same F values give p values of 0.0033 and 0.0020 (derived), so both would remain below 0.01. The decisions printed in the text are therefore not sensitive to a residual degrees-of-freedom change of this size.

The sensitivity of the sex chi-square to rounding is small. The derived value 1.8046 rounds to 1.80, not the printed 1.81. The derived value lies 0.0004 below the lower rounding bound of 1.805 for the printed 1.81. That gap is far smaller than the 0.2-point tolerance the audit rules apply to printed statistics, so it is not counted, and the p bound is unaffected.

## Falsification Checks & Alternative Explanations

Each check was a falsification attempt. A different reconstruction of the sex counts, a different residual degrees of freedom, or a different test statistic could each have produced a mismatch with the printed p bound. None did.

The most plausible alternative is that the printed percentages were rounded from counts that differ from those reconstructed here. The uniqueness argument above rules out this alternative for each cell individually, since each printed percentage admits only one integer count out of the stated denominator (derived). A second alternative is that the test footnotes refer to a different analysis than the printed table. The majors chi-square was reproduced on the table as printed, so this alternative is not supported.

Discrepancies seen but not counted, under the audit rules:

- Sex chi-square. The printed chi2 of 1.81 differs from the derived 1.8046 by less than one rounding unit. The p bound reproduces, so the difference is not counted.
- Composite pretest, experimental condition. The printed composite of 1.59 differs from the sum of the seven skill means (1.61). The rounding band on the seven means allows a sum from 1.575 to 1.645, which includes 1.59, so the difference is within rounding.
- Evolutionary sequence, pretest distribution. The text reports chi2(4, N = 114) = 74.68. No response counts are printed, so this statistic cannot be recomputed from the article.
- Cohen's d values of 0.59, 1.10 and 1.45 are printed. The standard deviations needed to recompute them are not printed, so they were not tested.
- Table 4 item counts. Both columns sum to 37 items as printed (derived). This is consistent and is not a discrepancy.

## Limitations & Scope of Verdict

The verdict rests on four checks: two contingency checks on the demographic table and two F-test checks on the condition effects. The checks test whether printed percentages, group sizes, chi-square p bounds and F-test p bounds are arithmetically consistent with each other. They do not test whether the instruction caused the gains, whether the assessment is valid, or whether the sample is representative.

No raw data, item-level responses or analysis code were available, and no supplementary file was used. The article's figures were not analysed. Reference-integrity lookups returned HTTP 429 and were not completed. The verdict describes only the checks listed in the proof bundle and does not assert that any other value in the article is correct or incorrect.
