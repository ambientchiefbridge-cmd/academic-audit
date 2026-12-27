# Audit Report: Large Scale Population Assessment of Physical Activity Using Wrist Worn Accelerometers: The UK Biobank Study.

- Work ID: `appl-pmc5287488`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0169649`
- PMCID: `PMC5287488`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc5287488` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5287488&retmode=xml` (SHA-256: `5fccff45a1592b0e2e30dd0199ffa480a2ac59df2935aacbdc16f48b828c8eaa`)

The target is a 2017 cross-sectional report of wrist-worn accelerometer data from UK Biobank participants aged 45 to 79. The article reports 236,519 invitations, 106,053 agreements to wear a monitor, 103,712 datasets received, 103,578 participants in the Table 1 analysis (caption n = 103,578), and 96,600 participants with good wear-time compliance used for the acceleration summaries. Table 1 gives median wear time and mean vector magnitude (mg, mean and SD) by age band, sex, time of day, day of week and season. The analysis is audited from the cached full-text JATS XML only. The supplementary file was not downloaded, and the UK Biobank records were not retrieved.

## Audited Claims & Verbatim Quotes

The following printed statements were extracted with the verified quote tool and used as locators. Spacing in the source XML is reproduced as printed (for example "m g").

1. Results, wear-time paragraph: "We removed 6978 (6.7%) participants who had insufficient wear data for our remaining analyses on accelerometer measured physical activity." (locator 0 of `chk-wear-excluded-share`)
2. Abstract: "96,600 participants (93.3%) provided valid data for physical activity analyses." (locator 2 of `chk-wear-excluded-share`)
3. Table 1 caption: "... stratified by sex: The UK Biobank study 2013-2015 (n = 103,578)." (locator 1 of `chk-wear-excluded-share`)
4. Results, sex and age paragraph: "in the sub-group of 96,600 participants who had good wear time compliance." (methods quote for both checks)
5. Table 1, row 45-54: "31.2 +- 8.7 31.1 +- 9.7 (n = 12,586) (n = 8655) (n = 11,572) (n = 7838)" (locator 0 of `chk-age45-54-weighted-mean-sd`)
6. Results, age paragraph: "The mean physical activity in the age group 45-54 years was 31.17 m g (SD 9.10)" (locator 1 of `chk-age45-54-weighted-mean-sd`)

Other printed statements that were tested by hand are listed in the inventory of the proof file with their status.

## Deterministic Forensic Verification

Two kernel checks were run and sealed, and both reproduce. No check failed, so no finding was sealed.

- `chk-wear-excluded-share` (`contingency`): row [6978, 96600] with the printed row total 103,578. Recomputed: 6978 / 103,578 = 6.737%, which prints as 6.7; 96,600 / 103,578 = 93.263%, which prints as 93.3. The row sums to the printed total exactly. Result: reproduced.
- `chk-age45-54-weighted-mean-sd` (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`): women n = 11,572, mean 31.2, SD 8.7; men n = 7,838, mean 31.1, SD 9.7. The overall n of 19,410 is not printed. It was taken as the sum of the two printed cells, which equals the complete 45-54 acceleration set inside the printed analysis set of 96,600. Recomputed weighted mean: 31.160. Under half-unit rounding of the subgroup means, the implied weighted mean lies between 31.110 and 31.210, and the printed 31.17 lies inside that range. Recomputed pooled SD: 9.117, with bounds of about 9.067 to 9.167 from the rounding of the subgroup means and SDs. The printed 9.10 lies inside that range. Result: reproduced.

Hand computations, not sealed as kernel checks, are listed here with the numbers from the calculation.

- Table 1 count blocks: women and men counts in the wear-time and acceleration blocks, for age and for season, sum to 58,223 + 45,355 = 103,578 (wear) and 54,387 + 42,213 = 96,600 (acceleration). All four blocks match their printed totals. These are count-only sums and establish the denominators.
- Participant flow: 103,712 - 123 (aged under 45) - 8 (calibration not possible) - 3 (unreliable device data) = 103,578. The text states eleven exclusions after the 123, of which eight and three, so the flow closes.
- Insufficient stationary data: 2887 + 154 + 8 = 3049, matching the printed 3,049. The eight are the calibration exclusions named in the participant paragraph. 3049 / 103,578 = 2.94% and 3049 / 103,712 = 2.94%, both printing as 2.9%.
- Response: 106,053 / 236,519 = 44.84%, printing as 44.8%. The "45%" printed in the Discussion is the same figure rounded to whole percent. The abstract places the 44.8% beside the count of datasets received ("103,712 datasets were received (44.8% response)"). Datasets received over invitations would be 43.85%, but the Results define the 44.8% as the share who agreed to wear a monitor (106,053 of 236,519), so the abstract figure is explained by the paper's own definition and is not sealed as a finding.
- Per-decade change: 2.35 / 31.17 = 7.54% (bounds 7.52% to 7.56%), printing as 7.5%.
- Sex differences, pooled SD of the two sexes weighted by n: 0.011 (45-54), 0.036 (55-64), 0.135 (65-74), 0.150 (75-79). Their mean is 0.083, and rounding bounds on the mean run from about 0.072 to 0.094. The printed 0.01 to 0.15 range and mean of 0.09 are inside those bounds.
- Age effect sizes: n-weighted pooled SD between adjacent decades gives 0.254, 0.331, 0.382 for women (mean 0.323) and 0.252, 0.392, 0.354 for men (mean 0.332). The 45-54 against 75-79 contrast gives 0.86 for women and 0.885 for men. The printed values are 0.89 and 0.9.
- Wear-time decline: 2 hours 18 minutes is 138 minutes, which is 1.37% of 168 hours and 1.39% of the 165.6-hour median. The printed 1.6% implies a denominator of about 139 to 149 hours, which no printed quantity gives.
- Overall medians: men 166.3 hours and women 165.6 hours cannot be derived from the printed age-band and season-band medians.

Rows run: 2 kernel rows (both sealed, both reproduced), and about 20 hand-computed rows. Rows near a rounding threshold: the per-decade 7.5% (upper bound 7.56% would print 7.6), and the sex-difference mean of 0.09 (point value 0.083, upper bound 0.094).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two reconciliations: the Table 1 denominator of 103,578 splits into 6,978 removed and 96,600 retained, and the 45-54 subgroup cells pool to a mean of 31.16 that rounds to the printed 31.17.

Sensitivity of the denominator: if the percentages were taken over the 103,712 datasets received instead, 96,600 would be 93.14%, which prints as 93.1 and not 93.3. The printed 93.3% therefore identifies 103,578 as its denominator. The removed share, 6,978, is 6.73% of 103,712 and 6.74% of 103,578, which both print as 6.7, so only the retained share separates the two denominators.

Sensitivity of the weighted mean: the printed subgroup means carry one decimal, so the weighted mean is known only to about plus or minus 0.05. The weighted mean is a convex combination, so it lies between 31.1 and 31.2 for any positive weights. The printed 31.17 would need a women share of about 0.70 if the means were exact. The count share is 11,572 / 19,410 = 0.596. The check therefore has limited power: it can detect gaps larger than about 0.1 mg, and it does not test the weights beyond that. No counterfactual value is needed because both checks reproduce.

Sensitivity of the wear-time percentage: the 1.6% per decade cannot be reproduced under any of the printed denominators. A denominator of 143.75 hours, the centre of the implied range, is not stated in the article.

## Falsification Checks & Alternative Explanations

- Denominator alternatives for the 6.7% and 93.3% shares: the 103,578 denominator reproduces both printed values, while 103,712 reproduces only 6.7% and gives 93.1% for the retained share. No alternative denominator reproduces both.
- Missing-data disclosure for the weighted mean: the article states that 6,978 participants with insufficient wear data were removed. The acceleration cells sum to the printed 96,600 analysis set, so the 45-54 cells are the complete analysed subset in that age band. The overall 45-54 n is not printed, and it is derived from the cells. This is the basis for running the check.
- Sibling splits: the check was run on the sex split within 45-54, which is the only overall mean the article prints. The other age bands have no printed overall mean, and the time-of-day, day and season rows have no printed overall mean. Their sibling conservation checks therefore have no printed value to test, and no sibling failure was found.
- Effect sizes: the article says "Cohen's d" but does not state how the pooled SD was formed for the age, time-of-day, day and season comparisons. The sex-difference values reproduce with an n-weighted pooled SD. The age values (0.89, 0.9) do not reproduce with either n-weighted or equal-weight pooling, so they were not sealed. The time-of-day, week/weekend and season values compare the same participants, and the paired standard deviation is not printed, so they cannot be recomputed from Table 1.
- Wear-time percentage: 1.6% per decade has no stated denominator, and the implied range of about 139 to 149 hours matches no printed quantity. It is listed as untested, not as a finding.
- Compliance percentage: the 80.6% of participants wearing the device for at least 150 hours is shown only in Figure 3. The count behind it is not printed, so it cannot be tested. The figure was not read.
- Intercoder or other agreement statistics: none are present in this article.

No kernel check failed. The alternative explanations for the untested rows are stated above, and none of them changes the two reproduced checks.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed numbers in the cached full-text article: the denominators of the wear-time shares, the pooled mean and SD of the 45-54 acceleration subgroup, and the participant flow. It does not assess the wear-time criteria, the calibration method, the choice of the 72-hour rule, the imputation of non-wear segments, or the handling of the 96,600 subset. Those are methods questions that the article describes and that were not re-executed, because the raw UK Biobank records were not retrieved.

The supplementary file was not downloaded, so any supplementary table that might print counts or effect sizes was not read. Figure 3, which carries the 80.6% compliance figure, and the other figures were not read.

Only two kernel checks are substantive. Both are sealed and both reproduce. The printed means and SDs carry one decimal, so the weighted-mean test can detect gaps only at about the 0.1 mg level. The sex-difference effect sizes reproduce only at the level of rounding. The age, time-of-day, day, season and wear-time-decline numbers were not sealed because the method or denominator is not stated, and they should not be read as confirmed or contradicted by this audit.
