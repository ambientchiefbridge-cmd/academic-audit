# Audit Report: Transcutaneous cervical vagus nerve stimulation improves sensory performance in humans: a randomized controlled crossover pilot study.

- Work ID: `psyc-pmc10874458`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-024-54026-8`
- PMCID: `PMC10874458`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc10874458` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10874458&retmode=xml` (SHA-256: `c89cd559641e2ed9a27f05e248c13b2b1d5f161fdc43d3a7adf2a94f1a6f404f`)

The target is a crossover pilot study of transcutaneous and auricular vagus nerve stimulation (tcVNS and taVNS) in healthy adults, published in Scientific Reports in 2024. The canonical source is the PMC JATS XML listed above, parsed from the cached full text. The article reports one table of stimulation currents and seven figures. Precheck counted 24 test statistics in the text, flagged 13 of them, and noted one supplement that was not available to this audit.

The sample is described as 29 individuals who took part in three experiments with 12 participants each. The XML gives 18 females and an age of 28 plus or minus 4.9 years (range 18 to 39). Most participants completed one experiment, three completed Experiments 2 and 3, and two completed all three. The XML gives received 2023-08-17, accepted 2024-02-07, and published 2024-02-17. No trial registration identifier is listed.

## Audited Claims & Verbatim Quotes

The audited claims are one within-experiment paired comparison from Experiment 1, two repeated-measures F-tests from the heart rate variability analysis, and the participant allocation described in the Sample paragraph. Verbatim anchors used:

- "tcVNS 30 Hz significantly improved performance relative to Cervical Sham in Experiment 1 (t(11) = 2.54, p = 0.027, d [95% CI] = 0.73 [0.072, 1.00])"
- "(Fig. 5C; F(1, 10) = 16.582, p = 0.0022, η2G = 0.62)"
- "Although spectral power was significantly higher during passive than active behavioral states (F(1, 10) = 18.54, p = 0.0015, η2G = 0.65)"
- "If normality was established, paired t-tests were used (Experiment 1). If not, permutation paired t-tests were used (100,000 permutations; Experiments 2-3)."

Values are labelled as printed (taken from the article), derived (computed by the auditor from printed values), or read from a figure image. No figure image was read, so no value is labelled as read from a figure.

## Deterministic Forensic Verification

Three checks are recorded in proof.json, each with claimed verdict REPRODUCED_CLEAN.

1. Experiment 1 paired t-test, t(11) = 2.54, printed p = 0.027. The derived two-tailed p is 0.0275, which rounds to the printed value. The methods state that Experiment 1 used parametric paired t-tests.
2. Heart rate variability state effect on the cervical panel, F(1, 10) = 16.582, printed p = 0.0022. The derived p is 0.00224. With one numerator degree of freedom, a Greenhouse-Geisser correction does not change p.
3. Heart rate variability state effect on the auricular panel, F(1, 10) = 18.54, printed p = 0.0015. The derived p is 0.001547, which rounds to the printed value.

Derived consistency checks not recorded as checks, because no check type covers them. Effect sizes for the paired tests of Experiments 1 to 3 match t divided by the square root of 12 (derived) for each printed d value that the text gives: for example 2.54 gives 0.73, 2.32 gives 0.67, 2.81 gives 0.81, and 2.21 gives 0.64. The participant allocation sums correctly: Experiment 1 has 10 plus 2 participants, Experiments 2 and 3 each have 7 plus 3 plus 2, and the unique total is 10 plus 7 plus 7 plus 3 plus 2, which is 29 as printed. The correlation r = 0.79 with 9 degrees of freedom gives a derived two-tailed p between about 0.0035 and 0.0042 across the rounding range of r, which includes the printed 0.0041.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three experiments, the test used in each, and the statistics that were recorded as checks. Experiments 2 and 3 used permutation paired t-tests with a Max T family-wise correction, as the methods state, so their printed p-values cannot be recomputed from the printed t statistics alone.

The most consequential mismatch is the Experiment 3 comparison, t(11) = 2.21 with printed p = 0.054 for taVNS 30 Hz against Arm. The parametric two-tailed p for that statistic is 0.0492 (derived), which would be significant at 0.05. Counterfactually, a parametric p of 0.054 at 11 degrees of freedom would correspond to t of about 2.16 (derived), and the printed t of 2.21 would correspond to p of 0.0544 only at 9 degrees of freedom (derived). The methods disclose a correction that raises p-values relative to an uncorrected test, so this difference is treated as expected under the disclosed scheme and is not counted.

For the heart rate variability per-site comparison, t(10) = 2.48 with printed d = 0.72 implies 11 participants for the t statistic (df 10), while d = 0.72 matches the denominator of 12 (derived 0.716). The paper does not describe an exclusion for this analysis. This is recorded below and not counted.

## Falsification Checks & Alternative Explanations

The printed p-values for Experiments 2 and 3 and for the heart rate variability per-site tests are all at or above the parametric recomputation (derived). The direction is consistent with the disclosed permutation and Max T scheme, which can increase p-values relative to parametric tests. The printed Greenhouse-Geisser corrected p-values for F(2, 20) = 6.51 and F(3, 33) = 6.75 are also above their uncorrected values. Epsilon values of about 0.74 and 0.68 respectively (derived) would reproduce those p-values, but the epsilon values are not printed, so these are not counted.

Alternative explanations for the mismatches include a different test than the one described, an undisclosed exclusion, or a transcription error. The methods disclose the permutation and correction schemes, so the first explanation is the one the paper itself gives. The HRV sample size implied by the degrees of freedom is 11, not 12, which is consistent with one participant excluded from the HRV analysis; the paper does not state this exclusion.

## Limitations & Scope of Verdict

The verdict covers three recorded checks: one paired t-test from Experiment 1 and two repeated-measures F-tests from the heart rate variability analysis. These are the only printed statistics in the main text that use a parametric test described in the methods. The verdict does not extend to the permutation-based comparisons in Experiments 2 and 3, to the robust regression slopes (reported with n = 108 and n = 96 observations, with coefficients in supplementary tables), or to the Cohen's d confidence intervals, which the methods describe as analytically derived for Experiment 1 and bootstrapped for Experiments 2 and 3. The supplementary tables were not available to this audit.

The discomfort result (a maximum of 7% of participants) cannot be checked because the denominator used for each percentage is not stated in the main text. The degrees of freedom for the heart rate variability tests imply 11 participants, which is not described in the Sample section.

Discrepancies seen but not counted, each under a disclosed permutation or correction scheme, or a rounding or denominator explanation:

- Experiment 3 comparison t(11) = 2.21 with printed p = 0.054 against a parametric p of 0.0492 (derived). This decision-boundary difference is explained by the disclosed Max T correction.
- Experiment 2 and 3 paired tests with printed p-values above the parametric recomputation, including t(11) = 2.36 (printed 0.041, derived 0.0378), t(11) = 2.99 (printed 0.017, derived 0.0123), and t(11) = 2.32 (printed 0.045, derived 0.0406).
- Heart rate variability per-site t(10) = 2.48 with printed p = 0.043 and derived parametric p = 0.0325. Both values are below 0.05, so the decision is unchanged, and the per-site tests are described as permutation tests.
- Heart rate variability F(2, 20) = 6.51 with printed p = 0.014 and derived uncorrected p = 0.0067, and F(3, 33) = 6.75 with printed p = 0.0049 and derived uncorrected p = 0.0011. Both are consistent with the disclosed Greenhouse-Geisser correction and both remain significant.
- Heart rate variability d = 0.72 with t(10). Derived d using 11 participants is 0.75, and using 12 participants is 0.72. The 12-participant denominator matches.

Scope: this verdict applies only to the arithmetic consistency of three printed statistics with their stated tests. It does not confirm the underlying data, the stimulation protocol, or the interpretation of the results.
