## Target Work & Canonical Source Anchors

The target is the Nature Medicine report "Orforglipron for maintenance of body weight reduction: the double-blind, randomized phase 3b ATTAIN-MAINTAIN trial" (DOI 10.1038/s41591-026-04386-7, PMCID PMC13375559, ClinicalTrials.gov NCT06584916). The canonical source is the PMC full-text JATS XML, recorded in source_snapshot.json with its SHA-256 digest. The trial registry record for NCT06584916 is also cached as a secondary source; registry comparison was not run for this bundle. The Supplementary Information, Extended Data tables and source data were not retrieved.

The printed evidence audited here is Table 1 (baseline demographics for cohort 1, tirzepatide-treated participants from SURMOUNT-5, and cohort 2, semaglutide-treated participants) and Table 2 (adverse events in the before-rescue safety set), together with the Results text that states the arm sizes, completion counts and treatment differences.

## Audited Claims & Verbatim Quotes

The audit covered five groups of printed claims. First, the arm sizes and completion counts in the Results text (N = 205 and N = 171 randomized, 376 enrolled, 157 of 205 and 137 of 171 completing treatment). Second, every count and percentage in Table 1 for the categorical rows (sex, prediabetes, BMI category, obesity-related complications). Third, every mean and standard deviation in the continuous rows of Table 1. Fourth, every count and percentage in the adverse-event rows of Table 2. Fifth, the primary treatment differences and their intervals, which are model-based.

The Table 2 footnote states the convention used for the percentages: "Data are number of participants (%)." The Table 1 footnote states: "Data are mean ± s.d. or n (%)." Those footnotes are the methods quotes attached to the checks. The primary result is quoted from the Results: the cohort 1 estimated treatment difference is printed as 25.5% with a 95% confidence interval of 14.5 to 36.5, and the cohort 2 difference as 41.7 with an interval of 24.4 to 59.0.

## Deterministic Forensic Verification

Forty-six subgroup or contingency checks were specified and run. Forty-five are sealed as reproduced within rounding. The eight contingency checks cover 73 printed table rows and 116 printed percentages: the Table 2 adverse-event rows for each cohort (26 rows in cohort 1, 23 in cohort 2), the Table 1 BMI category blocks for each cohort, the obesity-related complication blocks where every arm sums to its printed N, and the female sex and prediabetes rows for each cohort. Each percentage was recomputed from its printed count and printed column denominator, and every printed percentage reproduced at its printed precision under the kernel's half-up or half-even rounding.

The 37 sealed subgroup checks cover the 19 continuous rows of Table 1 for each cohort, minus one failing row. Each check recomputes the total mean from the two arm means weighted by the printed arm sizes, and tests the printed total SD against the pooled within- and between-arm variance. Every sealed row satisfies both tests within rounding tolerance.

One row failed and is not sealed. For triglycerides in cohort 1, the arm means 84.6 (n 125) and 95.9 (n 80) weight to 89.0, while the printed total is 88.9 (n 205). Under rounding the complete-case weighted mean cannot fall below 88.96 with these arm sizes. The paper discloses missing baseline values and does not print a per-variable n for this row. A placebo subset of about 77 participants reproduces 88.9, so the row is recorded as inconclusive. The cohort 2 row for the same variable passed.

Three leads from the count-and-percentage scan were checked. The first two were the female sex percentages in cohort 1 (79 of 125 gives 63.2, and 129 of 205 gives 62.9); both fit the printed column denominators and are sealed in the sex check. The third was the obesity-related complications total in cohort 1, whose blocks sum to 204 against a printed N of 205. That shortfall is listed below and is not sealed. No estimate-versus-interval lead was raised.

Arithmetic that reproduces from printed values: 74.7 minus 49.2 gives 25.5; 74.4 minus 49.7 gives 24.7; 79.3 minus 37.6 gives 41.7; 85.9 minus 40.2 gives 45.7, which is inside the rounding band of the printed 45.6. The arm sizes sum to the printed totals (124 plus 80 is 204; 105 plus 66 is 171; 125 plus 80 is 205; 105 plus 66 is 171 in the Table 1 column headers), and 157 of 205 is 76.6 percent and 137 of 171 is 80.1 percent, both as printed.

## Counterfactual Mechanism & Sensitivity Analysis

The diagram in diagrams/mechanism.svg shows how printed values were routed to the checks: each table block was quoted from the cached XML, each printed count and percentage was bound to its printed token, and each continuous row was tested with its own arm sizes. No sensitivity analysis changes a sealed result, because each sealed check reproduces under complete-case weights.

Two text-level arithmetic results do not reproduce as printed and are not sealed, because no kernel mode subtracts two printed effect estimates. First, the cohort 1 all-participant placebo change is printed as 12.6 percent without a minus sign, while the orforglipron change is printed as minus 16.5 percent and the printed difference is minus 3.9 points. Computed from the printed values, minus 16.5 minus 12.6 gives minus 29.1; minus 16.5 minus minus 12.6 gives minus 3.9, which matches the printed difference. Second, the cohort 1 absolute weight reduction of 19.6 kg from a baseline of 115.8 kg implies a week-52 weight of 96.2 kg, while the printed week-52 model-based mean is 95.9 kg. Both values are model-based, so the 0.3 kg gap is recorded rather than sealed.

The cohort 2 reduction from the SURMOUNT-5 baseline to the start of ATTAIN-MAINTAIN is printed as 16.5 percent. The ratio of the printed means (95.0 over 113.5) gives a reduction of 16.3 percent. A mean of individual percentages would explain the gap, but the paper does not state its averaging scheme, so the value is recorded as unresolved.

## Falsification Checks & Alternative Explanations

The race rows were not sealed. Race is self-reported, and the printed race counts sum to 123 of 125 in cohort 1 orforglipron, 79 of 80 in cohort 1 placebo, and 202 of 205 in cohort 1 total. Every printed race percentage reproduces with its block sum as denominator, which is the pattern expected when some participants leave race unanswered. The paper does not print an unknown count for race, so the shortfall is not sealed.

The obesity-related complications block in cohort 1 orforglipron sums to 124 of 125, and the cohort 1 total sums to 204 of 205. The complications were assessed from medical history, and the paper does not state that every participant was assessed. The percentages reproduce with the block sums, so the shortfall is recorded as unresolved.

The primary treatment differences and their intervals are not sealed. The printed intervals are symmetric about the printed differences (25.5 with 14.5 to 36.5; 41.7 with 24.4 to 59.0). Treating the two arms as independent, with the printed standard errors of the arm means and a normal multiplier of 1.96, gives 14.5 to 36.5 for cohort 1, which matches the printed interval. For cohort 2 the same calculation gives 24.7 to 58.7, narrower than the printed 24.4 to 59.0. The model degrees of freedom, covariance structure and any covariance-based adjustment are not printed, so the basis of the cohort 2 interval cannot be determined from the printed values. The Results also report a risk difference of 27.3 with a 95 percent interval of 14.1 to 40.6, and a risk difference of 48.1 with 35.6 to 60.5, which depend on a logistic model whose specification is not printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that the 45 sealed checks reproduce within rounding. It does not assess the primary model, the treatment-difference intervals, the registry record, the Supplementary Information or the Extended Data tables, none of which were retrieved. It also does not assess the sign and arithmetic items listed under counterfactual analysis, which remain unresolved, or the race and complication shortfalls. Table 2 was checked for rows with printed percentages; zero-count rows without percentages were recorded in the table but not separately tested. The Table 1 weighted checks use raw means and SDs only, and the sealed checks rely on the printed arm sizes being the complete-case denominators for those rows.

![Mechanism of the checks](diagrams/mechanism.svg)
