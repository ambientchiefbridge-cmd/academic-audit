# Audit Report: Associations between modes of cannabis use and cannabis use disorder: Evidence from the 2022 to 2023 United States National Survey on Drug Use and Health.

- Work ID: `nutr-pmc13395235`
- Track: `nutrition-epi`
- DOI: `10.1111/add.70474`
- PMCID: `PMC13395235`
- Journal: Addiction (Abingdon, England)

## Target Work & Canonical Source Anchors

- `pmc_pmc13395235` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13395235&retmode=xml` (SHA-256: `80698733893e4a236d8e396ed0a69346c8d3913393b703028ed95b04a82f4bd9`)

The target is a cross-sectional analysis of the 2022 to 2023 National Survey on Drug Use and Health (NSDUH) by Baral and colleagues, dated 2026-05-26 in the cached editorial metadata. The analytic population is past-year cannabis users aged 18 and older. Table 1 and Table 3 print an unweighted n of 25,549 and a weighted n of 58,850,309. The Methods section gives an unweighted n of 25,578, a difference of 29 that matches the excluded others-only group. The primary exposure is a six-category mode-of-use variable, and the outcome is past-year DSM-5 cannabis use disorder (CUD). The cached JATS full text contains three tables and four figure images. The five supplementary files were listed in the cache but were not fetched.

## Audited Claims & Verbatim Quotes

The audit covered five printed odds-ratio and confidence-interval pairs. Four are rows of Table 3 and one is stated in the Results text.

- Table 3, multi-mode row: "4.14 (2.91-5.90) <0.0001".
- Table 3, smoke-only row: "2.98 (2.02-4.39) <0.0001".
- Table 3, vape/dab-only row: "1.89 (1.09-3.29) 0.02".
- Table 3, near-daily/daily row: "6.68 (5.77-7.75) <0.0001".
- Results text, multi-modal combination: "(AOR = 19.74; 95% CI: 9.11-42.75)", compared with oral/mucosal + topicals users.

The Methods sentence used as the falsification anchor reads: "Survey-weighted univariable and multi-variable logistic regression estimated the association between modes of cannabis use and past-year CUD in the overall sample". Each quote was extracted with `desk.py quote` and matched against the cached XML.

The CUD prevalence values (30.3%, 40.5%, 28.9%, 24.3%) and the severity percentages appear in Figures 1 to 3. The figure images were not read, so those values are not part of any verdict.

## Deterministic Forensic Verification

Five checks used the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode, with `decimals` set to 2, `ratio_kind` set to OR, and `ci_level` set to 0.95. Each returned no anomaly and is scored REPRODUCED_CLEAN. The kernel asks whether the printed ratio sits near the log-scale midpoint of its interval, whether any asymmetry is larger than rounding can explain, and whether a printed p-value agrees with the interval. The implied log-scale midpoints are 4.144, 2.978, 1.894, 6.687, and 19.735. These are derived from the printed bounds. The printed ratios differ from them by 0.03% to 0.21%. The largest asymmetry z is 0.0141, against a flag threshold of 0.35.

Further arithmetic was run by hand, outside the kernel, and is reported as derived values. The six weighted mode counts in Table 1 sum to 58,850,308, which is one less than the printed total of 58,850,309. The unweighted counts sum to 25,549. Each weighted percentage in Table 1 matches its weighted count over the printed total to one decimal place: smoke-only 30.001% (printed 30.0), vape-only 3.375% (printed 3.4), oral/mucosal-only 11.541% (printed 11.5), dab-only 0.520% (printed 0.5), topicals-only 0.674% (printed 0.7), and multi-mode 53.889% (printed 53.9). The Discussion states that 62.8% of near-daily/daily users and 18.9% of other users met CUD criteria. Weighting these by the printed near-daily/daily share of 25.9% gives an overall prevalence between 30.20% and 30.34% under half-unit rounding of each input. That interval contains the printed overall 30.3%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the kernel path. A printed ratio and its bounds are converted to a log-scale midpoint, the midpoint is compared with the printed ratio, and an implied Wald p-value is compared with the printed p-value. No step needed a counterfactual value, because no anomaly was flagged. The differences between printed ratios and log-scale midpoints are small, at most 0.21% in these five rows. For the vape/dab-only row, the implied Wald p-value at the printed values is 0.0239, which rounds to the printed 0.02. Under half-unit rounding of the ratio and both bounds, the range is 0.0226 to 0.0253. That range straddles the 0.025 rounding boundary, so the printed 0.02 agrees with the nominal computation but not with every rounding combination. For the three rows printed as below 0.0001, the unfloored implied p-values are 3.3e-15, 3.5e-08, and 1.7e-140 (the row ratio of 2.98 gives the largest of the three), all below the printed bound. The kernel floors implied p-values at 1e-15, so the value it returns for the near-daily/daily row (1e-15) is a floor and not the computed value. The unfloored values are in the counterfactual summaries of the proof file.

The Results-text ratio for the multi-modal combination (19.74) has the smallest asymmetry in the set. A separate pair is printed in the Results text for vape + oral/mucosal (AOR 3.78, 95% CI 1.97 to 8.93). Its log-scale midpoint is 4.19, and its asymmetry z is 0.27, which is below the kernel threshold of 0.35. It was not one of the audited checks and was not scored. It is listed among the discrepancies below.

## Falsification Checks & Alternative Explanations

The kernel's falsification fields for REPRODUCED_CLEAN require a methods quote, and each check records the Methods sentence quoted above. These checks test arithmetic consistency among printed values. They do not test whether the model specification is valid, whether covariate adjustment was sufficient, or whether the survey variance was estimated correctly.

Symmetric intervals on the log scale are what Wald-type intervals produce, which is the likely source of the pattern here. An asymmetric interval, such as the vape + oral/mucosal pair, could come from a profile-likelihood or Firth-type method or from rounding. The Methods do not name the interval method, so the audit cannot tell these explanations apart. The derived frequency-stratified prevalence agrees with the printed overall 30.3%, which shows that the Discussion percentages and Table 2 are consistent with each other. It does not show that frequency adjustment removes the mode association. The Discussion names cross-sectional design and reverse causation as limits, and the audit does not evaluate either.

## Limitations & Scope of Verdict

The verdict covers the arithmetic consistency of five printed ratio-and-interval pairs, together with the Table 1 weighted percentages and the Discussion frequency percentages. It does not reproduce the NSDUH analysis. The public NSDUH microdata were not downloaded, the logistic models were not refit, and the Rao-Scott chi-square p-values in Tables 1 and 2 cannot be recomputed from the printed weighted counts because the design effects are not printed. The survey design degrees of freedom are not reported, so no t-based regression check was run.

Figures 1 to 4 were not read as images, so the CUD prevalence and severity values that appear only in figures are unverified. The multi-mode combination odds ratios printed only in Figure 4 are not checked, except the one stated in the Results text. The five supplementary files, including Tables S1 to S3, were not fetched.

Discrepancies noted but not counted. The Methods unweighted n of 25,578 differs from the 25,549 printed in Tables 1 and 3 and the abstract, a difference of 29 that matches the excluded others-only group. The weighted mode counts sum to one less than the printed total. In Table 2, the oral/mucosal-only column of cannabis-use-motive rows sums to 99.0%, while the other columns sum to 100.0% within rounding; three values rounded to one decimal cannot account for a 1.0-point gap. The "All medical cannabis use" row of Table 2 repeats the "Medical-only" row exactly. Several Table 3 rows have layout faults: the non-metro reference row is shifted and the unadjusted p-value cell for alcohol use disorder is empty. The Results text gives 11.5% and 7.2% for the multi-mode group under the phrase "moderate-to-severe", without naming which figure is moderate and which is severe, so that labeling could not be confirmed. The vape + oral/mucosal AOR of 3.78 is noted above.
