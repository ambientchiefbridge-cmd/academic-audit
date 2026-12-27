# Audit Report: Arsenic exposure and risk of nonalcoholic fatty liver disease (NAFLD) among U.S. adolescents and adults: an association modified by race/ethnicity, NHANES 2005-2014.

- Work ID: `nutr-pmc5769436`
- Track: `nutrition-epi`
- DOI: `10.1186/s12940-017-0350-1`
- PMCID: `PMC5769436`
- Journal: Environmental health : a global access science source

## Target Work & Canonical Source Anchors

The paper reports a cross-sectional analysis of urinary inorganic arsenic and serum alanine aminotransferase (ALT) in National Health and Nutrition Examination Survey participants, 2005-2014. The canonical source is the PMC JATS XML record (`pmc_pmc5769436`, `jats_xml`, SHA-256 `63a0a6267ada505e2aeb44c1356f360127f652f805507a7b4ce7246182ebd1ea`). The audited text is the abstract, the Methods and Results sections, Tables 1 to 4, and the table footnotes in that record. No supplementary file was retrieved, and no NHANES microdata were retrieved, so no value could be recomputed from individual records. The published PDF was not used.

The paper prints one analytic sample size in three places: 8518 in the Abstract and in the Table 1 caption, and 8516 in the Study population subsection. Table 1 prints a separate Missing row of 647 for poverty-income ratio (PIR), and the Study population subsection describes that category as kept in the sample.

## Audited Claims & Verbatim Quotes

Sample size, Abstract: "for a final sample of 8518."

Sample size, Methods: "leaving a final sample of 8516."

Table 1 caption: "Characteristics ( n = 8518)", under the heading "Characteristics of NHANES 2005-2014 unweighted sample."

Table 1, PIR block: "< 1.3 2607 (21.6) 1.3- < 3.5 2852 (34.8) ≥ 3.5 2412 (43.6) Missing 647".

Table 1, other blocks: female 4524 (53.1); ethnicity 3579 (42.0), 1828 (21.5), 1624 (19.1), 770 (9.0), 717 (8.4); weight status 3319 (39.0), 2480 (29.1), 2719 (31.9).

Abstract, Results: "Among all, aOR of elevated ALT were higher among those in the highest vs. lowest arsenic quartile (referent), 1.4 (95% confidence interval [CI]: 1.1, 1.7)."

Abstract, race strata: "Mexican Americans, 2.0 (CI: 1.3, 3.1) and non-Hispanic whites only, aOR 1.4 (CI: 1.1, 1.8)."

Table 4 "All" row, fourth quartile: 827 (35%), aOR 2.0 (1.2, 3.4).

## Deterministic Forensic Verification

Seven checks are sealed. Six are contingency checks on Table 1 percentages: three single-row checks for the PIR rows, each of which fails, and three passing blocks (sex, ethnicity and weight status) covering nine rows. The seventh is a matched sample-size comparison between the Methods text (8516) and Table 1 (8518), which fails. Each failing row is sealed as its own check, as the rules require.

Each Table 1 percentage was recomputed as count / 8518 and compared with its printed value at the printed decimal. The sex row gives 53.11 (printed 53.1). The ethnicity rows give 42.02, 21.46, 19.07, 9.04 and 8.42 (printed 42.0, 21.5, 19.1, 9.0 and 8.4). The weight-status rows give 38.96, 29.11 and 31.92 (printed 39.0, 29.1 and 31.9). All twelve rows of these blocks reproduce, and the block counts sum to 8518.

The PIR block does not reproduce. Its counts are 2607, 2852 and 2412, with 647 Missing, and they sum to 8518 with the Missing row. Over 8518, the three counts give 30.61, 33.48 and 28.32 percent, against printed values of 21.6, 34.8 and 43.6. Over the block sum of 7871, the counts give 33.12, 36.23 and 30.64 percent. Neither denominator reproduces any printed value. For each printed percentage, the denominator needed to produce it from its own count is about 12,069 (21.6 percent), 8,195 (34.8 percent) and 5,532 (43.6 percent), and the rounding range for the first is 12,042 to 12,097 (count 2607). These implied denominators differ from one another and from every total printed in the paper.

Table 2 and Table 3 subgroup Ns sum to 8518 within each variable (age 2063 + 6455; sex 3994 + 4524; race 3579 + 1828 + 1624 + 770 + 717; weight status 3319 + 2480 + 2719; PIR 2607 + 2852 + 2412 + 647). All 32 printed means in Tables 2 and 3 lie inside their printed 95% CIs. These are containment checks and were not sealed.

Table 4 subgroup counts add up exactly. The four quartile totals of the All row (506, 644, 736, 827) equal the sums of the race rows and of the weight-group rows in each quartile, and the obese-only race rows (1067, 726, 554, 255 and 117) sum to 2719, the printed obese N. The obese-only quartile counts (201, 317, 355 and 382) equal the Obese row. The Table 4 footnote defines each percentage as the cases divided by the total in that arsenic quartile and subgroup. The quartile totals in each subgroup are not printed, so the percentages cannot be bound to a printed denominator (see below).

All 42 printed adjusted odds ratios in Table 4 lie inside their CIs, and each printed value agrees with the geometric midpoint of its CI within the rounding of the printed limits. None of the Table 4 odds ratios was sealed, because the check is containment and midpoint agreement only, and no printed p-value is available for a substantive test.

Rows run: 12 Table 1 percentage rows (all run), 42 Table 4 odds ratio rows (containment and midpoint), 32 Table 2 and Table 3 means (containment), and 56 Table 4 quartile-specific percentages (feasibility only). Rows sealed: 12 Table 1 percentage rows across six checks (three failing, three passing blocks) and one matched count check.

Unsealed discrepancies, with the reason for each:

1. Table 4, underweight/normal weight, second quartile: "144 (7%)". The quartile denominators are not printed, so no kernel check can bind them. The other three underweight/normal quartile cells (146 at 19%, 168 at 20%, 183 at 21%) require quartile denominators of about 749 to 789, 820 to 862 and 851 to 893. Together with the 3319 total, these leave a second-quartile denominator between about 776 and 900. At that denominator, 144 cases correspond to 16.0 to 18.6 percent, not 7 percent. The count 144 is consistent with the All row (644) and with the other two weight groups (183 and 317), so the printed percentage is the value in question. A count-and-percentage mismatch of this size would close with a single changed or dropped digit (for example 17 or 18 in place of 7). Reason for not sealing: cannot be bound, because the quartile denominator is not printed.

2. Abstract, "Among all ... 1.4 (95% CI: 1.1, 1.7)" against the Results text and the Table 4 "All" row, which both give 2.0 (1.2, 3.4) for the fourth quartile. The two estimates have the same outcome, sample and quartile contrast, and both are followed by the same interaction p of 0.07. The body of the paper never prints 1.4 (1.1, 1.7) for all participants. The printed adjustment sets differ: the Abstract lists age, sex, income and weight category, while the Results sentence and the Table 4 footnote also list race/ethnicity and survey cycle. The Abstract list may be a shortened description, since its race-specific estimates match Table 4 exactly, but the paper does not say so. Reason for not sealing: the matched comparison requires the same stated adjustment, and the printed adjustment sets are not the same. The direction and significance agree; the size of the headline estimate does not.

3. Results, overall geometric means: "21.5 U/L (21.2, 21.8)" for ALT and "3.8 mcg/L (3.5, 4.1)" for inorganic arsenic. No table prints an overall value to compare against. The analyses are sample-weighted, so a subgroup weighted-mean conservation check is not substantive. Reason: no printed overall raw mean, and the estimates are weighted.

4. Weight-status cut-points. The Methods define normal as BMI 18.5 to under 25, overweight as 25 to under 30, and obese as 30 or higher. Table 1 labels the groups as below 25.9, 25.9 to 29.9, and above 30, and Table 3 uses "≥30". This is a definitional difference in labels, not a numerical discrepancy, and was not sealed.

5. The Methods exclusions (939, 2330, 100 and 629) sum to 3998, but no starting N is printed, so the final 8518 cannot be reconciled with a total.

6. The Abstract values for Mexican Americans (2.0, 1.3 to 3.1) and non-Hispanic whites (1.4, 1.1 to 1.8) match Table 4 exactly. This is a text-table match only and is not an independent recomputation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All values in this section are printed in the paper or derived from printed values by division. No value was read from a figure image, and the paper contains no figures. The PIR percentages would reproduce from the printed counts only if the denominators were about 12,069, 8,195 and 5,532, which cannot be the same group and cannot be any printed total. Allowing for rounding of the printed percentages to one decimal, the implied denominators for the first row range from 12,042 to 12,097, and the printed percentage is therefore not produced by any single denominator in the table.

If the three PIR rows were recomputed over 8518, the values would be 30.6, 33.5 and 28.3 percent. The printed values sum to 100.0 percent over the three non-missing groups, which is consistent with percentages of the 7871 non-missing participants, but the counts give 33.1, 36.2 and 30.6 percent over that block. No denominator was found that reproduces the printed row values, so the mechanism of the mismatch cannot be identified from the paper.

For the sample size, the 2-participant gap between 8516 and 8518 is below any rounding tolerance for a count. A printed count of 8516 would change no printed percentage in Table 1 at one decimal. It would therefore not change any printed value in the table, but it conflicts with the Abstract and Table 1 count.

## Falsification Checks & Alternative Explanations

The PIR discrepancy was tested against the alternative that the PIR percentages are weighted estimates. The Methods state that sampling weights were applied to all analyses, but the Table 1 caption states that the sample is unweighted. The sex, ethnicity and weight-status percentages in the same table reproduce exactly from the unweighted counts over 8518, so the table is internally consistent with the unweighted reading for every block except PIR. The paper does not state that the PIR percentages alone were weighted. The check was therefore sealed. Each failing row was rerun over the block sum (7871) as well as over 8518, and neither reproduces the printed value.

The sample-size discrepancy was tested against the alternative that 8516 is the analytic count for a further restricted model. No such count is printed, the Methods name no additional exclusion, and every subgroup table in the paper sums to 8518 (Table 2 age and sex, Table 4 race and weight). The discrepancy is sealed as a text-table mismatch.

The Table 4 quartile percentage in the underweight/normal weight row was tested against the alternative that quartile denominators are not the group totals. The footnote defines each percentage as cases divided by the total in that quartile and subgroup, and the quartile counts add to the printed totals, so the groups are partitions of the weight stratum. Under that definition the 7 percent value is not reachable. The value remains unsealed only because the quartile denominators are not printed and no kernel binding is available.

The Abstract "Among all" odds ratio was tested against the Results text and the Table 4 All row. The values differ (1.4 against 2.0). The Abstract lists a smaller adjustment set than the Results text and the table footnote, so the comparison was not sealed. The paper's statement that the interaction by race is borderline (p = 0.07) cannot be checked, because no interaction table is printed.

## Limitations & Scope of Verdict

This verdict covers only the printed numbers in the JATS record: the abstract, the Methods and Results text, Tables 1 to 4, and their footnotes. No NHANES microdata, no survey weights, and no supplementary file were retrieved, so the weighted estimates cannot be recomputed. The geometric means and p-values in Tables 2 and 3 cannot be tested without standard errors. The Table 4 odds ratios can be tested only for CI containment and midpoint agreement. Quartile-specific percentages in Table 4 are not testable because their denominators are not printed.

The sealed findings concern descriptive counts and one sample-size statement. They do not bear on the sign or significance of the arsenic association, because the odds ratios themselves pass the containment and midpoint checks and no sealed check touches the regression estimates. The unsealed Table 4 cell and the adjustment question in the Abstract may bear on the reported quartile-4 odds ratio for all participants and should be reviewed against the authors' data before any conclusion is drawn about the overall estimate.

The verdict is FINDING_CONFIRMED with three sealed PIR rows and one sealed sample-size mismatch, all tier 2 table arithmetic, and none affecting the headline arsenic-ALT association as printed. Neutral language is used throughout, and every statement is limited to printed values and deterministic recomputation.
