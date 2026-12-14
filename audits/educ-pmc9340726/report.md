# Audit Report: Does gender stereotype threat affects the levels of aggressiveness, learning and flow in gamified learning environments?: An experimental study

- Work ID: `educ-pmc9340726`
- Track: `education-policy`
- DOI: `10.1007/s10639-022-11220-3`
- PMCID: `PMC9340726`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC9340726, fetched from the NCBI E-utilities endpoint and recorded with SHA-256 `8b875ad1c340ab7d36c19612d45a18628669315c0ba0cca649f977de5eba4342` (`pmc_pmc9340726`, `jats_xml`). The article is an experimental study of gamified learning platforms with three conditions: a neutral control, a stereotyped female environment, and a stereotyped male environment. Participant allocation is given in Table 1 of the source. The paper reports 150 participants, of which 143 were treated as valid responses after one participant declined the gender question and six did not answer the pre-test aggression measure. The derived arithmetic is 150 - 1 - 6 = 143, which matches the stated count.

The source contains two tables and nine figure blobs. Only the two tables and the statistics printed in the text were used for numeric checks. No figure image was read to obtain a number, so no value in this report is taken from a figure.

The bundle metadata carries two publication dates that disagree: the JATS editorial block lists 2022-08-01, while the work metadata record lists 2023-01-01. No check in this audit depends on either date, and the discrepancy is recorded here only for transparency.

## Audited Claims & Verbatim Quotes

The audit tested four printed statistics and the two printed tables. The sample statement reads "The total of participants was 150, but we identified 143 valid responses". The allocation statement reads "chi-square x 2 (2) = 0,119 , p = 0,942)." Three printed t-tests with 141 degrees of freedom were checked: "t(141) = 2,118, p =.036", "t(141) = 2,063, p =.041", and "t(141) = 0.739, p = 0.461". Each is a verbatim match located by the quote tool in the JATS section that reports the test.

Table 1 (Gender by Platform, counts) is the contingency table used for the chi-square check. Its rows are Female (23, 19, 21; total 63) and Male (27, 25, 28; total 80). Its columns are Control (50), AEF (44) and AEM (49), with a grand total of 143. Table 2 is a correlation matrix among pre-test aggressiveness, post-test aggressiveness, performance, and flow, with a p-value under each coefficient.

## Deterministic Forensic Verification

Four substantive checks were run and each reproduced its printed value within rounding bounds. Check chk-1 is a contingency check on Table 1. The recomputed Pearson chi-square with two degrees of freedom is 0.1189 (derived), which rounds to the printed 0.119. The p-value is 0.9423 (derived), which rounds to the printed 0.942. The row totals (63 and 80) and column totals (50, 44 and 49) reconcile to 143 (derived). The smallest expected cell count is 19.38 (derived), so the chi-square approximation is not stressed by sparse cells. Printed percentages are absent from Table 1, so no percentage reconciliation was performed.

Checks chk-2, chk-3 and chk-4 are two-tailed t-tests with 141 degrees of freedom, using the printed t values. For t = 2.118 the derived p is 0.03593, and the bounds from the printed rounding interval of t (2.1175 to 2.1185) give 0.03589 to 0.03597, inside the printed window for 0.036. For t = 2.063 the derived p is 0.04095, with bounds 0.04090 to 0.04100, inside the window for 0.041. For t = 0.739 the derived p is 0.46114, with bounds 0.46083 to 0.46144, inside the window for 0.461. The tails are not stated in the paper; two-tailed was used, and it is the only tailedness under which all four printed p-values reproduce.

A regression F test is printed as F(5,143) = 2.448 with p = 0.037. The derived p is 0.03667, which rounds to the printed value. This statistic was not counted as a substantive check because it carries no printed confidence interval or t value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three stages of the audit: the canonical source, the forensic kernel checks, and the verdict. The sensitivity of each counted check to its printed rounding is stated above. The chi-square statistic would need to exceed the derived critical value of 5.991 (df 2, alpha 0.05) to change the allocation conclusion; the printed value 0.119 is far below it. For the t-tests, the derived two-sided critical value at df 141 and alpha 0.05 is 1.977, and each printed |t| (2.118, 2.063, 0.739 for the counted checks) is on the stated side of its decision threshold, consistent with the printed significance statements.

A printed p-value that is not counted is the t = 0.650 value in the same sentence as the t = 0.739 test (p = 0.516). The point estimate gives p = 0.51675 (derived), which lies 0.00025 above the printed window of 0.5155 to 0.5165. The rounding interval of the printed t (0.6495 to 0.6505) gives p between 0.51643 and 0.51707, which overlaps the printed window, so the value is consistent within rounding and is not treated as a discrepancy.

Table 2 correlations were recomputed with n = 143 (df 141), the stated valid sample. Over the rounding interval of each printed r, the derived p-value windows are as follows. For r = 0.042, derived p runs from 0.6143 to 0.6226, which contains the printed 0.620. For r = 0.052, derived p runs from 0.5335 to 0.5413, which contains the printed 0.537. For r = -0.083, derived p runs from 0.3215 to 0.3273, which contains the printed 0.321. For r = -0.104, derived p runs from 0.2142 to 0.2187, while the printed value is 0.213 with window 0.2125 to 0.2135; the nearest edge misses by 0.0007. For r = 0.141, derived p runs from 0.0919 to 0.0942, while the printed value is 0.091 with window 0.0905 to 0.0915; the nearest edge misses by 0.0004. Both misses are below 0.2 percentage points and are not counted. The paper does not state the n used for Table 2. Scanning n from 120 to 155 (derived), all five printed p-values fall inside their windows at n = 144 and at n = 145, which is an observation about the printed values and not a claim about the data.

## Falsification Checks & Alternative Explanations

The four counted checks were tested against the falsification fields required for a REPRODUCED_CLEAN verdict, each supported by a verbatim methods statement. The t-tests are described in the paper as Bayesian, with Bayes factors printed alongside frequentist-form statistics (BF10 values 0.069, 0.219, 0.232, 4.272 and 0.594). Bayes factors cannot be recomputed from the printed values, so they were not checked, and the recomputation of p-values here uses only the printed t statistics and degrees of freedom.

Several benign explanations were considered. A mismatch in the correlation p-values could arise from a different sample size, from pairwise deletion of missing pre-test responses, or from rounding of r; the scan in the previous section shows that a slightly larger n reproduces all five values, so these explanations remain open. The regression is labelled F(5,143), yet with 143 cases and five numerator degrees of freedom the residual degrees of freedom would be 137; the p-value at F(5,137) is 0.03689, which also rounds to 0.037, so the printed p cannot distinguish the two labels. The paper also describes winsorised outliers (four in the pre-test, three in the post-test, six in flow), and its own text says there were "only six cases," which does not match the seven outliers it lists for the aggression measures. This count discrepancy is noted and not counted. Outlier adjustment changes the underlying data, which were not available, so its effect on the printed statistics cannot be recomputed.

## Limitations & Scope of Verdict

This audit covers the printed numbers in the JATS XML: Table 1, Table 2, and the statistics stated in the text. No supplementary files or raw participant data were found (supplement count zero in precheck), so no statistic was recomputed from microdata. Figures were not used as numeric sources. The Bayes factors, the adjusted R-squared of 0.048, and the figure-based means in Figure 6 were not recomputed.

The verdict is REPRODUCED_CLEAN on four substantive checks: one contingency check and three t-tests. It concerns only whether the printed statistics agree with each other under the stated degrees of freedom and rounding. It does not assess the measurement instruments, the randomisation procedure, the choice of statistical model, the causal interpretation of the reported effects, or whether the outlier handling was appropriate. Discrepancies that were noted but not counted are the two Table 2 correlation p-values that miss their windows by under 0.001, the regression degrees-of-freedom label, the outlier count wording, and the two publication dates in the bundle metadata.
