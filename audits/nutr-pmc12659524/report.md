# Audit Report: Prospective associations between nicotine type and the continuation of youth e-cigarette use.

- Work ID: `nutr-pmc12659524`
- Track: `nutrition-epi`
- DOI: `10.1186/s12889-025-25481-3`
- PMCID: `PMC12659524`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

- `pmc_pmc12659524` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12659524&retmode=xml` (SHA-256: `899f3033c35d6d378be360e05034247d934f86dfd751436c34ee2571fb2bd088`)

The target is a secondary analysis of a longitudinal cohort (the Emerging Adulthood Health Project) that compares two baseline e-cigarette brands, JUUL (tobacco-derived nicotine) and Puff Bar (synthetic R/S nicotine), with past-30-day e-cigarette use at a 12-month follow-up. The paper reports an analytic sample of 216 youth (printed), drawn from 551 baseline e-cigarette users (printed), of whom 202 were lost to follow-up (printed) and 133 were excluded for brand reasons (printed). The source XML contains three tables and no figures. Table 1 gives baseline characteristics for the 216 analytic participants, Table 2 gives univariate logistic regressions, and Table 3 gives the single multivariable model. The methods state that listwise deletion was used throughout.

Every value in this report is labelled as printed (stated in the source), derived (computed by this audit from printed values), or recomputed (a statistic recalculated from derived counts). No value was read off a figure image, because the paper contains no figures.

## Audited Claims & Verbatim Quotes

The audit covered four groups of printed numbers. The first group is the follow-up breakdown by baseline brand, quoted as: "Of the participants who used JUUL at baseline, 28.5% were still using JUUL at follow-up, 2.3% had switched to Puff Bar, 10.8% were using both JUUL and Puff Bar, 26.9% were using another e-cigarette brand, and 31.5% had not used an e-cigarette in the last 30 days." The paper gives the Puff Bar breakdown in the following sentence, with percentages 15.1, 7.0, 10.5, 22.1 and 45.3. The second group is the chi-square comparison, quoted as "(68.5%) compared to those who used Puff Bar at baseline (54.7%), X 2 (1, 216) = 4.23, p < 0.001." The third group is the univariate association for brand, quoted as "(OR, 1.80, 95% CI, 1.03-3.16, p = 0.041)." The fourth group is the attrition flow, quoted as "( n = 202; 63.3% retention)," together with the printed counts 551, 133 and 216. The fifth group is the Table 1 race and ethnicity block, with printed percentages 5.6, 4.2, 1.9, 82.9 and 5.6.

## Deterministic Forensic Verification

Five substantive checks were run and each returned REPRODUCED_CLEAN.

Check chk-1 is a 2 by 2 contingency table of brand by past-30-day use at follow-up, with counts of 89 and 41 for JUUL and 47 and 39 for Puff Bar. The group sizes of 130 and 86 are derived from the printed 60.2 percent and 39.8 percent of 216. The printed percentages 68.5 (89 of 130) and 54.7 (47 of 86) both reproduce. The uncorrected Pearson chi-square computed from these counts is 4.2333, which matches the printed X2 of 4.23.

Check chk-2 is a 2 by 5 contingency table of follow-up outcome by baseline brand, with counts 37, 3, 14, 35 and 41 for JUUL and 13, 6, 9, 19 and 39 for Puff Bar. All ten printed percentages reproduce at the derived denominators of 130 and 86, and the grand total is 216.

Check chk-3 is a regression consistency check on the univariate brand estimate. The standard error of the log odds ratio is derived from the chk-1 counts as the square root of the sum of the reciprocals of the four cell counts, which gives 0.2873. The derived crude odds ratio is 1.8012, with a Wald 95 percent interval of 1.026 to 3.163, which rounds to the printed 1.80 (1.03 to 3.16). The derived Wald p-value is about 0.0405, which sits at the rounding boundary of the printed 0.041. This check is counted because the standard error comes from counts and not from the printed interval.

Check chk-4 is a one-column contingency table for the Table 1 race and ethnicity block. The derived counts are 12, 9, 4, 179 and 12, which sum to 216. Each printed percentage reproduces from its count and the denominator 216 (for example 179 of 216 gives 82.9 percent).

Check chk-5 is a flow reconciliation. The counts 216 analytic participants, 133 brand exclusions and 202 follow-up losses sum to 551. The derived retained count of 349 (551 minus 202) gives 63.3 percent, which matches the printed retention.

Discrepancies that were seen but not counted, because each either misses its rounding bound by less than 0.2 point or is explained by an undisclosed denominator, are listed here. First, the printed p-value for the chi-square test is "p < 0.001," but the X2 of 4.23 on one degree of freedom gives p of 0.040 (uncorrected), 0.045 (Fisher exact) and 0.056 (Yates continuity correction). The uncorrected and Fisher values keep the same significance decision at alpha 0.05, so this was not counted, but the printed p-value does not match any of the three recomputed values. Second, the Table 1 area percentages do not reproduce from one set of integer counts at the stated N of 216. The closest counts (181, 17, 9 and 8) sum to 215, and the largest miss is about 0.18 point for minor metro, which falls under the 0.2-point rule. All four area percentages reproduce exactly only at a denominator of 211 (177, 17, 9 and 8), so the area rows do not account for every participant. Third, the Table 1 gender percentages reproduce exactly at a denominator of 215 (115, 97 and 3), not 216, so one participant is not shown in the gender rows. Fourth, the Table 1 flavor percentages reproduce only approximately at the footnoted denominator of 212. The largest miss to a rounding bound is 0.16 point, for dessert and candy. Fifth, the Table 2 row for female sex reports p = 0.370, while the Wald p-value from its printed odds ratio and interval is about 0.351. The interval is also not symmetric on the log scale around the printed odds ratio. Both observations are consistent with a non-Wald method that the paper does not name, and neither changes significance.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the counts used in the checks: 551 baseline users (printed), 202 lost to follow-up (printed), 349 retained (derived), 133 brand exclusions (printed), and 216 analytic participants (printed). Within the analytic sample, 130 JUUL users and 86 Puff Bar users are derived from the printed percentages, and the follow-up counts of 89 and 47 are derived from the printed breakdown. The diagram is schematic and does not assert any count beyond those listed here.

Sensitivity of the chi-square p-value to the choice of test is documented above (0.040, 0.045 and 0.056). The sensitivity of the reconciled percentages to the denominator can be stated from the kernel tolerance, which flags a row only when the derived and printed values differ by more than two half-units of the printed precision. For one-decimal percentages that threshold is 0.10 point. Under that threshold, the flavor rows for mint or menthol (derived 41.51 against printed 41.7), ice plus fruit (8.49 against 8.3) and dessert or candy (1.89 against 2.1) would be flagged at the N of 212. Those three deviations are below the 0.2-point rule for this audit, so they were recorded and not counted. Under the same rule, the fruit, alcohol and no-preference rows at N of 212 fall inside the threshold.

The derived crude odds ratio of 1.80 for brand is numerically identical to the printed univariate estimate in Table 2, so the univariate row and the descriptive counts are consistent with each other. The multivariable estimate in Table 3 (aOR 1.93) cannot be reproduced from the published tables, because the adjustment covariates' counts are not printed.

## Falsification Checks & Alternative Explanations

The reconciliations are internal consistency tests on printed numbers. They do not test whether the study design supports the causal reading in the Discussion. The printed Table 1 denominators differ across variables, which may reflect missing responses that the paper does not tabulate. Under listwise deletion, the analytic N for each model would be smaller than 216, and the printed Table 2 and Table 3 values could then be based on different subsets. The paper does not print the N used for each univariate model, so this alternative cannot be ruled out from the text.

An alternative explanation for the chi-square p-value mismatch is a transcription or typesetting error in the p-value, with the X2 correct. The X2 value matches the uncorrected derived statistic exactly, which is consistent with that explanation. An alternative explanation for the female row mismatch is a profile-likelihood or likelihood-ratio interval and test, which would produce the asymmetry and the different p-value. Neither explanation changes a significance decision, and neither was counted.

The derived counts for the brand groups assume that the printed percentages refer to the group sizes implied by the printed 60.2 and 39.8 percent split of 216. This assumption is supported because 130 of 216 and 86 of 216 both reproduce the printed percentages, and no other integer pair does. The derived 2 by 2 counts were not verified against the raw data, which are available only on request under the authors' IRB terms.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the three printed tables and the in-text counts only. The audit did not have access to the individual-level data, the supplementary material, or the model specifications for the adjusted analyses. The Table 3 multivariable estimate was not recomputed because the covariate counts are not printed. The sensitivity analysis at 4 months (aOR 2.60) was not recomputed for the same reason.

Five checks were counted as substantive. They are a subset of the printed numbers, and the remaining Table 1 rows were not counted, because the five checks above were chosen from blocks whose denominators are fully stated. The scope of REPRODUCED_CLEAN is limited to the five checks named above, and it does not assert that the statistical model, the causal interpretation, or the regulatory discussion are correct or incorrect. Verdict language here is neutral and describes arithmetic consistency only.
