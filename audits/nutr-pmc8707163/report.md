# Audit Report: Impact of a Virtual Culinary Medicine Curriculum on Biometric Outcomes, Dietary Habits, and Related Psychosocial Factors among Patients with Diabetes Participating in a Food Prescription Program.

- Work ID: `nutr-pmc8707163`
- Track: `nutrition-epi`
- DOI: `10.3390/nu13124492`
- PMCID: `PMC8707163`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc8707163` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8707163&retmode=xml` (SHA-256: `31455ce4819c3a8c9671e35a7e6ba70d12b733c59b59f3bfeac4408df852f062`)

The target is a 2021 pilot report in Nutrients. It describes a five-session virtual culinary medicine curriculum delivered to adults with diabetes who were enrolled in a clinic food prescription program. The design has two parts: a quasi-experimental comparison of electronic-record biometric outcomes between a culinary group and a food-prescription-only group, and a one-group pre-post survey of diet and psychosocial outcomes in the culinary group. The paper prints six tables and no figures. The only source used is the JATS XML record listed above. Supplementary files were not retrieved, and no raw data were available.

The paper states its own denominators in the text. Section 2.2 reports 41 baseline survey completers, 35 patients who participated in the program, and 29 post-intervention survey completers. The Table 6 caption gives the same baseline n of 41 and post n of 29. Table 3 prints column totals of 114, 35 and 79. Table 4 prints an HbA1c n of 108.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages in Table 3 and Table 6, the p-value printed for the racial/ethnic difference in Table 3, the participant counts cited in the Results text for Table 3, and the unadjusted confidence interval printed for the homemade-meals item in Table 6. The Results text states that the baseline characteristics are shown in Table 3, with the sentence "Participant characteristics at baseline are shown in Table 3 (n = 33 in the APHL group, n = 75 in the food Rx-only group)." The Table 3 column headers print "(n = 35)" and "(n = 79)" for the same two groups. The Table 6 row for making homemade meals reads, in the unadjusted column, "0.36 (0.11, -0.61)". The estimate lies between 0.11 and 0.61 only if the sign of the upper bound is read as positive, so the printed interval is not consistent with the estimate as printed.

## Deterministic Forensic Verification

Each printed percentage was recomputed from its printed count and from the sum of its own block, as the table presents it. Table 6 contributed 206 cells: 103 baseline and 103 post-intervention cells. The block sums were 41 for baseline and 29 for post-intervention in most blocks, with 40 or 29 in some blocks where the paper's items were unanswered by some participants. Of these 206 cells, 20 do not reproduce at the printed decimals, 8 in the baseline column and 12 in the post-intervention column. Nineteen of the twenty failing cells were sealed as separate contingency checks. The twentieth, a baseline cell in the 'Use knife skills' block, is listed as unsealed: its denominator of 29 is the sum of three printed counts, the paper does not print that total, and a two-operand binding cannot express it. The largest-remainder method, which forces each block to total 100.0, reproduces the printed values in eight of the fifteen failing blocks. The remaining seven blocks do not reproduce under that method either. Because the largest-remainder method is not one of the genuine non-findings listed in the audit method, the failing cells are kept as findings, and the pattern is reported here as a possible explanation for the rounding.

Table 3 HbA1c block was run by script. Its total column sums to 108 (1, 52 and 55), the APHL column to 33, and the Food Rx column to 75. Three cells do not reproduce: the total prediabetes cell, printed as 0.09, where the count of 1 over 108 gives 0.926; the total 6.5 to under 9% cell, printed as 48.2, where 52 over 108 gives 48.148; and the Food Rx prediabetes cell, printed as 1.4, where 1 over 75 gives 1.333. The other Table 3 categorical blocks for gender, race/ethnicity, food insecurity, blood pressure and BMI were recomputed by hand from their block sums and reproduce at the printed precision.

Table 3 p-values were recomputed from the printed counts with the test named in the table footnote, the chi-square test, in its Pearson form. The printed gender p of 0.077 reproduces (Pearson 0.0767). The food insecurity p of 0.428 reproduces (Pearson 0.4275), as do the blood pressure p of 0.261 (Pearson 0.2609) and the BMI p of 0.722 (Pearson 0.7217). The age p of 0.377 reproduces as a pooled two-sample t-test from the printed means, standard deviations and group sizes of 35 and 79 (t = 0.886, df = 112). The racial/ethnic p of 0.049 does not reproduce. The Pearson chi-square gives 0.164 for the printed counts, the likelihood-ratio form gives 0.176, the Yates-corrected form gives 0.274 and the Fisher exact test gives 0.229. Allowing the one unassigned APHL participant and the four unassigned Food Rx participants to fall into either race category, in every combination tested, gave no Pearson p between 0.0485 and 0.0495.

Table 4 weighted means were checked for each sibling split. For the age and gender splits, the subgroup counts sum to the overall n for each outcome, and the weighted subgroup means reproduce the printed overall means within two half-units of the printed two-decimal values (0.01); the largest gap is 0.0058, for gender and BMI. For the race/ethnicity split, the counts sum to 103 for HbA1c, 96 for SBP and DBP, and 92 for BMI, against overall n values of 108, 100 and 96. For the food insecurity split the counts sum to 107 for HbA1c, 99 for SBP and DBP, and 95 for BMI. Because the paper does not explain the unassigned participants, the weighted-mean comparison for these two splits is inconclusive. A single unassigned participant would need an HbA1c of about 14.1 to close the food insecurity HbA1c gap, which is possible but not established.

The Table 6 unadjusted confidence interval for the homemade-meals item was tested with a regression consistency check that compares the estimate with its printed interval. The estimate of 0.36 does not lie inside the printed interval from 0.11 to -0.61, so the check fails. The adjusted estimate for the same item, 0.34 (0.08, 0.60), is internally consistent and is the one the Results text cites.

Two text-to-table count comparisons were sealed. The Results text cites 33 APHL participants and 75 Food Rx participants for Table 3, while the Table 3 column headers print 35 and 79. Both values are cited for the same baseline characteristics, so each group was sealed as a matched count mismatch. The Table 3 HbA1c block sums to 33 and 75 for the same two groups, and Table 5 uses the same 33 and 75 for its baseline biometric counts. The paper does not state whether the header counts refer to a different population, so this mismatch is recorded without an explanation from the paper.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed percentage findings are all single-cell mismatches. The distance from the exact value to the printed value ranges from 0.052 to 0.110 percentage points for the Table 6 cells, which exceeds the half-unit of 0.05 that applies to the one-decimal printed values in every case. Each sealed Table 6 row was rerun with alternative denominators. For the vegetable baseline row with count 1 and printed 2.5, the only whole-number denominator that reproduces the printed value is 40, and at n = 40 the other items of that block, 11 at 26.8 and 29 at 70.7, do not reproduce (11/40 = 27.5, 29/40 = 72.5). For the Food Rx prediabetes cell, denominators from 69 to 74 reproduce the printed 1.4, but at those denominators the Food Rx count of 37 in the 6.5 to under 9% row gives between 50.0 and 53.6 percent, not the printed 49.3 percent. No whole-number denominator reproduces any other sealed cell at its printed precision.

The Table 3 race/ethnicity p-value has a different mechanism. The printed p of 0.049 would indicate a difference at the 0.05 level. The printed counts give a Pearson p of 0.164. The sensitivity analysis above shows that allocating the unassigned participants to either race category does not move the Pearson p into the range of the printed value. The printed value is therefore not reproduced by any of the tests named or implied by the paper for the printed counts.

The text count mismatch has a simple mechanism. If the Results text describes the set of participants with HbA1c data, the figures of 33 and 75 would match the Table 3 HbA1c block and Table 5. The paper does not state this, so the mechanism is untested.

## Falsification Checks & Alternative Explanations

The percentage findings were sealed as contingency checks with a single printed count row, the printed block sum as the denominator, and the printed decimals. The rerun under a largest-remainder rounding scheme reproduces eight of the fifteen failing blocks exactly and seven not at all; one of the eight is the knife-skills block listed as unsealed. The rerun under alternative denominators reproduces no sealed cell except the two noted above, and those fail on their neighbouring cells. The race/ethnicity p-value was rerun under the Pearson, likelihood-ratio, Yates and Fisher forms, and under every allocation of the unassigned participants tested. None reproduces 0.049. One alternative stays open: Table 4 splits ethnicity into three categories, and a test on a finer split could give a different p. Table 3 prints only the two-row split, and the three-category counts by group are not printed, so this cannot be tested.

The alternative that the printed values were produced from a different denominator per item is not ruled out by the paper, because the paper does not state how unanswered items were counted. Where a block sums to fewer than the table n, the block sum was used, as the paper's own percentages reproduce on that sum in most blocks. The paper does not describe any multiple-comparison correction for the Table 3 tests, so the unadjusted chi-square p-value is the correct comparison. The Table 6 unadjusted interval is not used in the text, so the sign error does not affect the claims in the Results.

The following items were examined and not sealed. The biometric t-test p-values in Table 3 reproduce when the Table 5 baseline counts are used: SBP 0.852 (printed 0.851), DBP 0.234 (0.233), BMI 0.150 (0.149), and HbA1c 0.965 (0.954), each within the rounding of the printed means. The Table 6 p-values agree with their printed estimates and intervals under a normal reference to within small differences, apart from the reversed interval. Table 5 has three cells that do not agree. The systolic blood pressure change in the APHL group is 0.46 (-7.56, 8.48), which implies p of about 0.91, but 0.217 is printed. The change in the Food Rx-only group is -3.44 (-8.92, 2.04), which implies about 0.219, but 0.798 is printed. The printed 0.217 fits the other row, so the two values may have been exchanged, although 0.798 does not fit the APHL row. The post-intervention APHL mean of 133.03 also sits 0.50 below the midpoint of its interval (125.18, 141.87), while every other Table 5 interval is centred. These three cells are unsealed because the regression kernel needs a printed standard error or test statistic, which Table 5 does not give, and both changes are non-significant under either value. The claim that 82.8 percent of participants rated their cooking ability as excellent, very good or good is consistent with the post-intervention n of 29 (24 of 29), but no table prints that count.

## Limitations & Scope of Verdict

The verdict is limited to the printed tables and text of the cached JATS XML record. The supplementary material, the raw survey and electronic-record data, and the full statistical models were not retrieved, so the adjusted models were not refitted. Any percentage that depends on an unstated denominator for unanswered items can only be tested against the block sums and printed counts. The findings concern the printed values and do not establish how the values were produced. The headline-level impact is recorded as unclear, because the racial/ethnic p-value and the group counts are baseline statistics that bear on the comparison, while the headline outcomes reported in the abstract were not recomputed.

Rows run: 206 Table 6 percentage cells and 6 Table 3 HbA1c cells by script, the other Table 3 categorical cells by hand, and 16 Table 4 weighted means (four splits across four outcomes). Rows sealed: 22 percentage cells (19 in Table 6 and 3 in Table 3), 1 Table 3 p-value, 2 text-to-table counts, and 1 Table 6 interval, for 26 checks in total. Listed unsealed: the Table 6 baseline 'Use knife skills' cell, count 3 printed as 10.4 with a block sum of 29, which cannot be bound.

The rows that miss or sit near the threshold are listed below. Exact values are computed from the printed counts and the block sums, and the rounded values follow the printed decimals.

| Row | Column | Count/denominator | Printed % | Exact % | Rounded % |
| --- | --- | --- | --- | --- | --- |
| 4 servings or more | Post | 3/29 | 10.4 | 10.345 | 10.3 |
| 4 servings or more | Baseline | 1/41 | 2.5 | 2.439 | 2.4 |
| Less than once per day | Post | 28/29 | 96.5 | 96.552 | 96.6 |
| Once per day or more | Baseline | 14/41 | 34.2 | 34.146 | 34.1 |
| Less than once per day | Baseline | 27/41 | 65.8 | 65.854 | 65.9 |
| Often | Post | 10/29 | 34.4 | 34.483 | 34.5 |
| Sometimes | Post | 1/29 | 3.5 | 3.448 | 3.4 |
| Never or rarely | Post | 1/29 | 3.5 | 3.448 | 3.4 |
| Neutral | Post | 5/29 | 17.3 | 17.241 | 17.2 |
| Neutral | Post | 5/29 | 17.3 | 17.241 | 17.2 |
| Agree | Baseline | 14/41 | 34.2 | 34.146 | 34.1 |
| Agree | Post | 3/29 | 10.4 | 10.345 | 10.3 |
| Always | Baseline | 14/41 | 34.2 | 34.146 | 34.1 |
| Often | Baseline | 10/41 | 24.3 | 24.390 | 24.4 |
| Sometimes | Baseline | 14/41 | 34.2 | 34.146 | 34.1 |
| Never or rarely | Post | 1/29 | 3.5 | 3.448 | 3.4 |
| Sometimes | Post | 7/29 | 24.2 | 24.138 | 24.1 |
| Often | Post | 6/29 | 20.8 | 20.690 | 20.7 |
| Never or rarely | Post | 1/29 | 3.5 | 3.448 | 3.4 |
| Neutral | Baseline | 3/29 | 10.4 | 10.345 | 10.3 |
| Prediabetes | Table 3 total | 1/108 | 0.09 | 0.926 | 0.93 |
| Prediabetes | Table 3 Food Rx | 1/75 | 1.4 | 1.333 | 1.3 |
| 6.5 to <9% | Table 3 total | 52/108 | 48.2 | 48.148 | 48.1 |
