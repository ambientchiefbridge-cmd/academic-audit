# Audit Report: Ambient Fine Particulate Matter Air Pollution and Risk of Weight Gain and Obesity in United States Veterans: An Observational Cohort Study.

- Work ID: `nutr-pmc8016176`
- Track: `nutrition-epi`
- DOI: `10.1289/ehp7944`
- PMCID: `PMC8016176`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

- `pmc_pmc8016176` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8016176&retmode=xml` (SHA-256: `8bf97df395a019b7276027600eaa9d0b6ea72fc0478ddd11d5069d91deb7847f`)

The target is a national observational cohort of 3,902,440 US veterans followed from 2010 to 2018 (median 8.1 years). Ambient fine particulate matter (PM2.5) was assigned from satellite-based estimates and linked to residential addresses. Associations with obesity (BMI 30 or higher, among veterans not obese at baseline) and a 10-lb weight gain were estimated with Cox hazard models, and changes in BMI and weight with linear mixed models. The cached source is the full-text JATS XML listed above. Table 1 (baseline characteristics by PM2.5 quartile), Table 2 (hazard ratios and changes per 10 micrograms per cubic metre) and Table 3 (sensitivity analyses) are printed in the text. The supplementary files and the figure images were not downloaded. The precheck found three tables and no printed p values or standard errors.

## Audited Claims & Verbatim Quotes

1. Table 1, BMI rows: "Normal or underweight 835,212 (21.4) 200,801 (20.6) 204,370 (21.0) 206,499 (21.2) 223,542 (22.9) Overweight 1,490,557 (38.2) 381,097 (39.0) 374,354 (38.4) 369,232 (37.9) 365,874 (37.5)" and "Obese 1,576,671 (40.4) 394,235 (40.4) 396,987 (40.7) 399,844 (41.0) 385,605 (39.6)".
2. Table 1, race rows: "Other 372,573 (9.6) 86,085 (8.8) 81,263 (8.3) 89,434 (9.2) 115,791 (11.9)".
3. Table 1, smoking rows: "Never 1,303,792 (35.6) 307,613 (34.1) 334,786 (37.0) 343,669 (37.1) 317,724 (34.1)" and "Current 1,076,763 (29.4) 249,357 (27.7) 269,381 (29.7) 269,932 (29.2) 288,093 (30.9)".
4. Table 1 note: "Note: Baseline data were complete for all variables shown."
5. Results, obesity paragraph: "Among the subgroup of Veterans who were not obese at baseline (n=2,325,768, 60% of the total cohort), 446,113 (19%) became obese (BMI≥30) during follow-up (Table 2)."
6. Results: "with an HR from the fully adjusted model of 1.08 (95% CI: 1.06, 1.11)" and "[fully adjusted HR = 1.07 (95% CI: 1.06, 1.08)]".
7. Abstract: "[n=2,325,769; hazard ratio (HR)=1.08 (95% CI: 1.06, 1.11)]".

## Deterministic Forensic Verification

The audit ran 32 checks and sealed 32: 22 that reproduce and 10 that record a discrepancy.

Discrepancies (each sealed as a separate check, all with the same verdict type):

- find-bmi-q2-normal: printed 21.0% for normal or underweight in quartile 2 (count 204,370 of n = 975,711). The exact value is 20.9458%, which rounds to 20.9%. The gap of 0.0542 points is above the half-unit of 0.05.
- find-bmi-q3-overweight: printed 37.9% for overweight in quartile 3 (369,232 of n = 975,575). Exact 37.8476%, which rounds to 37.8%. Gap 0.0524 points.
- find-bmi-q4-obese: printed 39.6% for obese in quartile 4 (385,605 of n = 975,021). Exact 39.5484%, which rounds to 39.5%. Gap 0.0516 points.
- find-race-overall-other: printed 9.6% for Other in the overall column (372,573 of n = 3,902,440). Exact 9.5472%, which rounds to 9.5%. Gap 0.0528 points.
- find-smoking-margin-overall, -q1, -q2, -q3, -q4: the three smoking counts in each column sum to 3,666,038 (overall), 901,429 (quartile 1), 906,070 (quartile 2), 925,471 (quartile 3) and 933,068 (quartile 4), against printed column n values of 3,902,440, 976,133, 975,711, 975,575 and 975,021. The gaps are 236,402, 74,704, 69,641, 50,104 and 41,953 people. The Table 1 note states that baseline data were complete, so the gaps conflict with the note. They also conflict with the Methods, which state that "Veterans with missing smoking status data were classified as never smokers"; under that rule the three categories would cover everyone.
- find-nonobese-n: the Results text prints 2,325,768 veterans not obese at baseline. The Table 1 normal-or-underweight and overweight counts sum to 2,325,769, which is also the n in the abstract and the Table 2 footnote. These are exact counts, so rounding does not apply.

Every printed count row in the BMI and race blocks and in the sex, marital-status, death and inpatient rows was run. The BMI and race counts sum exactly to each column's n. Reproducing cells were sealed in grouped checks (for example, pass-bmi-q2-reproducing-rows covers the overweight and obese cells of quartile 2). The four percentage discrepancies are each a single cell.

Not sealed, with reasons:

- Smoking percentages (15 cells). Their denominator is the sum of the three smoking counts, which the paper does not print. Recomputed by hand on the block sums, 14 of 15 reproduce at one decimal. The exception is quartile 2 Never, printed 37.0% against 36.9492% (36.9% at one decimal). On the column n instead, every smoking percentage fails, which is consistent with the missing-smoking reading of the margin discrepancies above.
- Text values 1.05 (obesity) and 1.07 (weight gain) for the stratified models, and the 20-lb weight-gain estimates, are attributed to Table S6, which was not downloaded. Table 2 has no matching rows, so they were not compared.
- Table 2 intervals. All 23 printed estimates lie inside their printed intervals (checked by hand). These are containment checks and are not substantive.
- Hazard ratios and mixed-model changes. No standard errors, test statistics or p values are printed, so the models cannot be recomputed from printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the four percentage discrepancies, counts that would print the printed value on the printed n lie in these ranges (derived): normal or underweight in quartile 2, 204,412 to 205,387; overweight in quartile 3, 369,256 to 370,230; obese in quartile 4, 385,621 to 386,595; and Other in the overall column, 372,684 to 376,585. The printed counts fall just outside these ranges, which is why each gap is small.

The quartile 2 normal and quartile 3 overweight values can also be reproduced by dividing by the quartile 4 n (975,021), which gives 21.0% (20.9606) and 37.9% (37.8691). The table header prints n = 975,711 and n = 975,575 for those columns, so that denominator is not supported by the paper. The other two discrepancies do not reproduce on any printed denominator.

For the smoking margins, the counts would need to be larger by 236,402 (overall) or 41,953 to 74,704 (quartile columns) to close the gap. Those figures are not single-digit changes, so the explanation is not a typo. If the smoking-missing rows were excluded from the cohort, the block percentages would be expected to reproduce on the block sums, which is what the smoking percentages show for 14 of 15 cells. That reading contradicts the printed note and the stated Methods rule for missing smoking status, and the analytic sample sizes of the models that adjust for smoking are not printed.

## Falsification Checks & Alternative Explanations

- Rounding convention. The sealed percentages were checked with half-up rounding. None of the exact values lies on a tie (for example 20.9458, 37.8476, 39.5484, 9.5472), so half-even rounding gives the same results.
- Alternative denominator for the quartile 2 and quartile 3 BMI rows. The quartile 4 n reproduces these two values. The header gives the quartile 2 and 3 n, and the other rows of those columns reproduce on their own n, so the alternative is not used.
- Alternative explanation for the smoking gaps: a block that excludes missing smoking. This would explain the percentages on block sums, but it conflicts with the printed note that baseline data were complete for all variables shown, and the excluded counts are not printed.
- Alternative explanation for the text n of 2,325,768: a different subgroup. The abstract and the Table 2 footnote both print 2,325,769, and the Table 1 counts sum to that value, so the text figure is the outlier.
- Alternative explanation for the text-to-table matches: a copied value. The two matched comparisons confirm only that the printed values agree. They do not test the model.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on ten sealed discrepancies: four one-tenth-point percentage gaps and five smoking-status count gaps in Table 1, and one subgroup n in the Results text. They do not change the main result: the obesity and weight-gain associations are also present in the Table 2 models without smoking status (HR 1.10 and 1.08). The verdict does not extend to the hazard ratios, the mixed-model changes or the sensitivity analyses, because their inputs (the individual data and the model covariates) are not in the cached text and the models do not print standard errors. The supplementary tables (including Table S6) and the figures were not downloaded or read. The smoking percentages are not sealed because the paper does not print their denominators. The verdict is limited to the printed counts and percentages and the agreement between text and table values.
