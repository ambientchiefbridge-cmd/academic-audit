# Audit Report: Symptom Tracking for Patient-Reported Outcomes in Cancer: User-Centered Design of the AthenaCompanion Web Application.

- Work ID: `psyc-pmc13441117`
- Track: `psych-behavior`
- DOI: `10.2196/94017`
- PMCID: `PMC13441117`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC13441117, retrieved from the NCBI efetch endpoint and pinned in `source_snapshot.json` with SHA-256 `79353be33f8ad5494239859c14e5621d4b4bb8722bcac2b9c5ee90fbc2a8791d`. The article is a user-centered design report for a gamified symptom-monitoring web application. It has three phases: a cross-sectional online survey (Phase 1, n = 216 analyzed out of 378 who began it), wireframe and patient interviews (Phase 2, n = 7), and prototype development with clinician interviews (n = 5) and patient usability testing (n = 9). The paper reports five tables and five figures.

The statistical content is limited to descriptive summaries and a small number of inferential tests in Phase 1. The authors state that "planned analyses were descriptive" and that Bonferroni correction was applied to all reported P values. The number of comparisons used for that correction is not stated in the text that was reviewed.

## Audited Claims & Verbatim Quotes

Three printed statistics were selected for deterministic recomputation because each is a test or count that can be rebuilt from numbers printed in the article.

1. Symptom burden in the survey sample: "the average score for the FACT-G PWB scale was 20.1 (SD 6.00)" with a one-sample t test against a reference mean of 22.7, reported as "t 215 =-6.3; P <.001".
2. Age and technology use: "greater age predicted lower frequency of 4 technology-related behaviors", with the first row reported as "t 213 =-3.87; P =.002; R 2 =.07".
3. Sample flow: "The anonymous survey was begun by 378 people. We excluded 124 responses that did not complete the survey and 38 participants who missed 2 or more attention check questions for a final sample of 216."

The methods statement used as the falsification anchor reads: "planned analyses were descriptive." All quotes were extracted with `desk.py quote` and match the JATS source text.

## Deterministic Forensic Verification

Check 1 (`nhst`) takes the printed t = 6.3 on 215 degrees of freedom with P below .001. The two-sided p computed from the t distribution is about 1.7 x 10^-9 (derived), which satisfies the printed inequality. The t value itself was also rebuilt from the printed mean, SD, and sample size. With n = 216, the standard error is 6.00 / sqrt(216) = 0.408 (derived). Allowing each printed value to vary within its rounding interval gives a t range of -6.24 to -6.50 (derived), which contains the printed -6.3.

Check 2 (`regression_consistency`) uses the identity for a single-predictor regression, R-squared = t^2 / (t^2 + df). For t = -3.87 and df = 213, R-squared = 0.0657 (derived), which rounds to the printed .07. The same identity reproduces the printed .06 for t = -3.68 on 212 df (derived 0.0600) and the printed .08 for t = -4.22 on 212 df (derived 0.0775). Only the row with t = -3.87 is counted in the check set.

Check 3 (`supplement_conservation`, denominator mode) reconciles the Phase 1 flow. The counts 378 started, 124 incomplete, 38 attention-check exclusions, and 216 analyzed satisfy 378 - 124 - 38 = 216 (derived). The exclusions are treated as mutually exclusive, as the text describes incomplete responses and then participants who completed but failed attention checks.

Printed values from the paper: the sample size of 216, the means and SDs, the t and R-squared values, and the 378, 124, and 38 counts. Derived values: the p-value, the t range, the R-squared values, and the arithmetic sums. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three recomputed quantities. The mechanism of the reproduction is simple. Each printed statistic is a deterministic function of printed inputs (means, SDs, sample sizes, degrees of freedom, or counts), so each can be rebuilt without access to the underlying responses.

Sensitivity to rounding: for the FACT-G t value, the printed mean of 20.1 and SD of 6.00 each carry half-unit rounding intervals of 0.05 and 0.005. Across those intervals, the derived t ranges from -6.24 to -6.50. A printed value of -6.3 would be produced, for example, by a mean of about 20.13 with SD 6.00 (derived). No counterfactual value is needed to reproduce the printed t.

Sensitivity of the R-squared check: the printed R-squared of .07 is reproduced for any |t| between roughly 3.85 and 4.16 at df = 213 (derived). The printed t of 3.87 lies inside that band.

Discrepancies seen but not counted. These are listed here so the reader can see them. None is included in the checks.

- Welch and regression rows with the Bonferroni-adjusted P values (for example P = .01 for t = 3.41 on 105.2 df) could not be verified, because the number of comparisons behind the correction is not stated. The raw two-sided p for that row is about 0.0009 (derived), and the printed .01 is consistent with a correction factor between roughly 5 and 16 (derived).
- The F test reported as F(1, 214) = 5.99 with P = .76 has a raw p of 0.0152 (derived). The printed P is reproduced exactly by a Bonferroni factor of 50 (derived 50.02). The paper states that Bonferroni correction was applied but does not state the number of tests, so this mismatch is not counted under the rule for alternative correction schemes the paper does not rule out.
- Two adjacent rows in the age regression list have the same t value (-3.32), the same df (213), and the same P (.02). The R-squared printed for the health-related app row is .04, while t = -3.32 on 213 df gives .049 (derived). Reaching .04 would require |t| near 2.98 (derived). The paired t and P values are repeated across the two rows, but the R-squared is not identical, so this is not a whole-row duplication. It is recorded as a single-cell discrepancy that the paired statistics contradict, and it is not counted.
- Table 1 education counts sum to 214 (6 + 21 + 7 + 25 + 71 + 58 + 26), not the stated N of 216, and no missing row is printed. The printed percentages reproduce on either denominator (for example 71/216 = 32.9 and 71/214 = 33.2 both round to 33). The two-person gap is treated as an undisclosed exclusion and is not counted.
- Open-text coding: 114 positive + 48 negative + 40 neutral = 202 (derived), against a stated n of 209. The printed percentages 55%, 23%, and 19% reproduce on 209 (54.55, 22.97, 19.14, derived) and do not reproduce on 202. Seven responses are therefore not assigned to any category, and the paper does not declare them. This is treated as an undisclosed exclusion and is not counted.
- Race: Table 1 lists non-Hispanic White 138 (64%) and non-Hispanic Black 46 (21%), while the text gives White 152 (70%) and Black 47 (22%). These appear to be different classification bases (race versus non-Hispanic race), so they are not treated as a conflict. The text also gives Native American/Pacific Islander 12 (5%). That count is 5.56% of 216 (derived), which is 0.06 point outside the 5% rounding interval. It is below the 0.2-point threshold and is not counted.

## Falsification Checks & Alternative Explanations

For each counted check, the alternative explanations that were considered are listed below.

For the one-sample t test, a different reference mean or a different SD convention would change the t value. The reference mean of 22.7 and SD of 5.4 are attributed in the text to a general population norm, and the test is described as a 1-sample t test, so the comparison is the one stated. The computed range of t values across rounding intervals contains the printed value, so the printed number is consistent with the stated design. The P below .001 is consistent with the t value on 215 degrees of freedom under a two-sided test. The planned-analyses section describes 2-tailed t tests, while this one-sample test is reported without a tail specification. The printed inequality holds under either convention, because the two-sided value is about 1.7 x 10^-9 and the one-sided value is smaller still (derived).

For the age regression row, the identity R-squared = t^2 / (t^2 + df) holds only for a single-predictor linear model. The text describes individual linear regressions, so the identity applies. A multivariable model with more predictors would yield a different relation, so the check is restricted to the stated individual regressions.

For the sample flow, an alternative explanation is that some of the 38 attention-check exclusions also appear among the 124 incomplete responses, which would make the subtraction double-count. The text describes the 38 as participants who completed the survey and missed two or more checks, so the subtraction treats the groups as disjoint. If the groups overlapped, the final count would be larger than 216, and the printed 216 would then need a different explanation. The paper does not state an overlap, and none is printed.

The methods quote states that planned analyses were descriptive. The inferential tests reported in the Results were described as secondary to that purpose, so the checks above are not contradicted by the stated design.

## Limitations & Scope of Verdict

The verdict covers three printed statistics: one one-sample t test, one single-predictor R-squared identity, and one Phase 1 sample-size reconciliation. It does not cover the qualitative phases, which are reported as interview summaries and were not recomputed. It also does not cover the Welch tests, the regression P values, or the Bonferroni-adjusted values, because the number of comparisons under the correction is not stated and could not be recovered from the text that was reviewed.

The Phase 1 survey is a convenience sample recruited through a volunteer registry. The paper states that the sample is not representative of cancer patients in sex, race or ethnicity, and socioeconomic status. The verdict makes no claim about how representative the sample is or about the validity of the design decisions drawn from it. The discrepancies listed above are reported for transparency. None is treated as a confirmed defect, and none changes the verdict on the counted checks.

No supplementary tables were examined. Table S1A and Table S1B, which contain the item-level MTUAS and matched-item results, were not available in the text that was reviewed, so the item-level inferential statements were not recomputed.
