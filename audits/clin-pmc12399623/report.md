# Audit Report: Novel multimodal mechanical stimulation is superior to TENS to treat and prevent chronic low back pain: a randomized controlled trial.

- Work ID: `clin-pmc12399623`
- Track: `clinical-trials`
- DOI: `10.3389/fpain.2025.1625420`
- PMCID: `PMC12399623`
- Journal: Frontiers in pain research (Lausanne, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc12399623` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12399623&retmode=xml` (SHA-256: `6bf6133a92717c99e3877e633ed2b0e90acfa6799637405d1e71f8fa0a4b0d1b`)
- `ctgov_nct04494698` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04494698` (SHA-256: `3c8a92f30d3acfc508eb163c805f70029ed7a2ff4c157ab8f4ceb17f74dac806`)

The target is a two-arm randomized trial of a multimodal mechanical stimulation device (M-Stim) added to usual care, compared with a 4-lead TENS unit, in chiropractic patients with moderate-to-severe low back pain. The Results state that 160 participants were enrolled and 159 were eligible, with 87 in the M-Stim arm and 72 in the TENS arm. Table 1 reports n = 159 for the total and the two arms. Participants were stratified into acute and chronic cohorts, with 3-month and 6-month follow-up. The publication date printed in the source record is 2025. The registry record NCT04494698 is linked from the article.

The audit relies on the JATS full text and the ClinicalTrials.gov record. Figures were not analysed. Supplementary Materials S1 to S7 were not part of the cached source, so supplementary tables are outside this audit.

## Audited Claims & Verbatim Quotes

The central disability claim is that significantly more M-Stim participants achieved an improvement of more than one standard deviation, reported as 27 of 65 versus 15 of 50 with p = 0.05 (Table 2 and the Results text). The Analysis section states that relative risks were computed with chi-squared tests or Fisher's exact test for small cells, and that comparison statistics were two-tailed at .05. The Results text reads: "Significantly more M-Stim subjects had >1 standard deviation of improvement (27/65 versus 15/50) p = 0.05 ( Table 2 )." The Table 2 footnote attached to that row reads "RR = 0.73 [95% CI 0.53–1.00] p = 0.05." The same Results paragraph gives the pain-duration comparison as "12/32 reaching average pain compared to 4/27 using TENS [RR 0.73 (95%CI 0.54, 1) p = 0.051]".

Additional checked statements are the Table 1 race counts (106, 23, 10, 9 and 11 summing to 159), the Table 1 age and BMI summary statistics for the two arms and the total, and the Table 2 change-from-baseline comparison at week 13 in the integrated intractable subgroup (52.5 [7.5] versus 59.0 [8.2], printed p = 0.02).

## Deterministic Forensic Verification

Printed values are the counts, p values, means and standard deviations that appear in the article. Derived values are computed by the audit from those printed values. No values were read off a figure image.

Four checks are counted (chk-2 to chk-5), and all four reproduce. The 27 of 65 versus 15 of 50 comparison is described first because it is the most consequential discrepancy, but it is not counted, for the reason given under the falsification section.

Uncounted discrepancy (27 of 65 versus 15 of 50). The printed p is 0.05, which the article presents as significant. Derived two-sided p values are 0.203 for an uncorrected chi-squared test, 0.281 with Yates continuity correction, and 0.243 for Fisher's exact test. The one-sided values are 0.101 (chi-squared) and 0.140 (Fisher). A Wald log-relative-risk computed from the same counts gives RR = 0.722 (TENS over M-Stim), with 95% CI 0.433 to 1.206 and p = 0.213. The printed RR is 0.73 with CI 0.53 to 1.00. The CI width implies a standard error of 0.162 on the log scale, while the printed counts imply 0.261. The printed p therefore does not match the disclosed tests or the Wald method, and the printed significance statement does not follow from the counts.

Check chk-2 (nhst, t from summary statistics, REPRODUCED_CLEAN). For the integrated intractable week-13 comparison, the Welch t computed from 52.5 (SD 7.5, n = 19) and 59.0 (SD 8.2, n = 18) is 2.51 with 34.3 degrees of freedom, giving p = 0.017. A pooled-variance t gives 2.52 on 35 degrees of freedom and p = 0.017. Both round to the printed 0.02. The check is substantive for the summary-statistic t-test that the Analysis section names.

Check chk-3 (supplement_conservation, denominator_conservation, REPRODUCED_CLEAN). The race categories 106, 23, 10, 9 and 11 sum to 159 with no declared exclusions. The derived percentages are 66.67, 14.47, 6.29, 5.66 and 6.92, matching the printed values.

Check chk-4 (table_ratio_and_subgroup, age, REPRODUCED_CLEAN). Pooling the arm values (87 at 40.85 with SD 11.97; 72 at 44.67 with SD 12.47) gives a weighted mean of 42.5798, matching the printed 42.58, and a pooled sample SD of 12.3087, matching the printed 12.31.

Check chk-5 (table_ratio_and_subgroup, BMI, REPRODUCED_CLEAN). Pooling 87 at 29.88 (SD 5.22) and 72 at 32.04 (SD 7.05) gives 30.8581, matching the printed 30.86, and a pooled SD of 6.1911, matching the printed 6.19.

Wald log-relative-risk calculations reproduce the printed RR, CI and p at printed precision for at least five other comparisons, computed on either the event or the complement proportion. These are the 7 of 22 versus 16 of 22 transition comparison (RR 0.44, CI 0.23 to 0.85, p = 0.015), the 11 of 46 versus 2 of 28 no-disability comparison (RR 0.82, CI 0.68 to 0.99, p = 0.04, complement proportions), the 12 of 32 versus 4 of 27 pain-duration comparison (RR 0.73, CI 0.54 to 1.00, p = 0.051, complement proportions), the Table 4 footnote a and c comparisons, and the integrated intractable PROMIS below 55 comparison in Table 2. These are not counted as checks in the bundle because the Analysis section does not name the Wald method. The same calculation does not reproduce the 27 of 65 versus 15 of 50 comparison on either proportion.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Holding the TENS count at 15 of 50, the chi-squared test reaches a two-sided p at or below 0.05 when the M-Stim count is 32 of 65 (p = 0.038). Fisher's exact test reaches it at 33 of 65 (p = 0.036). The printed count of 27 would need to be about five responders higher to match the printed significance decision under the disclosed tests.

The rounding bounds on the printed p value of 0.05 are 0.045 to 0.055. The lowest derived value across the disclosed tests is 0.101 (one-sided chi-squared), which is outside those bounds by more than the 0.2-point tolerance. The printed RR of 0.73 has bounds of 0.725 to 0.735. The derived ratio from the printed counts is 0.7222 on the TENS-over-M-Stim scale, which rounds to 0.72. The bundle does not count this 0.003 difference, because the paper's ratio is on a scale and method the counts alone cannot pin down. The larger issue is the CI width and the p value.

## Falsification Checks & Alternative Explanations

The principal alternative explanation is that the printed p value comes from a test the paper does not disclose. The audit tested the chi-squared test with and without Yates correction, Fisher's exact test (two-sided and one-sided), and a Wald log-relative-risk in both directions. None reproduces p = 0.05 or the CI 0.53 to 1.00. A second alternative is a different denominator. The paper names 65 and 50 as the analysed counts, and the Table 2 footnote does not describe a different base. A third alternative is covariate adjustment or a mixed model with last-outcome-carried-forward imputation. The methods describe a linear mixed model only for the overall time trend. No adjusted model for the proportion is described, so this alternative is not supported by the text, although it cannot be excluded from the article alone. The supplementary material, which may describe such a model, was not available to the audit.

A fourth alternative is a transcription error, and it fits the evidence closely. The footnote attached to the 27 of 65 row prints RR 0.73 [95% CI 0.53 to 1.00] p = 0.05. The Results report the pain-duration comparison of 12 of 32 versus 4 of 27 as RR 0.73 (95% CI 0.54, 1) p = 0.051, and the Wald calculation on its complement proportions gives RR 0.734, CI 0.538 to 1.000 and p = 0.051 (derived). The footnote's ratio, interval width (implied log-scale SE 0.162 against a derived 0.159) and p therefore match that other comparison and not the 27 of 65 row, whose counts imply an SE of 0.261. The most likely reading is that the footnote values were attached to the wrong row and the significance statement in the text followed them. Because a typo-level transcription explains the mismatch, the comparison is not counted as a finding. The printed significance claim for 27 of 65 versus 15 of 50 is nonetheless not supported by its own counts, and this is the item most in need of author clarification.

Discrepancies seen but not counted: the abstract gives RR 0.81 (CI 0.66 to 0.99, p = 0.04) for the no-disability comparison, while the Results and Table 2 give 0.82 (CI 0.68 to 0.99). The Results text states a mean age of 41.1 years (SD 12.2), while Table 1 gives 42.58 [12.31], and the arm values reproduce 42.58. The Results text states 54.7 percent female, while Table 1 gives 86 of 159 (54.09 percent); 54.7 percent equals 87 of 159, the M-Stim arm size. The Table 4 footnote b gives RR 0.54 with CI lower bound 0.32, while the derived lower bound is 0.328, which rounds to 0.33; the difference of about 0.008 is not counted. The NNT printed as 2.72 in Table 4 footnote c differs from 2.73 derived from the printed percentages. The Results sentence giving the aLBP 95% CI as "1.02,0.98" has a lower bound above the upper bound, which is most likely a typesetting error.

## Limitations & Scope of Verdict

The audit recomputes printed counts, summary statistics and ratios from the JATS text and the ClinicalTrials.gov record. It does not analyse individual participant data, which the article does not provide, and it does not examine figures, which were not transcribed. The Supplementary Materials, including the missing-data and model details referred to in the text, were not in the cached source. The verdict is therefore limited to whether the printed statistics follow from the printed counts under the methods the article discloses.

The verdict REPRODUCED_CLEAN rests on four substantive checks. It does not state that every printed value reproduces. The 27 of 65 versus 15 of 50 significance claim does not follow from its counts and is recorded as an uncounted discrepancy, most likely a misattached footnote. The four counted checks reproduce and support the internal arithmetic of Table 1 and the week-13 summary statistics. The scope does not extend to the clinical conclusions, to the choice of comparator, or to the registration history.
