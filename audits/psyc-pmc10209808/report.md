# Audit Report: Characterizing the dimensional structure of early-life adversity in the Adolescent Brain Cognitive Development (ABCD) Study.

- Work ID: `psyc-pmc10209808`
- Track: `psych-behavior`
- DOI: `10.1016/j.dcn.2023.101256`
- PMCID: `PMC10209808`
- Journal: Developmental cognitive neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc10209808` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10209808&retmode=xml` (SHA-256: `bfc3572b5424be8061aea6dd245424124e9629b75c8c32ed3a56438c943bf407`)

The paper is a cross-sectional psychometric study using baseline data from the fourth annual release of the ABCD Study (ages 9 to 10, 21 US sites). The printed analytic sample is 7115 youth, 48 % female, mean age 9.90 years (SD = 0.62). The study applies an exploratory factor analysis (EFA) to 60 early-life adversity (ELA) variables and reports a 10-factor solution, followed by Bayesian multilevel models of internalizing, externalizing and cognitive outcomes in a discovery set (n = 4687) and a replication set (n = 1996). The source file is the JATS XML full text listed above. The paper contains one table in the JATS markup, Table 1 (factor loadings). Its body is an embedded image (`fx1.jpg`), so no loading values are present in the text of the source.

Every number in this report is either printed in the source, derived by a stated arithmetic step, or the output of a deterministic kernel check. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Quotes were extracted with `desk.py quote` and are reproduced verbatim from the JATS full text.

1. Sample size (Methods 1.1): "This resulted in a final sample of 7115 youth (48 % female) with a mean age of 9.90 years ( SD = 0.62)."
2. Sample split (Methods 2.2): "measures were dropped ( n = 432), random sampling stratified by study site split the dataset into discovery (70 %; n = 4687) and replication (30 %; n = 1996) sets to examine reproducibility."
3. One-factor fit (Results 3.1): "The 1-factor model demonstrated poor model fit (χ 2 = 61825.83, df = 1710, p < .001, RMSEA = 0.07, CFI =0.39, TLI =0.37)."
4. Ten-factor fit (Results 3.1): "we compared the 10-factor solution (χ 2 = 4260.83, df = 1215, p < .001, RMSEA = 0.02, CFI =0.97, TLI =0.96)."
5. Estimator (Methods 2.1): "We used weighted least squares mean- and variance-adjusted estimation (WLSMV)."

The claims audited are the RMSEA values for the one-factor and ten-factor EFA solutions, and the arithmetic that links the printed sample size, the excluded count and the discovery and replication counts.

## Deterministic Forensic Verification

Rows run: 3. Rows sealed: 3. Rows released: 0.

Row chk-1-rmsea-1factor (kernel mode `sem_cfa_fit_consistency`, check type `clinical_psych_algebra`). Inputs: chi-square 61825.83, df 1710, N 7115, printed RMSEA 0.07, rounding decimals 2, one group. Derived RMSEA is 0.07030 with an N - 1 denominator and 0.07029 with an N denominator. Absolute error 0.00029 against a kernel rounding tolerance of 0.0075. Verdict: REPRODUCED_CLEAN.

Row chk-2-rmsea-10factor (same mode). Inputs: chi-square 4260.83, df 1215, N 7115, printed RMSEA 0.02, rounding decimals 2, one group. Derived RMSEA is 0.01877 under both denominators. Absolute error 0.00123 against the same tolerance. Verdict: REPRODUCED_CLEAN.

Row chk-3-sample-partition (kernel mode `flow`, check type `claim_consistency`). Inputs: parts 4687, 1996 and 432, unit people, partition declared, reported total 7115. The parts sum to 7115 with no difference. Verdict: REPRODUCED_CLEAN. The 6683 retained participants (7115 minus 432) is derived and is not printed in the paper. The derived discovery and replication shares are 4687 / 6683 = 70.13 % and 1996 / 6683 = 29.87 %, which reproduce the printed 70 % and 30 %. These shares are derived and were not sealed as a separate check.

Rows near a threshold: none. The closest row to its tolerance is chk-2-rmsea-10factor, at an absolute error of 0.00123 against a tolerance of 0.0075.

Discrepancy seen but not counted: the printed 95 % intervals for the replication-set Spearman correlations of internalizing (rs = 0.54, printed CI 0.50 to 0.57) and externalizing problems (rs = 0.53, printed CI 0.49 to 0.56) have lower bounds about 0.008 below a Fisher z interval at n = 1996 (derived 0.508 to 0.570 and 0.498 to 0.561). The interval method is not stated, and the kernel's interval checks are containment-only, so these rows were left out of the sealed checks. The printed intervals for cognitive flexibility (rs = 0.31, 0.27 to 0.35) and inhibitory control (rs = 0.26, 0.22 to 0.30) reproduce under the same Fisher z method (derived 0.270 to 0.349 and 0.219 to 0.300).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The kernel flags an RMSEA row only when the derived value differs from the printed value by more than 0.015 (the larger of the rounding tolerance and 0.015). For the one-factor row the printed value is 0.07, so a derived RMSEA below 0.055 or above 0.085 would be flagged. The derived value is 0.0703, well inside that band. For the ten-factor row the printed value is 0.02, so a derived value below 0.005 or above 0.035 would be flagged. The derived value is 0.0188, inside the band.

The sample-size assumption affects the derived values only slightly. If the analysis used the 6683 retained participants (derived) instead of 7115, the one-factor RMSEA is 0.07253 and the ten-factor RMSEA is 0.01937. Both still round to the printed values 0.07 and 0.02. The sample-size input to the RMSEA check is therefore not a source of disagreement.

The partition check has no sensitivity to rounding, because the printed counts are integers and the sum is exact.

## Falsification Checks & Alternative Explanations

Alternative denominators. The N - 1 and N denominators agree to five decimal places in both RMSEA rows, so the choice of denominator does not change the result. The 6683 alternative described above also reproduces both printed values.

Estimator convention. The paper does not state which chi-square convention is printed for the WLSMV estimator. The kernel uses the printed chi-square directly and does not re-estimate the model. Under the printed inputs the RMSEA rows reproduce, so no alternative convention is needed to explain the printed values. The check does not test the estimation itself.

Sibling and twin exclusions. The paper excludes 2739 participants for incomplete data and 2022 for twin or sibling status, and it reports a final sample of 7115. The starting N is not printed. The sum 7115 + 2739 + 2022 = 11876 is consistent with the phrase "nearly 12,000" in the Introduction, but the order of the exclusions is not stated, so this is recorded as an observation and was not sealed.

Demographic percentages. The race and ethnicity percentages (Asian 2 %, Black 12 %, Hispanic 19 %, White 56 %, Other 11 %) sum to 100 %. No counts are printed for these categories, so they were not checked against a denominator.

Table 1. The factor loadings are embedded as an image. No loading values appear in the source text, and none were read off the image. The loading threshold of .35 stated in the Methods was therefore not checked against any printed value.

Bayesian and correlation results. The posterior variance shares (R2 values) and their intervals, and the prediction correlations other than the four checked above, cannot be recomputed from the printed text. The Bayesian model specification does not print enough quantities for a deterministic recomputation.

Sibling-variable rule. No subgroup or split conservation check was run, so the sibling-variable rule for conservation checks does not apply.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the three sealed checks: two RMSEA recomputations for the one-factor and ten-factor EFA solutions, and a partition of the printed sample counts. It does not assess the factor structure itself, the factor loadings in Table 1, the Bayesian models, the prediction correlations, or the conclusions of the paper. The check set is limited to values printed in the JATS full text. The supplementary material and the OSF scripts were not examined. The RMSEA check reproduces the printed value from the printed chi-square, degrees of freedom and sample size; it does not confirm that the model was estimated as described. The three sealed checks are substantive because each recomputes a printed fit statistic or a printed count total from printed inputs, and none of them relies on interval containment alone.
