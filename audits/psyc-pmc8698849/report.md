# Audit Report: Relationships among Early Adversity, Positive Human and Animal Interactions, and Mental Health in Young Adults.

- Work ID: `psyc-pmc8698849`
- Track: `psych-behavior`
- DOI: `10.3390/bs11120178`
- PMCID: `PMC8698849`
- Journal: Behavioral sciences (Basel, Switzerland), 2021

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC8698849, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8698849&retmode=xml` (SHA-256 `5cf8811a54dc4f31c14622a3400644d5828e26e4588fffa528a0fe5d0066610c`, source id `pmc_pmc8698849`). The article reports a survey sample of N = 214 young adults (Table 1), three tables and one figure. The regression sample sizes printed in the Table 3 footnote are N = 176 (Model 1), N = 203 (Model 2) and N = 214 (Model 3). The precheck flagged no retraction, expression of concern, or external scrutiny (retracted references 0, external checks 0), and no supplement is recorded for this work.

Figure 1 is a moderation plot. No value was read off the figure image, and no check in this bundle depends on it. All numbers in this report are either printed in the article tables or derived by the audit from printed numbers, as marked below.

## Audited Claims & Verbatim Quotes

The sealed checks test six printed statements. The first two concern the counts and percentages of the Table 1 gender-identity and ethnicity blocks. The quote for the gender block is “Female 170 (79.44%) Male 37 (17.29%) Other or self-identified 4 (1.87%) Non-binary 3 (1.40%)”, and the quote for the ethnicity block is “Ethnicity Not of Hispanic origin 172 (80.37%) Hispanic origin 35 (16.36%) Prefer not to answer 7 (3.27%)”. The total of N = 214 is taken from the table title, “Demographics of N = 214 participants.”. The third concerns the Table 2 row for adverse childhood experiences, “Adverse Childhood Experiences (ACEs) 2.20 (2.59)”, and the Methods statement on how the score is built: the score was “calculated based on summing “yes” answers such that a higher score indicated more ACEs, with scores ranging from 0 to 15.” The remaining three are single Table 1 percentages: “Married or domestic partnership 15 (7.00%)”, “Multiple races 17 (7.95%)” and “Fourth-year student 13 (6.08%)”.

The Methods also describe the demographic items: “Demographic variables were collected via self-report questions asking about age, gender identity, relationship status, education level, race/ethnicity, and pet ownership.”

The regression claims in Table 3 are quoted in the audit inventory. The Model 1 row “ACEs 1.81 (0.42) *** 0.99-2.64” is the printed basis for the first recalculation described below. Those rows were recalculated but not sealed, for the reason given under the verification section.

## Deterministic Forensic Verification

Rows run. Five Table 1 count-sum blocks were run: Gender Identity, Ethnicity, Relationship Status, Race and Education. The nineteen non-exclusive rows (four pet-ownership rows and fifteen ACE items) were checked for percentage reproduction only. The Table 2 ACEs mean and SD pair was run through GRIMMER. Twenty-one Table 3 coefficient rows (constant, age, female/non-binary/other, Hispanic, and the key ACE, closeness, pet, BCE and interaction terms in each model) were recalculated off the kernel. In total, six checks were sealed: three clean and three findings.

Clean checks. Three checks were sealed as REPRODUCED_CLEAN. `chk-table1-gender-identity-flow` (claim consistency, flow): 170 + 37 + 4 + 3 = 214, with recalculated percentages 79.4393, 17.2897, 1.8692 and 1.4019 against printed 79.44, 17.29, 1.87 and 1.40. `chk-table1-ethnicity-flow` (claim consistency, flow): 172 + 35 + 7 = 214, with recalculated percentages 80.3738, 16.3551 and 3.2710 against printed 80.37, 16.36 and 3.27. Both checks are within the half-unit tolerance (0.005) on every printed percentage. `chk-table2-ace-mean-sd-grimmer` (GRIMMER): with n = 214 and integer scores from 0 to 15, the printed mean 2.20 and SD 2.59 are feasible. The kernel found an integer witness with sum 470 and sum of squares 2456, giving a sample SD of 2.5854. The GRIM result on the same mean re-expresses the same printed statistic and is counted once.

Sibling blocks. The same count-sum check was run on the sibling Table 1 blocks, as the rules require. Each of those blocks sums to 214, so the count totals pass. In each block, one printed percentage misses the half-unit tolerance, and the contingency kernel fails it. Each is sealed as a finding (`CONTINGENCY_MARGIN_IMPOSSIBILITY`, tier 3, no effect on the headline):

- Relationship Status, Married or domestic partnership: count 15, recalculated 7.0093, printed 7.00, difference 0.0093; correctly rounded value 7.01.
- Race, Multiple races: count 17, recalculated 7.9439, printed 7.95, difference 0.0061; correctly rounded value 7.94.
- Education, Fourth-year student: count 13, recalculated 6.0748, printed 6.08, difference 0.0052; correctly rounded value 6.07.

The contingency kernel compares the printed percentage with the correctly rounded value of count / 214, so any last-digit difference fails. All other percentages in the three blocks reproduce. No integer denominator reproduces the three printed values with these counts, as described under the falsification section.

Non-exclusive rows. The pet-ownership and ACE rows allow multiple answers, so they are not a partition and no sum test applies. Their recalculated percentages match the printed values within half-unit for all 19 rows. The largest difference is 0.0050.

Table 3 recalculation. Each Table 3 row was recalculated on the t distribution with df = N - 7, where N is the model sample size and seven is the number of estimated parameters. The df is not printed, so this is a derived assumption. With that assumption, all 21 rows reconcile with the printed 95% CI endpoints within rounding bounds, and every row passes the kernel's CI tolerance of 0.03. The largest difference between a recalculated endpoint and its printed value is 0.0141, for the lower bound of the Model 2 child-pet positive interactions term. The printed significance stars are consistent with the recalculated p-values. For example, Model 3 ACEs has t = 3.14 and p = 0.0019, consistent with ** (p < 0.01). Under a normal reference distribution instead of t, nine rows (the constants, female/non-binary/other and Hispanic rows) exceed the 0.03 tolerance, so the df assumption matters for those rows.

These 21 rows were not sealed. The input-binding gate rejects an upper CI bound whenever the source prints the range as a hyphen-joined pair (for example, 0.99-2.64). The verbatim quote tool returns that separator as a hyphen, and the gate treats a preceding hyphen as a sign. The regression_consistency check therefore cannot be bound to its upper CI endpoint on this source.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

One participant equals 0.4673 percentage points of N = 214. If one gender-identity count were one lower or higher with the total held at 214, the percentage would move by that amount. For example, Female at 169 would give 78.97 rather than the printed 79.44. Percentages in both sealed blocks are therefore tied to the 214 denominator, and the printed values reproduce at that denominator.

For the GRIMMER check, the printed mean of 2.20 means a true mean in [2.195, 2.205). With n = 214, the integer sums that fall in that range are 470 (mean 2.1963) and 471 (mean 2.2009). The printed SD of 2.59 means a sample SD in [2.585, 2.595). The witness sum of 470 and sum of squares of 2456 gives 2.5854, inside that range. The witness is a feasibility example, not the study data. The kernel found the check feasible with and without the 0 to 15 score bound.

Sensitivity of the three findings. The exact values are 7.0093, 7.9439 and 6.0748. The printed 7.00, 7.95 and 6.08 lie 0.0093, 0.0061 and 0.0052 points away, against a half-unit of 0.005. The education cell is the closest, 0.0002 points outside the half-unit. The first cell would match if the value were cut off at two decimals, but the other two are printed above the exact value, so cutting off digits does not explain all three. The Table 1 ACE item counts sum to 470, and 470 / 214 = 2.196, which rounds to the printed 2.20. This agrees with the GRIMMER result. It rests on the Methods statement that the ACEs score is a sum of yes answers, so it is not a separate check.

## Falsification Checks & Alternative Explanations

Alternative denominators for the three failing cells. For each of the three cells, the count and printed percentage were tested against every integer denominator from 100 to 399. No integer denominator reproduces the printed value with that count. The differences therefore are not explained by a different integer denominator, such as the sample after a small exclusion. The audit cannot determine whether the cause is a rounding procedure or a transcription detail. One possible reading is that percentages were adjusted so that each block totals 100. The printed relationship block totals 100.00, the race block 100.00 and the education block 100.00. Correct rounding would give 100.01, 99.99 and 99.99. The paper states no such adjustment, so the three cells stay sealed.

Alternative explanation for the Table 3 df. The df is not printed. The sealed-check reruns used the normal reference as an alternative. The t reference with df = N - 7 reconciles all 21 rows, and the normal reference fails nine rows at the 0.03 tolerance. The printed CIs are therefore more consistent with the t distribution. This is consistent with the unstated-df rule, which does not produce a finding.

Alternative explanation for the Model 1 sample. Table 1 reports 177 participants who answered yes to dog ownership in childhood. The Table 3 footnote gives N = 176 for Model 1, described as those with a pet dog in childhood. The footnote does not say whether one participant was excluded (for example, for missing closeness scores). The audit cannot test that exclusion deterministically, so this difference is described here and not sealed. The Model 2 sample of N = 203 cannot be compared with the pet categories, because they are not mutually exclusive. If the 10 participants who answered no to all pet options are exactly the non-pet owners, any-pet ownership would be 204, one more than the printed 203. That calculation depends on an assumption the paper does not state, so it is not treated as a finding.

Alternative explanation for the GRIMMER check. The integer assumption comes from the Methods statement that the ACEs score is a sum of 15 yes answers, ranging from 0 to 15. If scores were not integers, GRIMMER would not apply, so this assumption is stated in the check.

Table 2 correlations. No kernel check was run on the correlation matrix. The sample size for each correlation is not printed, so the significance stars cannot be recomputed exactly. Assuming N = 214 for every correlation, which the paper does not print, each starred correlation in the smallest starred magnitude (|r| = 0.30) gives p < 0.001 and the largest unstarred magnitude (|r| = 0.14) gives p = 0.04, so the stars are consistent with that assumed N. This is a check of the stars only and not a recomputation of the correlations.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict rests on three single-cell percentage differences in Table 1. Three further checks are clean: two count-sum checks on Table 1 and one GRIMMER check on the Table 2 ACEs mean and SD. The verdict covers those six statements only. It does not cover the Table 3 coefficients, which were recalculated but not sealed, because of the input-binding limit described above. It does not cover the Table 2 correlations or the remaining means and SDs, which cannot be recomputed from printed values. The figure was not used. The abstract and discussion were not checked as separate claims. No raw data or analysis files were available, so the audit did not reproduce the regression models. The df for the regression rows is derived, not printed.

The three findings are differences of 0.01 in the last printed digit of descriptive percentages. They do not enter the regression models and do not affect the paper's conclusions. The 176 versus 177 difference is described above and is not treated as a finding, because the paper does not state whether one participant was excluded from Model 1. The audit reports what was recalculated and what could not be determined.
