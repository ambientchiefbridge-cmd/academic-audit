# Audit Report: Satisfaction of Basic Psychological Needs Leads to Better Academic Performance via Increased Psychological Capital: A Three-Wave Longitudinal Study Among High School Students

- Work ID: `educ-pmc6759929`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.02113`
- PMCID: `PMC6759929`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc6759929` (`jats_xml`), fetched from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6759929&retmode=xml` with SHA-256 `a243c30f257e5805225c94d47bbab9abcf746e2a057fb7214d97978778153e86`. The article is a brief research report by Carmona-Halty, Schaufeli, Llorens and Salanova (2019). It proposes that academic psychological capital (PsyCap, assessed at time 2) mediates between satisfaction of basic psychological needs at school (assessed at time 1) and academic performance (assessed at time 3). The study has 407 high school students aged 12 to 18 from three Chilean schools, measured at three points separated by nine weeks. Academic performance is the grade point average from four mandatory subjects, taken from teacher class records. Analyses used JASP 0.9.01 and SPSS AMOS 23.

Precheck found one table, one figure, no supplement files, no trial registration numbers and 32 reference DOIs. The citation-integrity lookup returned HTTP 429 (too many requests), so no retraction screen of the references was completed. The article states that the datasets are available on request to the corresponding author, and no raw data were available to this audit.

## Audited Claims & Verbatim Quotes

The sample and age distribution are stated in the Participants section: "The sample was composed of 407 high school students from three Chilean educational institutions. Participants were from 12 to 18 years old (M = 14.55, SD = 1.77) and 51.4% were female. Of the 407 students, 17.2% were 12, 15.5% were 13, 17.9% were 14, 13.3% were 15, 18.7% were 16, 15.2% were 17, and 2.2% were 18 years old when the data were collected."

The fit statistics of the structural model are reported as: "χ 2 = 381.965; df = 145; χ 2 / df = 2.634; IFI = 0.954; TLI = 0.946; CFI = 0.954; RMSEA = 0.063, 90% CI (0.056, 0.071); SRMR = 0.047."

Table 1 reports the study variables. The correlations in its lower triangle are 0.612 (basic psychological needs with academic PsyCap), 0.295 (basic psychological needs with academic performance) and 0.342 (academic PsyCap with academic performance), each flagged with the footnote "p < 0.001". The Results text states that "the correlations showed significant direct relationships for all the measures used."

## Deterministic Forensic Verification

Two checks were run with the repository kernel and both reproduce the printed values.

Check 1 (`clinical_psych_algebra`, mode `sem_cfa_fit_consistency`) recomputes RMSEA from the printed chi-square (381.965), degrees of freedom (145) and sample size (407). The result is 0.06344 with an N minus one denominator and 0.06337 with an N denominator. Both round to the printed 0.063. The printed chi-square divided by df gives 2.6342, which prints as 2.634. All three values are printed or derived from printed values; none was read from a figure.

Check 2 (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`) uses the age distribution printed in the Participants text. The printed percentages determine a unique integer count at N = 407 for each age: 70 (17.2 percent), 63 (15.5), 73 (17.9), 54 (13.3), 76 (18.7), 62 (15.2) and 9 (2.2). These counts sum to 407, which is the printed total. The weighted mean is 5923 / 407 = 14.5528 (printed 14.55). The sample standard deviation is 1.7746 and the population standard deviation is 1.7724; both print as 1.77. The kernel's feasible pooled SD range is 1.7702 to 1.7790. The counts are derived from the printed percentages, and the mean and SD are derived from those counts. The SD range assumes that each age category contains a single integer age, which the text implies but does not state.

Both checks were run on printed values only. Neither depends on a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed standardized path coefficients from Figure 1 as reported in the text: a = 0.721 (basic psychological needs to academic PsyCap), b = 0.241 (academic PsyCap to academic performance) and c' = 0.165 (direct effect of basic psychological needs on academic performance). The indirect effect ab is printed as 0.174, and the product of the printed a and b is 0.721 x 0.241 = 0.173761, which prints as 0.174. This is derived and consistent.

The printed Table 1 correlations give derived t statistics with 405 degrees of freedom of 15.57 (r = 0.612), 6.21 (r = 0.295) and 7.32 (r = 0.342). Each corresponds to a two-sided p far below 0.001, which is consistent with the footnote. These are derived values, not printed ones.

Several discrepancies were seen but not counted. The printed p values for a (p = 0.001), b (p = 0.010) and ab (p = 0.008) differ from a normal approximation (z = 17.17, p below 0.001; z = 2.77, p = 0.0056; z = 2.76, p = 0.0058). The paper uses BCa bootstrap intervals, so the normal approximation is not a valid comparison, and none of the differences changes a significance decision. The printed R-squared of 0.143 for academic performance does not match 0.165 x 0.295 + 0.241 x 0.342 = 0.131, computed from the standardized coefficients and the observed correlations. This is a latent-variable model, so the observed-correlation identity does not apply, and the mismatch was not counted. The total effect c' + ab = 0.339 likewise differs from the observed correlation 0.295. The text describes the academic performance factor as having four indicators, while Table 1 reports one academic performance mean and SD, so the indicator structure cannot be recovered from the paper.

## Falsification Checks & Alternative Explanations

The main alternative explanation for check 2 is that the percentages were computed on a different denominator, or that ages were recorded in fractional years. The percentages reproduce only at N = 407, and each count is unique, so the printed table is internally consistent at this denominator. A fractional-age alternative would change the within-category SD, which the paper does not report; the SD check therefore rests on the integer-age assumption stated above.

For check 1, the RMSEA reproduces under both common denominators, so the choice of N or N minus one does not affect the verdict. The printed CFI, TLI and IFI values were not recomputed, because each requires the baseline model chi-square, which is not printed.

The Table 1 alpha and omega values, and the skewness and kurtosis values, cannot be recomputed without item-level data. Their absence from the checks is therefore a scope limit, not a finding.

No retraction, registration or funding conflict was detected by the precheck. The conflict-of-interest statement reports none.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to two deterministic checks: the RMSEA recomputation from printed fit statistics, and the age-distribution count, mean and SD reconciliation. Both are recomputed from printed values. The raw data were not available, so the path coefficients, bootstrap intervals, reliability estimates and the latent-variable R-squared were not recomputed. The citation-integrity lookup did not complete because of rate limiting, so the reference list was not screened for retractions. The verdict does not address the causal interpretation of the mediation model, the convenience sample, or the self-report design, which the authors themselves list as limitations.
