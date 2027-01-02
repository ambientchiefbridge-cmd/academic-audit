# Audit Report: Post-acute sequelae of COVID-19 in a non-hospitalized cohort: Results from the Arizona CoVHORT.

- Work ID: `nutr-pmc8336814`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0254347`
- PMCID: `PMC8336814`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The article reports a prospective cohort of Arizona residents with laboratory-confirmed SARS-CoV-2 infection who were not hospitalized. Of 543 participants who received a follow-up survey, 303 (55.8 percent) completed it, and 303 were analysed. Post-acute sequelae (PASC) was defined as any symptom reported 30 or more days after a positive test. Table 1 compares 208 PASC and 95 non-PASC participants; Table 2 reports symptom prevalence by follow-up window (N = 208, 87 and 121). The canonical source is the full-text JATS XML of PMC8336814, retrieved from the NCBI efetch service with SHA-256 `0a8e4f6e580461eab2e6cc43aeaa48d34b03b4a71093617ae4829db6c375176d`. The article has two tables and no figures. Its supporting information includes a survey instrument (S1 File, DOCX), which was not retrieved, so no check depends on it.

Cached sources contained no retraction, expression of concern or correction notice, and no reference to a retracted work.

## Audited Claims & Verbatim Quotes

The audit covered every percentage in Table 1 and Table 2, the count sums of both tables, the eight p-values in Table 1 that can be recomputed from counts, the overall means of the continuous rows, and the numerical statements in the Abstract, Results, Discussion and Limitations that restate table values. Each sealed discrepancy is quoted from the source. Representative quotations:

- Results: "208 of 303 (68.7%, 95% CI: 63.4, 73.9)". The exact value is 68.647 percent.
- Discussion: "For individuals with ≥60 days follow-up, the prevalence of PASC was 73%." Results: "121 (77.1% 95% CI: 70.5, 83.6) at ≥60 days follow-up". Abstract: "Amongst 157 participants with longer follow-up (≥60 days), PASC prevalence was 77.1%."
- Limitations: "still estimated a high prevalence of PASC (47.7% (delta = 75%))". Results: "43.9% (delta = 75%)".
- Discussion: "our median follow-up time of 59 days". Table 1 total column: "Follow-up (d), median (IQR) 61 (50, 85)". Abstract: "followed for a median of 61 days".
- Table 1 smoking row: "Currently smokes or vapes 40 (12.7) 27 (12.2) 13 (13.7)".
- Table 1 education p-value: "Education 0.0009", with "39 (18.8)" and "5 (5.3)" under some college or less and "72 (34.6)" and "43 (45.3)" under college or more.

## Deterministic Forensic Verification

Every percentage was recomputed as the printed count divided by the printed column n, rounded half-up or half-even to the printed decimals. Counts of the form k/n were checked for all whole-number bases up to the printed n where a denominator was in doubt.

Run totals. Table 1 percentages: 36 cells, 34 reproduce and 2 do not. Table 2 percentages: 82 cells run against printed or footnote-stated denominators, 77 reproduce and 5 do not; the two menstrual-issue cells for the 30-59 and 60-or-more columns use back-solved denominators and are not run (see the falsification section). Across the two tables the run total is 118 cells: 111 reproduce and 7 do not. Count sums: in Table 1, 10 of 12 count rows reconcile with their PASC and non-PASC parts; the Non-Hispanic White and Hypertension rows do not. All 28 Table 2 rows reconcile, with 30-59 plus 60-or-more equal to the 30-or-more count. Text percentages: 7 comparisons were run, 5 reproduce within rounding and 2 do not (the 208 of 303 prevalence and the 73 percent for females, both sealed).

Sealed checks (13, all failing; no passing check was sealed):

1. Smoking row, Table 1: table `[[40, 27, 13]]` with percentages 12.7, 12.2 and 13.7 on denominators 303, 208 and 95. The total and PASC percentages fail (40/303 = 13.20; 27/208 = 12.98). Tier 2.
2. Hypertension row, Table 1: flow check on 34 + 10 against the printed total 45. Tier 2.
3. Non-Hispanic White row, Table 1: flow check on 139 + 69 against the printed total 205. Tier 2.
4. Education p-value, Table 1: contingency on the non-missing counts (39, 5, 72, 43). Printed 0.0009; Pearson chi-square gives 0.0014, Yates 0.0027, Fisher 0.0010 and likelihood ratio 0.0007. Tier 2.
5. Fever row, Table 2: 8 of 208 gives 3.85, printed 3.9; 1 of 87 gives 1.149, printed 1.2. Tier 3.
6. Pink eye row, Table 2: 1 of 87 gives 1.149, printed 1.2. Tier 3.
7. Chills or sweats row, Table 2: 5 of 87 gives 5.747, printed 5.8. Tier 3.
8. High blood pressure row, Table 2: 17 of 121 gives 14.0496, printed 14.1. Tier 3.
9. Results prevalence, 208 of 303: exact 68.647, printed 68.7. Tier 3.
10. Discussion, 60 days or more: 73 against 77.1 (Results and Abstract). Tier 2.
11. Limitations, delta = 75 percent: 47.7 against 43.9 (Results). Tier 2.
12. Discussion, median follow-up: 59 against 61 (Table 1 total and Abstract). Tier 2.
13. Results, PASC among females: printed 73 percent ("Females were more likely to experience PASC than males (73% versus 63%)"); Table 1 gives 152 of 212, 71.7 percent. The 73 and 63 are the female shares of the PASC and no-PASC columns (73.1 and 63.2), quoted as if they were risks. Tier 2.

Not sealed, with the reason for each. Race/ethnicity block: Hispanic 69, Non-Hispanic White 205 and Other 19 sum to 293 of 303 (PASC 203 of 208; non-PASC 93 of 95). No missing row is printed and the paper does not state that these data are complete, so the shortfall is listed here and not sealed. P-values for female gender (printed 0.07), hypertension (0.28), smoking (0.72) and race (0.70): footnote a states that the tests use non-missing values, and no missing count is printed for these rows, so the test population is not determinable. BMI p-value (0.08): the t statistic is not printed, and recomputation from the rounded summaries gives 0.065 (pooled) and 0.050 (Welch), with 0.08 inside the range produced by rounding the means. Wald confidence limits in Table 2: 72 of 78 intervals outside the menstrual row reproduce at one decimal; the other six have a negative Wald lower limit that is printed as 0.0. The three menstrual intervals do not follow the Wald formula. None is sealed, since no kernel tests single-proportion intervals. Median follow-up in the PASC group: 62 days in Table 1 and 63 days in Table 2 and the Results, a gap inside the rounding tolerance of two whole-day values. Loss to follow-up paragraph: severity 4.7 against 4.6 in Table 1 is inside the rounding tolerance, and 70 percent with a pre-existing condition against 67.0 percent in Table 1 is unsealed because that paragraph leaves out missing values (its 72 percent college graduates fits 115 of 159) and the non-missing base for conditions is not printed.

Passing checks recorded but not sealed: the overall means and SDs of age, BMI and COVID-19 severity (43.58 and 16.56; 28.00 and 7.00; 4.57 and 2.39, against printed 43.6 (16.6), 28.0 (7.0) and 4.6 (2.4)); the p-values for chronic conditions (0.0228, printed 0.02), seasonal allergies (0.0137, 0.01) and asthma (0.5083, 0.51) on full Pearson counts; the age p-value (pooled t-test 0.734, printed 0.73).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The table failures are rounding-scale except the smoking row, the two count totals and the Discussion and Limitations statements. For the smoking row, no base up to the printed n reproduces the printed percentages: 12.7 percent from a count of 40 needs a base between 313.7 and 316.2, and 12.2 percent from 27 needs a base between 220.4 and 222.2, against printed column n values of 303 and 208. For the Hypertension row, the printed percentages fix the counts at 34 and 10 and the total at 45 on their printed denominators, so the gap of one cannot be a denominator effect. For the Non-Hispanic White row, the printed percentages fix all three values, which leaves the 3-person gap between the sum 208 and the total 205 unexplained.

Counterfactual values, derived from the counts: with the total of 40 and denominator 303, smoking would read 13.2 percent; with PASC 27 of 208, 13.0 percent. With a total of 208 for the Non-Hispanic White row, its printed share would read 68.6 percent. The prevalence in the Abstract would read 68.6 percent against 68.7 printed. The Discussion's 60-day prevalence would read 77.1 percent, the Limitations' sensitivity value 43.9 percent, and the Discussion's median follow-up 61 days. No counterfactual changes a reported difference between groups. The PASC comparison by sex (152 of 212 women, 71.7 percent, against 56 of 91 men, 61.5 percent, with the men's counts derived by subtraction) keeps the direction the paper states, although the printed 73 and 63 percent are not these rates.

The tolerance used for each percentage is half a unit in the last printed decimal. The Discussion and Limitations mismatches exceed the combined tolerance of their two values by a wide margin.

## Falsification Checks & Alternative Explanations

For every sealed percentage check, the alternatives tested were: other whole-number denominators up to the printed n (none reproduces the printed value, as shown above), and the column sums of the same block (not applicable, since symptom rows are multi-select and the smoking row has no block). For the Fever, Pink eye, Chills and High blood pressure rows, the sibling rows in the same column reproduce on the same printed denominators, so a smaller denominator would conflict with the other rows of the column. Rounding in two steps (first to two decimals, then to one) gives the printed value in all five failing Table 2 cells and in the 208 of 303 prevalence, for example 1.149 to 1.15 to 1.2. This is the likely origin of these six misses; the printed values are still not the correct one-decimal values. It does not explain the smoking row. The Table 2 footnote on women-only denominators applies only to the menstrual row and does not change these rows.

For the count-sum checks, the alternatives tested were a missing-value row (none is printed for hypertension or Non-Hispanic White) and a single miscounted participant (which would move a printed percentage, and none does). Footnote text on rounding and missing data concerns percentages, not printed counts.

For the education p-value, the alternatives were the Yates, Fisher and likelihood-ratio forms on the same non-missing counts. A one-sided Fisher test gives 0.0008 and a rank-sum test 0.0014. None rounds to 0.0009. The Missing row (144 total; 97 PASC and 47 non-PASC) is printed, so the non-missing population is determined.

For the 73 percent for females, the alternative is that the sentence means the female share of each group; that reading gives 73.1 and 63.2, but the sentence states how likely females and males were to experience PASC. For the other text statements, the alternatives tested were different populations, adjustments and time points. The Discussion's 73 percent cannot be produced by a different denominator that the paper prints: 121 of 165 or 166 gives 73.3 or 72.9, and neither is printed for this group. The Limitations value of 47.7 has no printed analysis behind it, since the Results list the full sensitivity series as 68.0, 58.8, 50.3 and 43.9. The Discussion's 59 days cannot be explained by either subgroup median (51 or 83 days), by the no-PASC median (57 days), or by the PASC median (62 days in Table 1, 63 in Table 2).

Unsealed statements and their reasons: the Discussion statement that PASC prevalence was higher among smokers and vapers is not supported by the printed counts (27 of 40, 67.5 percent, against 181 of 263, 68.8 percent, with the non-smoker figures derived by subtraction). The Results statement that symptom frequencies were higher at longer follow-up does not hold for every symptom (congestion 24.1 percent at 30-59 days against 15.7 percent at 60 days or more). The Discussion's lower confidence limit of 63 percent, applied to a stated base of 110,000,000, gives 69,300,000, while the text states 63,000,000; the word "over" makes the figure a lower bound. The Results' delta = 0 multiple-imputation estimate (68.0 percent) is not recomputable.

## Limitations & Scope of Verdict

This verdict covers the text and the two tables in the cached full-text JATS XML. The raw participant data, the survey instrument and the multiple-imputation code were not available, so multiple-imputation estimates and the survey wording were not examined. Continuous-variable p-values were not recomputed from raw data, and the t statistics are not printed, so the recomputations above rest on rounded summaries. Single-proportion confidence intervals have no kernel mode and are reported as recomputed values only. Direction claims and qualitative statements are listed as unsealed and are not scored.

The verdict is FINDING_CONFIRMED on the basis of 13 sealed checks, none of which is classed as affecting the headline. The headline prevalence of 68.7 percent differs from its exact value by 0.05 percentage points, and its confidence interval reproduces. The sealed discrepancies in the Discussion and Limitations are statements that do not match the Results and tables, and they do not alter the reported prevalence or the sex, education and symptom comparisons. These findings describe reproducibility of the printed numbers only; they do not address the study design, the self-reported outcome or the representativeness of the sample.
