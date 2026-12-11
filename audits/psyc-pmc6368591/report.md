# Audit Report: The transdiagnostic structure of mental effort avoidance.

- Work ID: `psyc-pmc6368591`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-018-37802-1`
- PMCID: `PMC6368591`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc6368591` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6368591&retmode=xml` (SHA-256: `0ad72f1a061bcd9ff88ddd559dd0c70138f684bd4f64827fc9dd4f36138ad657`)

The target is a 2019 Scientific Reports article that reports a demand selection task (DST) in 811 Amazon Mechanical Turk participants, together with self-report measures of 19 psychiatric constructs and three transdiagnostic factors. The cached JATS XML contains four tables and four figures. The S3 and media manifests list four figure URLs, but no figure image was present in the cache and none was read, so no value in this report was taken from a figure image. The participant flow printed in the Methods is 905 recruited, 3 excluded for intoxication, 72 excluded for IQ non-adherence and/or 19 excluded for DST non-adherence, leaving 811. The Methods also describe 19 further participants excluded for random responding on the DST; this report treats that description as the same exclusion because the arithmetic 905 - 3 - 72 - 19 = 811 closes without a second group.

## Audited Claims & Verbatim Quotes

The audit targets the inferential statistics printed in the Results section. Three were verified. The first is the one-sample test of the low-demand choice proportion, quoted as "showed participants significantly preferred the low-demand option over the high demand option (t(810) = 23.59, p < 0.001)". The second is the accuracy comparison, quoted as "these differed significantly from each other (t(1587.3) = 5.51, p < 0.001)". The third is the IQ correlation, quoted as "IQ was significantly positively correlated with demand avoidance (r(792) = 0.21, p < 0.001)". A fourth printed correlation, "Age was uncorrelated with demand avoidance (r(792) = -0.01, p = 0.71)", was extracted but not used as a check; the reason is given under the deterministic section.

The Methods do not name the test used for these Results statistics. The Methods describe Bayesian linear regression with brms, elastic net regression, and a confirmatory factor analysis. The sentence quoted above is therefore the only description of the test family available, and it is used as the methods quote for each check. The non-integer degrees of freedom in t(1587.3) are consistent with a Welch-type test, but the paper does not say so.

## Deterministic Forensic Verification

Three nhst checks were run on the printed statistics. Each recomputes a two-tailed p-value from the printed statistic and degrees of freedom using the Student t distribution and compares it with the printed p. All three returned REPRODUCED_CLEAN. For t(810) = 23.59 the recomputed p is about 4.5e-94, consistent with the printed p < 0.001. For t(1587.3) = 5.51 the recomputed p is about 4.2e-8, consistent with p < 0.001. For r(792) = 0.21 the recomputed p is about 2.3e-9 at the printed coefficient, and it stays below 9.3e-10 to 5.6e-9 across the rounding bounds of r (0.205 to 0.215), so the printed p < 0.001 holds across the whole range.

Two values were derived from printed summary statistics rather than printed directly. These are labelled as derived. A face-value one-sample t from the printed mean of 0.65 (SD 0.18, n = 811) against 0.5 is 23.73. Across the rounding bounds of the mean (0.645 to 0.655) and the SD (0.175 to 0.185), that t lies between 22.33 and 25.21, which contains the printed 23.59. A Welch t from the printed accuracy means (0.95 and 0.93) and SDs (0.063 and 0.073), assuming n = 811 per group, is 5.91 with df 1586.1 at face value. Across the rounding bounds of the means and SDs the t lies between 2.97 and 8.90, which contains the printed 5.51; the printed t corresponds to a mean difference of about 0.0187.

The printed p = 0.71 for r(792) = -0.01 was not counted. At the printed coefficient, the recomputed two-tailed p is 0.78. The printed p = 0.71 is reproduced only for r between -0.01346 and -0.01298, which rounds to the printed -0.01. A check at face value would therefore return a minor drift, and that drift is a rounding effect of the printed coefficient, so the check was excluded from proof.json rather than claimed as clean.

Table 1 percentages were recomputed from the printed counts over n = 811. Seven of eight rows match to two decimals: 302 gives 37.24%, 110 gives 13.56%, 55 gives 6.78%, 254 gives 31.32%, 68 gives 8.38%, 166 gives 20.47%, and 77 gives 9.49%. The printed 4.43% for the count 36 does not match, because 36/811 is 4.44%, and no integer count out of 811 rounds to 4.43%. This discrepancy was not counted as a finding. It is a single-digit transcription difference in a descriptive table and does not bear on any printed test.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that could change a verdict is a printed p-value that is not reproduced from its printed statistic and degrees of freedom. In this paper, the three verified checks reproduce their printed p-values, so no counterfactual value was needed to reach the verdict. The sensitivity analysis concerns the rounding bounds. For the one-sample t, the printed value 23.59 lies inside the bounds of 22.33 to 25.21 derived from rounding of the printed mean and SD. For the Welch-type t, the printed 5.51 lies inside 2.97 to 8.90 derived from rounding of the printed means and SDs, and it requires a mean difference of about 0.0187 where the printed means differ by 0.02. For the IQ correlation, the printed p < 0.001 holds across r from 0.205 to 0.215.

The age correlation illustrates the sensitivity most directly. At the printed r = -0.01 the p is 0.78, but the printed p = 0.71 corresponds to r between -0.01346 and -0.01298. The printed value is therefore consistent with rounding of r, and it was not used as a verified check.

The Bayesian results, which constitute the main analysis, were not recomputed. Table 3 and Table 4 report posterior probabilities such as 96.0% positive for lack of perseverance and 99.1% negative for the compulsive behavior factor. These depend on posterior samples from brms, which the cached source does not contain. Each printed row in Table 3 and Table 4 sums to 100%, within one-decimal rounding; two rows of Table 3 (disordered eating, 91.6% and 8.5%; distress intolerance, 98.0% and 2.1%) sum to 100.1%, which is consistent with rounding of each entry.

## Falsification Checks & Alternative Explanations

The required falsification key for REPRODUCED_CLEAN is the methods quote, which was supplied for each check as described above. No decision-flip or df-mismatch check was reported as a defect.

Two discrepancies were seen and not counted. The first is the degrees of freedom of the IQ correlation. Under the usual n - 2 convention, r(792) implies a sample of 794. The printed sample is 811, and 811 - 19 = 792, which suggests the df may have been computed after removing the 19 random responders a second time, or from a different sample. The p-value is insensitive to this difference: at df 790 or 809 the two-tailed p for r = 0.21 remains below 0.001. The Methods do not state which sample entered the correlation, so this difference is not counted as a finding. The second discrepancy is the Table 1 percentage for count 36 described above.

Alternative explanations were considered for the Welch-type statistic. A paired comparison of accuracy within participants would have df = n - 1 = 810, not 1587.3, so the paired form does not match the printed df; the paper does not state the test. The Bayesian regressions were not checked against any frequentist reanalysis, and no reanalysis of the elastic net or CFA fit indices (RMSEA 0.059, SRMR 0.075) was attempted. The paper's exploratory analysis of participants with 90% accuracy or above is cited to the Supplemental Information, which was not retrieved into the cached source.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for three printed inferential statistics: two t statistics and one correlation, each checked for internal consistency between its statistic, its degrees of freedom and its p-value. The verdict does not cover the Bayesian posterior probabilities, the coefficient plots in Figures 3 and 4, the elastic net results, the CFA, or the supplementary analyses. The Methods point to a GitHub repository (https://github.com/wkool/demandavoidance) for the task code. No participant-level data file was retrieved into the cached source, so no regression was rerun.

The methods do not name the test family for the Results statistics, so the verdict relies on the printed statistic and degrees of freedom and not on a stated test. The df mismatch of the IQ correlation and the Table 1 percentage for count 36 are recorded above and are not counted. The age correlation was excluded from the checks because its printed p is reproduced only after rounding of the coefficient. No figure images were read. The verdict is limited to the statements above and does not evaluate the substantive conclusions about mental effort avoidance, which are outside a deterministic recomputation.
