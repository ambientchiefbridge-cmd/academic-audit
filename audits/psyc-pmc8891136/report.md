# Audit Report: Mentalizing During Social Interaction: The Development and Validation of the Interactive Mentalizing Questionnaire.

- Work ID: `psyc-pmc8891136`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2021.791835`
- PMCID: `PMC8891136`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8891136` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8891136&retmode=xml` (SHA-256: `99aace81d2d875db4ab9a528a3f33fb7e1c967f3af6469174630cf6e1e6f32c4`)

The paper reports four online studies of a 20-item self-report scale, the Interactive Mentalization Questionnaire (IMQ), with three subscales (IMQ_SO, IMQ_OS and IMQ_SS). Study 1 is an exploratory factor analysis with n = 332. Study 2 is a confirmatory factor analysis with n = 417, with correlations to other measures. Study 3 pairs participants in a one-shot offer game and relates the subscales to game behavior and to ratings of confidence and happiness. Table 1 gives the Study 3 sample as n = 450 (218 proposers). Study 4 repeats the game with all offers rejected; Table 1 gives its n as 299. The JATS full text gives received 2021-10-09, accepted 2021-12-24 and published 2022-02-17. The supplementary figures and tables are linked from the article but are not in the cached source, so no value was taken from them or from any figure image.

## Audited Claims & Verbatim Quotes

Claim 1, proposers and the deception index. The paper reports a one-sample test of the deception index, printed as "t(217) = 5.4, p < 0.001, Cohen's d = 0.37, 95% CI = 0.10–0.22", with a mean of 0.16 and a standard deviation of 0.4.

Claim 2, group comparisons by offer outcome. For proposers the paper reports "t(37) = 0.85, p = 0.40" for total IMQ, "t(39) = 1.12, p = 0.27" for IMQ_SS, and "t(38) = 0.17, p = 0.86" and "t(40) = 0.17, p = 0.86" for two rows that both carry the label IMQ_OS. For responders it reports "t(48) = 0.85, p = 0.63" for total IMQ, "t(50) = 1.54, p = 0.13" for IMQ_SO, "t(49) = 0.08, p = 0.93" for IMQ_SS, and "t(47) = 6.50, p = 0.007, Cohen's d = 0.43, 95% CI = –1.69 to 1.84" for IMQ_OS.

Claim 3, happiness ratings. The paper reports "t(33) = 8.01, p < 0.001, Cohen's d = 2.32, 95% CI = 1.64–2.76" for proposers and "t(47) = 6.50, p < 0.001, Cohen's d = 1.01" for responders. The responder happiness and the responder IMQ_OS result share the same printed statistic, t(47) = 6.50.

Claim 4, factor structure. The paper reports "χ2(167) = 393.044, p < 0.001" (Study 2), "χ2 (167) = 563.91, p < 0.001" (Study 3) and "χ2(167) = 426.27, p < 0.001" (Study 4), with RMSEA values of 0.057, 0.073 and 0.07 respectively.

Claim 5, sample composition. Table 1 gives n = 332, 417, 450 and 299 across the four studies. The Study 2 text gives "67.8% male" for n = 417.

## Deterministic Forensic Verification

Method. Five printed statistics were sealed as checks with the kernel `nhst` check. Each check takes a printed test statistic and its degrees of freedom and recomputes the p-value, then compares it with the printed p at the printed precision. Three checks are t-tests (proposers total IMQ, proposers IMQ_SS and responders IMQ_SO) and two are chi-square fit statistics (Study 2 and Study 3 CFA). Every source quote was produced with `desk.py quote`. All five return REPRODUCED_CLEAN from the kernel.

Rows run. The precheck pass scanned 16 candidate statistics and listed five as flagged and ten as clean; its clean list is capped at ten entries. I also ran the Study 4 chi-square (426.27) through the same kernel check. In total 18 rows were run. Five were sealed: t(37) = 0.85, p = 0.40 (recomputed 0.4008); t(39) = 1.12, p = 0.27 (recomputed 0.2696); t(50) = 1.54, p = 0.13 (recomputed 0.1299); chi-square 393.044 with df 167, p < 0.001; and chi-square 563.91 with df 167, p < 0.001. The remaining consistent rows (t(217) = 5.4, t(217) = 4.52, t(33) = 8.01, t(47) = 6.50 with p < 0.001, and the Study 4 chi-square) were not sealed, because a single kernel check is reported only where the printed precision supports a clean comparison for that row.

Printed p-values that do not reproduce. Two rows do not reproduce at the printed precision, after the rounding of the test statistic is included:

- t(48) = 0.85 with printed p = 0.63. The recomputed two-sided p is 0.400. The printed p is the value that fits the descriptives: a Welch test on the printed means and SDs, with 37 rejected and 195 accepted offers, gives t = 0.475, df = 48.2 and p = 0.637. The printed statistic 0.85 equals the proposer statistic t(37) = 0.85, so it looks like a copied number.
- t(47) = 6.50 with printed p = 0.007. The recomputed two-sided p at df 47 is below 1e-7. The same Welch reconstruction gives t = 2.42, df = 45.0 and p = 0.020 for this comparison. The printed statistic 6.50 equals the responder happiness statistic, so it also looks like a copied number. The printed p of 0.007 would need a statistic near 2.82 and is not reproduced by the reconstruction, although both values are below 0.05.

Neither mismatch changes a significance decision at 0.05, so both are listed here and are not sealed.

The precheck also flagged t(38) = 0.17 and t(40) = 0.17 (printed p = 0.86), and t(49) = 0.08 (printed p = 0.93). Those three are consistent once the rounding of the statistic is included. The recomputed p-values are 0.866, 0.866 and 0.937, and the rounding ranges (plus or minus 0.005 on the statistic) overlap the printed p-values. The precheck flags came from the default three-decimal p setting.

Group comparisons rebuilt from the printed descriptives (derived by me; not kernel-verified; not sealed). The paper states that 84% of 232 responders accepted, which implies about 195 accepted and 37 rejected offers (36 to 38 rejected after rounding). The fractional-looking degrees of freedom (47 to 50) are those of a Welch unequal-variance test on groups of this size, not of a pooled test on about 50 people.

(a) Responder happiness, t(47) = 6.50. Means 3.77 (SD 1.11) and 2.29 (SD 1.29) give a Welch t of 6.54 with df 46.7. This reproduces.

(b) Responder IMQ_SO, t(50) = 1.54, p = 0.13. Means 15.88 (SD 3.83) and 14.78 (SD 3.96) give t = 1.59, df 51.7 and p = 0.117, close to the printed values.

(c) Responder IMQ_SS, t(49) = 0.08, p = 0.93. The reconstruction gives t = 0.10, df 52.8 and p = 0.92, close to the printed values.

(d) Responder IMQ_OS. The reconstruction gives t = 2.42 and p = 0.020, not t = 6.50. The direction and the decision at 0.05 are unchanged.

(e) Proposer happiness, t(33) = 8.01. Means 4.23 (SD 0.82) and 2.03 (SD 1.49) give t = 8.02 with df 33.1 if 31 of 218 offers were rejected. The paper does not print that count. The printed overall mean of 3.53 does not fit a split of 31 and 187, which would give 3.92.

(f) Deception index. The printed mean of 0.16 and SD of 0.4 give t = 5.91 at n = 218. Allowing for rounding of both values, t can lie between about 5.1 and 7.0, so the printed 5.4 is compatible.

(g) Fairness contrast, t(217) = 4.52. The printed 95% interval of 0.05 to 0.17 around a difference of 0.11 implies a t near 3.6, and at most about 4.3 after rounding. The decision is unchanged.

Interval and effect-size statements that do not agree with the printed test (derived from the printed text):

- The IMQ_OS interval for responders, -1.69 to 1.84, has a midpoint of 0.08, while the printed group difference is 17.92 minus 16.15, or 1.77. The interval is not centered on the difference and includes zero, which is inconsistent with the printed p = 0.007. The Welch reconstruction gives an interval of about 0.30 to 3.24.

Other printed values checked by hand (derived, not kernel-verified):

- Study 2 male percentage. The text gives 67.8% male for n = 417. The nearest integer counts are 282 (67.6%) and 283 (67.9%); neither gives 67.8%. Table 1 gives 31.65% female, which implies 68.35% male.
- Table 1 female percentages reproduce from the printed counts: 126 of 332 (37.95%), 132 of 417 (31.65%), 170 of 450 (37.78%) and 128 of 299 (42.81%).
- Degrees of freedom 167 are consistent with a three-factor model of 20 items with the standard covariance count (210 unique moments less 43 free parameters).

Label and reporting issues in the text (recorded as text issues only; none enters a sealed check):

- The label IMQ_OS appears for both t(38) and t(40), where the second row is presumably IMQ_SO. The text says "IMQ_OS: t(38)" and "IMQ_OS: t(40)".
- The Study 1 BIC is printed as "--607.081".

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for the sealed checks: the printed statistic and printed degrees of freedom produce a recomputed p-value, which is compared with the printed p at the printed precision. The five sealed rows pass under the rounding bounds given above, so no counterfactual value is needed for them.

For the rows that do not reproduce, the sensitivity values are these. For t(48) = 0.85, a printed p of 0.63 requires a statistic near 0.49, close to the 0.475 obtained from the descriptives. For t(47) = 6.50 with p = 0.007, the printed p requires a statistic near 2.82, against 2.42 from the descriptives. Varying the number of rejected offers from 36 to 38 moves the IMQ_OS statistic between 2.39 and 2.45 and its p-value between 0.021 and 0.018, so the conclusion does not depend on the exact split.

Every number in this section is either printed in the paper or derived by me from printed values as stated above. No values were read from figure images.

## Falsification Checks & Alternative Explanations

Test variant. The sealed t-rows assume a two-tailed test. The printed p-values for t(37), t(39) and t(50) match two-tailed p-values at those statistics, and the one-tailed alternative would give roughly half of each value. The one-tailed reading is therefore ruled out for these three rows. For t(48) = 0.85, the printed p of 0.63 matches neither tail at df 48.

Degrees of freedom. The responder comparisons print df 47 to 50 although 232 responders took part. A Welch test on groups of about 37 and 195 gives df between 45 and 53, so no exclusion is needed to explain them. The paper does not name the Welch test; this is inferred from the numbers. A pooled test on all 232 responders would have df 230.

Chi-square scaling. The CFA statistics are Satorra-Bentler scaled. The check uses the printed statistic and df as printed and compares only the printed p-value bound, so a different scaling would change the statistic without changing the bound.

Multiplicity. The text reports these comparisons without a named correction for the set of group t-tests. No corrected p-value is assumed for any row.

## Limitations & Scope of Verdict

The verdict covers the five sealed checks and the printed values in the cached JATS full text. It does not cover the supplementary figures and tables (not in the cache), the OSF data deposit (not accessed) or any raw data. The verdict is REPRODUCED_CLEAN for the five sealed rows only. Most of the group comparisons are also consistent with their printed descriptives under a Welch test. The exceptions are two responder rows whose printed t statistics appear to be copied from other rows, the IMQ_OS interval, which does not fit its own group difference, and the fairness interval. A reader who relies on the responder IMQ_OS result should note that the printed descriptives support a smaller effect statistic (about 2.4) than the printed 6.50, with the same decision at 0.05. The group sizes used here are derived from a rounded acceptance rate and should be checked against the authors' data.
