# Audit Report: Influence of teacher autonomy support in feedback on high school students' feedback literacy: the multiple mediating effects of basic psychological needs and intrinsic motivation

- Work ID: `educ-pmc11347947`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1411082`
- PMCID: `PMC11347947`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc11347947` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11347947&retmode=xml` (SHA-256: `474105122e7cfc288044b2b2cdedddd8cb7296ebc20810c4e7cc9c9988265462`)

The target is a 2024 cross-sectional survey of 704 Chinese senior high school students (319 male, 385 female) that tests a mediation model linking teacher autonomy support in feedback to feedback literacy through basic psychological needs and intrinsic motivation. The analysed text is the PMC full-text JATS record above. Tables 1 and 2, the Methods paragraphs on the bootstrap procedure and the Results paragraphs on sample composition and mediation effects were read. Figure 1 (the M5 path diagram) was not read from its image, and the supplementary material was not retrieved. The raw survey data were not available to the audit.

![Mechanism of the sealed containment rows](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

1. Table 2, model M1 (no mediator), path TSA → FL: B = 0.639, 95% CI [0.323, 0.438], B% = 100.00. Quoted from the table body in the cached JATS record, source anchor `chk-table2-m1-estimate-outside-ci`.
2. Table 2, model M1a (modified M1), path TSA → FL: B = 0.634, 95% CI [0.314, 0.430], B% = 100.00. Source anchor `chk-table2-m1a-estimate-outside-ci`.
3. Methods, bootstrap procedure: "Bootstrap self-sampling with 2000 replications, and set the Confidence Interval (CI) to 95%." The paper does not name the interval type.
4. Results, mediation effects: the text reports the M5 effects (0.175, 0.070, 0.092 and 0.017) with the same intervals as Table 2, and shares of 49.44%, 19.77%, 25.99% and 4.80%.
5. Sample: "A total of 720 high school students were invited"; 16 questionnaires removed; 704 valid; response rate 97.78%. Sex split 319 male and 385 female; grade split 306, 202 and 196.
6. Sample overall mean and SD (M = 17.38, SD = 1.09), with the sex and grade subgroup means and SDs quoted in the Results paragraph. Source anchors `chk-subgroup-sex-weighted-mean-sd` and `chk-subgroup-grade-weighted-mean-sd`.

## Deterministic Forensic Verification

Rows run: the 12 path rows of Table 2 (models M1, M1a, M2, M3, M4, M5) were run through the regression containment check at a 95% level. Two rows failed and were sealed as findings. The other ten lie inside their printed intervals. Containment alone is not substantive, so the ten passing rows are reported but not sealed. Sealed: 4 checks in total. Two are findings (M1 and M1a). Two are passing subgroup weighted-mean checks (sex split and grade split), each of which reproduces.

Table 1: the 78 off-diagonal Pearson correlations among the 13 variables were recomputed as two-tailed t-tests at N = 704 (the paper states no tails; the one-tailed p values are smaller and reach the same star level). Every printed star level agrees with the computed p, with *** requiring p < 0.001 in all 78 rows; the smallest absolute r carrying *** is 0.285, with p below 0.001. None of these rows was sealed because they pass and are not needed for the verdict.

Subgroup checks: sex split implied weighted mean 17.379 against printed 17.38, feasible SD range 1.085 to 1.0955 containing 1.09. Grade split implied weighted mean 17.382 against printed 17.38, feasible SD range 1.0826 to 1.0958 containing 1.09. Counts: 319 + 385 = 704; 306 + 202 + 196 = 704; 704 + 16 = 720; 704 / 720 = 97.78%; 319 / 704 = 45.31%.

Mediation shares: the M5 total implied by the four printed M5 effects is 0.175 + 0.070 + 0.092 + 0.017 = 0.354. The shares 49.44%, 19.77%, 25.99% and 4.80% reproduce from it. The M2, M3 and M4 shares also reproduce from their printed effects (74.05% and 25.95%; 61.39% and 38.61%; 79.60% and 20.40%).

Rows that miss or sit near a threshold: M1 (0.639 against 0.323 to 0.438) and M1a (0.634 against 0.314 to 0.430) miss. The M5 chain effect TSA → BPN → IM → FL has a lower interval limit of 0.003, close to zero, but it excludes zero as the text states. No other interval comes within 0.02 of a limit.

Model fit: the chi-square ratios and N = 704 give RMSEA = sqrt((chi2/df − 1) / N) of 0.083, 0.069, 0.062, 0.060, 0.052 and 0.050 for M1, M1a, M2, M3, M4 and M5. The printed RMSEA values agree for M1, M1a, M2 and M3 (0.083, 0.069, 0.062 and 0.060) but not for M4 (printed 0.071, computed 0.052) or M5 (printed 0.068, computed 0.050). No chi-square or df is printed, and the kernel has no fit-index check, so this is unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

For M1 the printed point estimate 0.639 lies 0.201 above the printed upper limit 0.438. The implied standard error is (0.438 − 0.323) / 3.92 = 0.0293, so the estimate lies 6.85 implied standard errors outside the interval. Over the half-unit rounding of the printed numbers the minimum gap is 0.200. For M1a the printed estimate 0.634 lies 0.204 above the upper limit 0.430; the implied standard error is 0.0296, the distance is 6.89 implied standard errors, and the minimum gap over rounding is 0.203.

Alternatives considered. (a) A symmetric Wald interval would be centred on the printed estimate. The printed intervals are centred at 0.3805 (M1) and 0.372 (M1a), so no symmetric interval of the printed width contains the printed estimate. (b) The bootstrap interval type (percentile, bias-corrected or other) is not stated. A percentile interval always brackets the bootstrap centre, and a bias-corrected interval shifts by the estimated bias. To place the printed estimate outside the printed interval, either would need a bootstrap bias of about 6.9 implied standard errors, which the paper does not report. (c) A misprint in either the estimate or the interval is possible. The paper does not show which printed number is wrong; any printed estimate between 0.323 and 0.438 would be inside its interval. (d) A change of scale is possible. In models M2, M3 and M5 the printed effects sum to 0.370, 0.373 and 0.354 (derived), and all three totals lie inside both the M1 and the M1a intervals. The two intervals are therefore on the same scale as the effects of the later models, while 0.639 and 0.634 are not; a standardized estimate printed beside an unstandardized interval would give this pattern, but the table labels one B column and states no change of scale. None of these alternatives clears the containment failure in the printed table.

Sensitivity of the headline claims: the Results text does not quote the M1 or M1a coefficients. The headline mediation effects, their intervals and their shares come from model M5, and those rows pass containment and reproduce their shares. The sealed findings therefore affect the reference models rather than the headline mediation estimates, and the headline impact is recorded as does_not_affect_headline.

Sensitivity of the subgroup checks: the sex and grade splits reproduce on the printed rounding, so no alternative denominator or weighting scheme is needed to explain them.

## Falsification Checks & Alternative Explanations

Table notes: no table note is printed under Table 2. The caption names the test as a significance test and effect value of each model fitness index and mediation effect based on the stepwise method. The interval type is not named in the caption, the table, or the Methods. The bootstrap procedure (2000 replications, 95% level, CI excluding 0 as the test) is quoted in the audited claims.

Alternative explanations for the two failing rows were listed in the counterfactual section. None of them, including a different interval construction, reproduces a printed interval that contains the printed estimate. The paper does not state an adjustment that would move a point estimate outside its interval.

Alternative explanations for the RMSEA mismatch (M4 and M5) include a different sample size for those models or a different chi-square computation. The paper prints the same N for all models, and the chi-square values are not printed. This is recorded as unsealed.

Not sealed, with reasons: the ten passing containment rows (containment alone is not substantive); the 78 Table 1 correlations (pass, not needed for the verdict); the text-to-table matches for the M5 effects and shares (text against table, shown by hand); the Figure 1 path coefficients (the image was not read, and the text values are not checked against it); the RMSEA values for M4 and M5 (no kernel check for fit indices).

## Limitations & Scope of Verdict

The verdict covers the printed content of the cached full-text record: Tables 1 and 2, the Methods paragraphs on the bootstrap and the statistical software, and the Results paragraphs on the sample and the mediation effects. It does not cover the supplement, the Figure 1 image, the survey instruments, or the raw data, none of which were available to the audit. The interval type for the bootstrap is not stated, so the finding rests on the printed interval and the printed estimate alone. The fit-index checks could not be run because the chi-square values and degrees of freedom are not printed for each model. The verdict is a statement about the printed numbers, not about whether the study's conclusions hold.

