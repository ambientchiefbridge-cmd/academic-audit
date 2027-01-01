# Audit Report: Disability, quality of life, productivity impairment and employer costs of migraine in the workplace.

- Work ID: `psyc-pmc8061063`
- Track: `psych-behavior`
- DOI: `10.1186/s10194-021-01243-5`
- PMCID: `PMC8061063`
- Journal: The journal of headache and pain

## Target Work & Canonical Source Anchors

- `pmc_pmc8061063` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8061063&retmode=xml` (SHA-256: `1785ff91853f15f087678139157094198da55351c930c23abf8ce495c395c08c`)

The target is a cross-sectional survey of employees at one Japanese information technology company, conducted between May and September 2018. The survey classified respondents by ICHD-3 beta criteria into migraine (M), tension-type headache (TTH), both (M/TTH), other headache (HA) and no headache (NHA). The analysed sample is 2,458 cases, drawn from 2,494 responses after excluding 36 cases that lacked overtime-hours data or age and gender. The article reports descriptive tables (Tables 1 to 5), a logistic regression of migraine trigger factors (Table 6), and an economic loss estimate. The analysis was run in Stata 15 on non-missing data.

The source used for every check is the full-text JATS XML cached under the anchor above. Supplementary tables cited in the text (working hours and overtime by group, and the symptom list) were not retrieved, and the figures were not read as data.

## Audited Claims & Verbatim Quotes

The claims audited were the group percentages and counts in Table 1, the response and analysis counts in the Abstract and Methods, the age range of respondents stated in the Methods and in the Discussion, the standard deviations in Table 5, and the odds ratios, confidence intervals, z values and p values in Table 6. Text values were compared with the matching table cells: the Abstract figures 2,458, 2,494, 13%, 53%, 4%, 205 and 123 match Table 1; the economic figures 238.3, 90.2, 375.4 and 2,217 US$ match Table 4; and the sex-specific M/TTH shares in the Results, 3.1% (61 of 1,963 men) and 5.5% (27 of 495 women), reproduce from the counts.

The quotations that the checks rest on are these. Table 1 prints "Number, n (%) 328 (13) 1300 (53) 88 (4) 360 (15) 382 (15) 2458". The Methods state "the age of the participants was between 22 and 66 years old". The Discussion states "The age range of respondents in this study was 25 and 65". The Discussion also states "Amongst the 2458 respondents (98.5% of those surveyed) 17% had migraine". The Results state "We received 2494 responses from the questionnaire. The analysis was performed on 2458 cases excluding 36 cases". Table 5 prints "Burden on others, mean (SD) 1.6 (0.8) 1.2 (0.5) 1.5 (0.8) 1.4 (9.8)" and "Lack energy, mean (SD) 2.8 (1.0) 1.8 (9.9) 2.7 (0.9) 2.3 (1.0)". The Methods state that the five answers "Always", "Often", "Sometimes", "Rarely" and "Never" "were scored as 5, 4, 3, 2, and 1, respectively". The Table 5 footnote states "Continuous variables are reported as mean (SD) for non-missing observations".

## Deterministic Forensic Verification

Six checks are sealed in this bundle. Five are FINDING_CONFIRMED and one is REPRODUCED_CLEAN. Counts below were taken from the final bundle.

Table 1 percentages were run on all five rows (contingency, denominator 2,458). Four rows reproduce under conventional rounding of the exact values: 328 gives 13.34%, printed 13; 1,300 gives 52.89%, printed 53; 88 gives 3.58%, printed 4; 360 gives 14.65%, printed 15. These four are sealed as one passing check. The fifth row, 382, gives 15.54%, which rounds to 16 and is printed as 15. That row is sealed as a failing check.

The Discussion percentage 98.5% of 2,494 surveyed was run as a contingency check with the counts 2,458 and 36. The exact value is 98.56%, which rounds to 98.6 at one decimal. It is sealed as a failing check.

The Table 5 means and standard deviations were run on all 20 cells (four groups by five items) against the largest standard deviation that any integer distribution on a 1-to-5 scale can have with that mean, using each group's Table 1 count as n and the mean's rounding bounds; the sprite_milp check runs the same bound as an exact integer program. Eighteen cells are feasible. Two cells are not: HA Burden on others (mean 1.4, SD 9.8) and TTH Lack energy (mean 1.8, SD 9.9). Both are sealed as bounded-distribution checks (sprite_milp), which test whether any integer distribution on the 1-to-5 scale can have the printed mean and SD. The largest SD any 1-to-5 distribution can have with a mean of 1.4 is 1.26, and with a mean of 1.8 it is 1.64.

The Methods age range was compared with the Discussion age range using the matched mode of the claim-consistency check. The lower bounds differ by 3 years (22 and 25), which exceeds the matched tolerance of 1 year (two half-units of 0.5 for integer ages). This is sealed as a mismatch. The upper bounds (66 and 65) differ by 1 year, which lies within the tolerance and is not sealed.

The ten odds ratios in Table 6 were recomputed by hand. For each row, the z value was obtained from the log odds ratio divided by its standard error on the log scale, and the two-sided p value was obtained from that z. The centre of the log confidence interval was compared with the log odds ratio. All ten rows reproduce at the printed precision: z to two decimals, p to three decimals, and the log midpoint to within 0.0001. These ten rows were run by hand and are not sealed as checks.

Table 2 through Table 5 report one-way ANOVA p values with Bonferroni post hoc tests. The group n for each continuous variable is not printed because the footnote states that the means use non-missing observations. Without the n for each variable, the F statistic cannot be recomputed from the printed summaries, so none of these p values was tested. The Table 1 sex and age rows were not recomputed: the overall age mean is not printed.

Rows run: 5 Table 1 percentages (4 passing rows sealed as one check, 1 failing row sealed); 1 Discussion percentage (failing, sealed); 20 Table 5 cells (18 feasible, 2 failing, both sealed); 2 age-range bounds (1 failing sealed, 1 within tolerance); 10 Table 6 rows (all consistent, hand-run, not sealed). Sealed checks: 6 in total, 5 of them FINDING_CONFIRMED.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The Table 1 row for NHA would print 16 under conventional rounding. Any count from 357 to 380 would print as 15% of 2,458, so the printed count of 382 is 2 above the largest count consistent with the printed 15%. The paper does not state a rounding rule. The five printed percentages sum to exactly 100, and they reproduce under largest-remainder rounding (13, 53, 4, 15, 15). That method is a computed alternative, not a statement by the authors, and it is disclosed here as the only alternative under which the printed row fits. It was not used to clear the check. If largest-remainder rounding is the authors' method, the printed row is correct and the check would be withdrawn.

The 98.5% figure would be consistent with a count of 2,457 of 2,494 (98.52%), or with truncation of 2,458 of 2,494 to one decimal (98.5%). The paper does not state a rounding or truncation rule. Under conventional rounding the sentence should read 98.6%.

For the two standard deviations, the bounds do not depend on n. A mean of 1.4 on a 1-to-5 scale, with rounding to one decimal, permits an SD no greater than 1.26. The printed SD of 9.8 is about 7.8 times that bound. A mean of 1.8 permits an SD no greater than 1.64, and the printed 9.9 is about 6.0 times that bound. No value of n changes either conclusion, because the bound is set by the item range and the mean.

For the age range, the printed Methods bounds (22 and 66) and the printed Discussion bounds (25 and 65) cannot both describe the same analysed sample. If the Methods values describe the analysed sample, the Discussion lower bound should be 22. If the Discussion values describe it, the age-22 respondent must belong to the 36 excluded cases, but the Results say those cases lacked age and gender information. The paper does not state which statement is intended.

The Table 5 impossibilities are independent of the headline comparisons in the Abstract, which concern the odds of migraine and the cost estimates. The standard deviations do enter the printed ANOVA p values, which cannot be recomputed here, so the effect of the two SD values on the printed significance statements is unknown. The headline impact is recorded as unclear for that reason.

## Falsification Checks & Alternative Explanations

The Table 1 mismatch was tested against other denominators the paper could plausibly use. Using the 2,494 responses as the denominator gives 15.32% for NHA (printed 15, so it fits) but gives 52.13% for TTH (printed 53, so it does not). The row set therefore does not use 2,494 as its denominator. The 2,458 analysed cases reproduce all four passing rows under conventional rounding, and 2,494 does not.

The 98.5% mismatch was tested against the sentence that explains the 36 excluded cases. Those exclusions are stated as lacking overtime information and age or gender, so they are part of the 2,494 and do not change the fraction. No missing-data footnote alters the 2,458 count.

For the two SD values, the alternative explanation is a decimal slip in the printed value. That is a matter of what the authors intended, not something the table itself shows. The check reports the printed value and its bound only.

For the age range, the alternative explanation is that the Discussion reports an analysed subset. The Methods, however, state that the 36 excluded cases lacked age information, so the lower bound of 22 in the Methods must belong to an analysed case. The upper bounds of 66 and 65 differ by one year, which is within the matched tolerance, so that pair was not sealed.

For Table 6, the odds ratios were tested against the z and p values. The Methods name Stata 15 for the analysis, the printed z values follow from the printed standard errors, and all ten rows are internally consistent, so no alternative test was needed. The text statement that age, gender, lack of sleep, completed project and skipped meals were significant at p below 0.05 agrees with the printed p values for those five rows.

The Table 2 to Table 5 ANOVA p values were not tested because the group n for each outcome is not printed, and the ANOVA F statistic was therefore not recomputable. A plausible alternative, that the Table 1 group counts are the n for every outcome, was not confirmed by the paper and was not used.

## Limitations & Scope of Verdict

The verdict covers the full-text article as cached from PubMed Central. Supplementary tables were not retrieved, so the working-hours analysis, the symptom list and the per-group detail in the supplement were not checked. The figures were not read as data, including the symptom figure and the consultation figure.

Only printed values were tested. The group n for each continuous outcome is not printed, so the ANOVA p values and the Bonferroni post hoc results could not be recomputed. The economic loss estimates, which depend on wage data and on the Japan-wide extrapolation, were not recomputed because the wage inputs are not printed. The prevalence and population-extrapolation statements were not tested against external data.

The five FINDING_CONFIRMED checks are all small. The two SD values and the age-range mismatch are table and text arithmetic issues. The two percentage checks are rounding-level differences, and the paper does not state its rounding or truncation rule, so each finding is stated with the alternative that reproduces it. The headline impact is recorded as unclear because the SD values feed printed significance tests that cannot be recomputed from the printed summaries.
