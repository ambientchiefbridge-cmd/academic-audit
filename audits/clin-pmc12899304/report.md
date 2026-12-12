# Audit Report: Impact of Powdered Tart Cherry Supplementation on Performance Recovery Following Repeated Sprint Exercise.

- Work ID: `clin-pmc12899304`
- Track: `clinical-trials`
- DOI: `10.3390/nu18030443`
- PMCID: `PMC12899304`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc12899304` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12899304&retmode=xml` (SHA-256: `7123dcbae3c10246edcd3380dfc139aed130901161e54c3bcd5c43f3e8795367`)
- `ctgov_nct06122038` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06122038` (SHA-256: `5b3dbe69e68b0b9bac2dde20121d0d9410d7a7c5f058ee399ed1edd809f6f58b`)

The study is a randomized, double-blind, placebo-controlled parallel-group trial in recreationally active adults. Of 60 people screened, 7 were excluded, and 50 were randomized (tart cherry n = 21; placebo n = 29). The Results text states that 17 tart cherry and 23 placebo participants completed the study, and that 18 males and 22 females completed it. Table 1 does not print its group sizes, so the audit uses the completer counts from the Results text. The ClinicalTrials.gov record (NCT06122038) listed in the snapshot was not compared against the paper in this audit. The supplementary file listed in the precheck was not opened.

## Audited Claims & Verbatim Quotes

Four Table 1 p-values were tested against the printed group means and standard deviations. The printed rows are "Body Mass (kg) TC 67.9 (12.3) 0.157 PLA 74.5 (15.6)", "Fat-Free Mass (kg) TC 30.6 (7.7) 0.181 PLA 34.2 (8.7)", "Body Fat (%) TC 20.2 (7.1) 0.508 PLA 18.6 (7.8)", and "BMI (kg·m -2 ) TC 23.2 (2.2) 0.070 PLA 24.9 (3.6)".

The Methods sentence that names the tests reads "Statistical analyses, including means, standard deviations, normality tests, and independent t -tests, Wilcoxon signed-rank tests, and Mann-Whitney U tests were performed using SPSS version 26". The Results sentence that fixes the completer counts reads "As a result, 17 participants in the TC group and 23 participants in the PLA group completed the study."

The paper does not state which t-test variant (pooled-variance or Welch) produced each Table 1 p-value. This is the main interpretive limit of the checks below.

## Deterministic Forensic Verification

Each value below is printed in the paper or derived by arithmetic from printed values. No value was read from a figure image.

- chk-1 (body mass, printed p .157): pooled-variance t = 1.4426 on 38 df gives p = 0.15732. Verified at the printed precision.
- chk-2 (fat-free mass, printed p .181): pooled-variance t = 1.3571 on 38 df gives p = 0.18275, a difference of 0.0018. The rounding envelope contains the printed value. Verified as a tolerance check.
- chk-3 (body fat, printed p .508): pooled-variance t = 0.6658 on 38 df gives p = 0.50955, a difference of 0.0016. The rounding envelope contains the printed value. Verified as a tolerance check.
- chk-4 (BMI, printed p .070): Welch t = 1.8459 on 36.90 df gives p = 0.07295, a difference of 0.0029. The Welch rounding envelope contains the printed value. Verified as a tolerance check.

Participant-flow arithmetic was also checked without a verdict code. Sixty screened minus seven excluded leaves 53. Fifty-three minus one decliner and two lost before randomization gives 50, which equals 21 plus 29. Seventeen plus 23 completers gives 40, which equals 18 males plus 22 females. The power calculation of 46 plus two added per group gives 50. The derived dropouts are 4 tart cherry (21 minus 17) and 6 placebo (29 minus 23).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path used for each check: printed group summaries, then a derived t statistic and degrees of freedom, then a recomputed two-sided p-value, then a comparison at three decimals. The rounding sensitivity was bounded by a corner search over plus or minus 0.05 on each of the four printed values in a row. This search covers 16 corners and is a bounding exercise, not an exhaustive search of the rounding cube.

Under this search, the pooled-variance envelope for body mass is 0.1499 to 0.1650, which contains .157. The Welch envelope for body mass is 0.1360 to 0.1505, which does not. For fat-free mass the pooled range is 0.1687 to 0.1976 and the Welch range is 0.1612 to 0.1897, and both contain .181. For body fat the pooled range is 0.4807 to 0.5389, which contains .508. For BMI the Welch range is 0.0543 to 0.0959, which contains .070, while the pooled range of 0.0719 to 0.1191 does not.

No single t-test variant reproduces all four printed values within the rounding envelope. Pooled-variance matches body mass, fat-free mass, and body fat, and Welch matches BMI. An approximate variance-ratio screen computed from the printed SDs (not Levene's test, which needs raw data) gives F = 0.622 for body mass (two-sided p about 0.33), F = 0.783 for fat-free mass (about 0.62), F = 0.829 for body fat (about 0.71), and F = 0.373 for BMI (about 0.048). This pattern would be consistent with a per-row variant choice of the kind SPSS makes after Levene's test. That explanation is a hypothesis; it is not verified.

## Falsification Checks & Alternative Explanations

Age and height were not counted as checks. For age (printed .185), the pooled-variance p is 0.1740, a difference of 0.011, and the rounding envelope of 0.1535 to 0.1963 contains the printed value. For height (printed .581), the pooled-variance p is 0.5725, a difference of 0.0085, and the envelope of 0.5518 to 0.5935 contains the printed value. Because the point differences exceed the 0.005 tolerance used by the nhst check, these rows were reported but not counted.

The completer count is an alternative source of difference. If Table 1 used the 21 and 29 randomized participants, or a different subset, the p-values would change. This alternative was not tested because the Table 1 sample is not printed.

The Methods list Mann-Whitney U and Wilcoxon tests. If any Table 1 p-value came from a nonparametric test, the t-based recomputation would not apply to that row. The four rows checked are consistent with t tests, but this does not rule out a nonparametric source.

Discrepancies seen but not counted. In Table 2, the Wingate Relative Peak Power row for the tart cherry group at 1 h post is printed as "-0.92 (079)", where the SD is presumably 0.79. Tables 2 and 3 report mixed factorial ANOVA p-values for group, time, and interaction; these were not recomputed because the F statistics and degrees of freedom are not printed. Table 3 marks unmeasured timepoints with "***", which the table note explains.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of four Table 1 p-values under standard t-test variants, using completer counts from the Results text. It does not evaluate the randomization procedure, the blinding, the mixed ANOVA results in Tables 2 and 3, the secondary sleep and readiness analyses, or the adverse-event reporting. No raw data, analysis code, or statistical output was available. The ClinicalTrials.gov record and the supplementary file were not compared in this audit.

The overall verdict of REPRODUCED_CLEAN rests on four checks, each verified at the printed precision or within the rounding envelope described above. This meets the two-check minimum for that verdict. The checks are arithmetic consistency checks on printed values; a different sample for Table 1 would change the derived values.
