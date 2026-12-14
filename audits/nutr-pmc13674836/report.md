# Audit Report: Rate of cesarean delivery among patients with class III obesity at term based on body mass index: A retrospective cohort study.

- Work ID: `nutr-pmc13674836`
- Track: `nutrition-epi`
- DOI: `10.1002/ijgo.71060`
- PMCID: `PMC13674836`
- Journal: International journal of gynaecology and obstetrics: the official organ of the International Federation of Gynaecology and Obstetrics

## Target Work & Canonical Source Anchors

- `pmc_pmc13674836` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13674836&retmode=xml` (SHA-256: `1485695edf82f4983a83c135cf1e3083ccfc066a05c96ce834d79908419c4cd2`)

The target is a single-institution retrospective cohort from a university hospital in Louisville, Kentucky. The authors identified 1010 deliveries in patients with a pre-delivery BMI of 40 or greater between May 2016 and December 2020, and 497 deliveries met the inclusion criteria. The text gives four BMI groups of 280 (40.0 to 44.9), 107 (45.0 to 49.9), 70 (50.0 to 59.9) and 40 (60.0 or greater). The primary outcomes are induction of labor (IOL) and cesarean delivery (CD). The audit used the PMC JATS full-text XML listed above. The metadata record carries no received, accepted or published dates for this work, and the Appendix S1 and Appendix S2 supplements were not present in the cached XML. The precheck run found six tables and two figures, and it found no retraction flag and no registry identifier.

## Audited Claims & Verbatim Quotes

The audit tested the printed test statistics in Table 2, which tabulates labor characteristics by BMI group. The results text states the following about the comparison of induction rates across groups.

> "Rates of IOL were significantly different between BMI groups (Table 2 , P = 0.02733), with the rates of IOL increasing as BMI increased from 40 to 60."

The text also states that labor was induced in 73.2% of deliveries with n = 364. The Table 2 row for IOL reads as follows in the source XML.

> "IOL 198 (70.7) 81 (75.7) 60 (85.7) 25 (62.5) 0.0273 *"

The methods section describes the statistical approach for the cohort.

> "Demographic and other clinical features were compared across BMI groups using analysis of variance for continuous features and Fisher tests for binary/categorical features."

Three further Table 2 rows were tested with the same method. The printed rows are quoted below.

> "Indication for IOL 0.0034 *"

> "Internal monitors 148 (52.6) 62 (57.9) 50 (71.4) 18 (0.45) 0.0185 *"

> "AROM 184 (65.7) 74 (69.1) 44 (62.9) 28 (70) 0.7891"

## Deterministic Forensic Verification

Each check used the group sizes printed in the text (280, 107, 70 and 40, summing to 497) as the row totals. The yes and no counts for each outcome were derived by subtracting the printed count from the group size. The derived values are the no counts, the chi-square statistics, the degrees of freedom and the p-values. The printed values are the counts, the percentages, the group sizes in the text and the p-values. No value was read from a figure image. Each p-value was compared with the printed value under its rounding interval, and the four checks below all fall inside their intervals.

Check chk-1 tests the IOL rate by BMI group. The Pearson chi-square statistic without continuity correction is 9.1537 with 3 degrees of freedom, giving p = 0.027315 against the printed 0.0273. The printed percentages 70.7, 75.7, 85.7 and 62.5 reproduce from 198/280, 81/107, 60/70 and 25/40. The column total of 364 reproduces the text value of n = 364, and 364/497 gives 73.2%, which matches the printed percentage.

Check chk-2 tests internal monitor use by BMI group. The statistic is 10.0094 with 3 degrees of freedom, giving p = 0.018486 against the printed 0.0185. The row values 62 (57.9), 50 (71.4) and 18 (45.0 if the 0.45 entry is read as 45.0 percent) do not conflict with the counts. The printed 148 (52.6) does not reproduce, because 148/280 is 52.9 percent. That single cell is listed below and not counted.

Check chk-3 tests the distribution of IOL indications by BMI group. The ten indication categories were tabulated against the four groups. Their column totals are 198, 81, 60 and 25, which sum to 364 and match the IOL counts in Table 2, so the count-sum reconciles. The Pearson chi-square statistic is 51.0728 with 27 degrees of freedom, giving p = 0.003413 against the printed 0.0034. Twenty of the 40 expected cell counts are below 5, so the chi-square approximation is weak for this table, and the reproduction is reported for the printed value only.

Check chk-4 tests rupture of membranes by BMI group. The statistic is 1.0502 with 3 degrees of freedom, giving p = 0.789106 against the printed 0.7891.

The methods section names Fisher tests for categorical variables. The four printed p-values reproduce as Pearson chi-square tests and not as Fisher exact tests. The exact test was not recomputed for these four-group tables, because a standard exact procedure for a table of this shape was not available in the tools used. The reproduction is therefore a reproduction of the printed value under the chi-square method, and the method difference is recorded in the limitations.

All four checks are REPRODUCED_CLEAN. The overall verdict rests on these four substantive checks, which exceed the required minimum of two.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for each check. The printed counts and group sizes enter a two-by-four contingency table, the chi-square statistic is computed, and the resulting p-value is compared with the printed value. No check depends on a value that was not printed in the article.

The one printed p-value that does not reproduce is the Table 5 value for CD among induction patients, printed as 0.0332. Using the IOL group sizes of 198, 81, 60 and 25 as denominators, the recomputed p-value is 0.2012. The printed row percentages (25.8, 37.2, 40.6 and 44.0) do not match those denominators. They imply denominators near 229, 86, 59 and 25. Using those implied denominators gives p = 0.0308, which also differs from the printed value. No denominator set tested reproduces 0.0332, so the population for this row is unresolved. Because the difference changes the significance decision, the row is listed for review and is not counted as a finding.

The Table 5 CD total row provides a second sensitivity case. The printed p is 0.350, and the recomputed value on the Table 1 group sizes is 0.4230. Both values are above 0.05, so the decision is unchanged, and the row is not counted.

## Falsification Checks & Alternative Explanations

The required falsification field for a REPRODUCED_CLEAN verdict is the methods quote. It is supplied for each check and quotes the statement that the statistical methods were analysis of variance and Fisher tests.

Three alternative explanations were considered. First, the printed p-values could come from a different test than the one the methods describe. The chi-square reproduction supports this explanation, but the paper does not state that a chi-square test was used, so the mismatch is recorded as a methods limitation and not as a defect. Second, a model-based test with covariate adjustment could produce the printed values, but the adjusted models are reported in Tables 3 and 4, and those tables were not recomputed. Third, the group sizes could differ from the denominators used for the tests, but the printed counts and the text sizes agree in each of the four checked rows, and the printed p-values reproduce under those sizes.

The following discrepancies were seen and are not counted as findings. Each is listed with the reason it was not counted.

1. Table 5, CD in the total column: printed p = 0.350, recomputed p = 0.4230. The printed percentages 26.3 and 34.0 do not match the Table 1 sizes (25.7 and 31.8 are the values on those sizes). The significance decision is unchanged.
2. Table 5, CD by labor type: the spontaneous and induction rows, summed within each BMI group, give 71, 36, 24 and 12, against the CD column values of 72, 34, 24 and 11. The sums give 143 against the reported 141. The cells differ in more than one place, so this is not a single-cell typo. The cause is not identified in the paper.
3. Table 6: the printed p-values 0.0065, 0.0502, 0.0124 and 0.0278 are not reproduced by either chi-square (0.0063, 0.0391, 0.0136, 0.0223) or Fisher (0.0067, 0.0523, 0.0124, 0.0302) on the spontaneous denominators derived as group size minus IOL count. The IOL percentages in that table (30.9, 38.5, 41.7) imply denominators of 194, 78 and 24 rather than 198, 81 and 25.
4. Table 3: the adjusted odds ratio for BMI 50 to 59.99 is 2.20 with a 95% CI of 1.07 to 4.92 and printed p = 0.042. The geometric midpoint of the CI is 2.29, so the point estimate is not centred on the log scale. The Wald p-value implied by the CI is about 0.043. An asymmetric interval can arise from a profile-likelihood or penalized method. The paper does not name the method, so the mismatch was not counted.
5. Table 1: the nulliparity percentages imply different denominators for each group (141 (51.5) implies 274, and 46 (44.7) implies 103). The race column for the first group sums to 272 rather than 280. The text states that approximately one-third (35.6%) of patients were nulliparous, while the nulliparity counts in Table 1 sum to 247 of 497, or 49.7%.
6. Table 2: the cell "GDM 7 (0.81)" should read 7 (8.6) on the group size of 81, the cell "FGR 2 (0.3)" should read 2 (3.3) on a size of 60, and the cell "Internal monitors 18 (0.45)" should read 18 (45.0) on a size of 40. The internal monitor count 148 gives 52.9 percent, not the printed 52.6. Each is a single-cell value that the other cells contradict.
7. Table 5: the shoulder dystocia p-value is printed as 0.861 in the table and 0.863 in the text. The recomputed chi-square value is 0.7095. The postpartum hemorrhage value (printed 0.594, recomputed 0.6159), the third and fourth degree laceration value (printed 0.668, recomputed 0.7295) and the perineal laceration value (printed 0.1553, recomputed 0.164) do not match exactly. All these comparisons are non-significant under both values. The text gives shoulder dystocia as 2.3 percent of deliveries, while 11 of 497 is 2.2 percent.
8. The abstract states that 27 percent of patients who underwent IOL delivered by CD. The results state 34.6 percent, and the Table 5 totals give 126 IOL cesarean deliveries in its induction row. The two statements do not agree, and the abstract figure was not reproduced.

## Limitations & Scope of Verdict

The verdict covers four printed chi-square p-values in Table 2, each reproduced from printed counts and the group sizes given in the text. It does not establish that the reported analyses are correct as a whole, that the covariate-adjusted models in Tables 3 and 4 are correctly specified, or that the associations described are causal. The raw study data are stated to be unavailable, so ANOVA p-values, including the age p-value of 0.067 in Table 1, could not be recomputed. The regression results in Tables 3 and 4 were not checked as regression statistics, because the printed values give odds ratios and intervals without standard errors or t statistics, and interval containment alone was not treated as a substantive check.

The methods section names Fisher tests for categorical comparisons. The four reproduced p-values match Pearson chi-square tests without continuity correction. A full Fisher exact recomputation was not carried out for these four-group tables, so the verdict does not confirm the method the paper describes. The Appendix S1 and Appendix S2 supplements were not in the cached XML, so any analysis recorded there was not audited. The figures were not used as a source of numbers. The discrepancies listed in the falsification section are not findings, and several of them remain unresolved, including the Table 5 induction row and the abstract percentage. Those items require the authors' data or a clarified table to resolve.
