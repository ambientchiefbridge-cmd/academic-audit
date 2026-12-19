# Audit Report: The impact of concept maps on academic achievement: A meta-analysis

- Work ID: `educ-pmc10755297`
- Track: `education-policy`
- DOI: `10.1016/j.heliyon.2023.e23290`
- PMCID: `PMC10755297`
- Journal: Heliyon

## Target Work & Canonical Source Anchors

The target is a 2024 Heliyon meta-analysis of 78 studies on whether concept maps raise students' academic achievement. The included studies are theses, journal articles and proceedings published between 2005 and 2017, and the authors report a pooled random-effects Cohen's d of 1.08 (Table 6). The analysis is split by publication year (Table 7), educational level (Table 8), course type (Table 9), country of publication (Table 10), and sample size (Table 11).

The canonical source is the PMC JATS XML, `pmc_pmc10755297`, which is recorded with the scaffold in `source_snapshot.json`. Precheck parsed twelve tables and reported no supplement, no retraction, no expression of concern, and no prior public scrutiny. Five of the printed tables (Tables 1 to 5) are embedded as images in the XML and are not readable as text. The included-studies list is printed as a text table with 78 entries, and it was used to reconcile the study-type counts given in the Results.

## Audited Claims & Verbatim Quotes

Five checks were run and all five reproduced. The first three are subgroup heterogeneity statistics printed in the Results text: "As seen in Table 9, there was no statistically significant difference between the groups (Qa = 0.027 Sd (1), p = 0.871)"; "As seen in Table 10, there was no statistically significant difference between the groups (Qa = 2.785 Sd (1), p = 0.095)"; and "As seen in Table 8, there was a significant difference between the groups (Qb = 23.08 Sd (2), p = 0.000)." The fourth is the overall heterogeneity sentence, "Q = 686.354 p = 0.000", paired with the Table 6 degrees of freedom of 77. The fifth is the Methods statement that "2 studies in this group were excluded from the analysis. Thus, 76 studies were included in this subgroup analysis," checked against the Table 8 counts and the stated total of 78 studies.

The Methods state the pooling model directly: "The mean effect size was calculated with the random effects method." This sentence was used as the methods reference for all five checks.

## Deterministic Forensic Verification

Each Q statistic was tested as a chi-square variate with the printed degrees of freedom, and the printed p-value was compared with the value derived from the statistic after the rounding bounds of the printed statistic were applied. For the course-type Q of 0.027 on 1 degree of freedom, the derived p is 0.8695, and the rounding range of the statistic (0.0265 to 0.0275) gives p between 0.8683 and 0.8707, which contains the printed 0.871. For the country Q of 2.785 on 1 degree of freedom, the derived p is 0.0952 against a printed 0.095. For the educational-level Q of 23.08 on 2 degrees of freedom, the derived p is about 1e-5, which reproduces the printed 0.000. For the overall Q of 686.354 on 77 degrees of freedom, the derived p is about 1e-98, and the Table 6 I-squared of 88.781 percent is reproduced exactly as (686.354 minus 77) divided by 686.354.

The education-level counts were reconciled as a flow of disjoint parts. The Table 8 counts are 22 high school, 36 junior high and 18 university studies, and the text reports 2 primary-school studies excluded from the analysis. These sum to 78, which is the total stated in the Methods. The flow therefore reconciles exactly.

Rows run: 5. Rows sealed: 5. Rows that missed or sat near a threshold: none missed. Two values sit near a bound. The Table 9 Q of 0.027 reproduces only because the statistic is allowed to vary within its printed rounding, and the Table 8 Junior High Z of 9.65 is consistent with d = 1.02 and SE = 0.11 only within rounding, since the derived Z ranges from 8.83 to 9.76.

Printed values that are consistent but not bound to a token, and so not sealed as checks: the Table 7 Z and p values for 2005 (1560, p 0.119) and 2014 (3042, p 0.002), which derive to p of 0.1188 and 0.0024; the Table 7 Q between of 15,067 on 12 degrees of freedom, which derives to p 0.238; and the Table 11 Q of 3,482,494, which reads as 3.482 on 2 degrees of freedom and derives to p 0.175. The Table 6 random-effects upper bound is printed as 1237, which reads as 1.237 and is consistent with d of about 1.0755 and SE of about 0.0824.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the five checks from the printed statistics to the verdicts. The sensitivity question is how far each printed p-value could move under the rounding of its statistic, and the answer is that none of the five moves across 0.05 or changes a decision. The Table 9 p-value ranges from 0.868 to 0.871 across the statistic's rounding band, and the Table 10 and Table 8 values sit far from any decision threshold.

For the pooled effect, the counterfactual is what Table 6 would look like if the Methods had instead used a fixed-effect model. The printed fixed-effect d of 0.92 with SE 0.027 gives a confidence interval of 0.867 to 0.973 when computed from the rounded values, and the printed interval of 0.870 to 0.976 is reproduced when the d is taken as 0.9232 and the SE as 0.02698. This shows that the printed fixed-effect interval is internally consistent, but the choice between models changes the pooled estimate from 0.92 to 1.08, so the model choice is the main sensitivity in the paper. The pooled estimate could not be rerun from study-level data, because per-study effect sizes are not printed.

Two counterfactuals concern the count reconciliation. If the two excluded primary-school studies had instead been included, the Table 8 counts would sum to 78 without the exclusion, and the Results sentence giving 76 studies would be wrong. If instead one of the 78 entries were a duplicate application, the study count would fall to 77. The included-studies list shows three studies with two applications each, which would make 75 unique studies, and that is the count the Results text reports.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the subgroup Q values is a different heterogeneity estimator. The paper states a random-effects model, and the Q statistics are the standard Cochran Q on study-level inverse-variance weights, so a different weighting scheme would shift the statistics. The printed values reproduce under the chi-square reference distribution with the printed degrees of freedom, which is the standard reference, so the alternative does not explain the match, and no alternative variant was needed.

A second alternative concerns the counts. The Results state 9 dissertations, 26 master's theses, 19 national and 18 international articles, and 3 proceedings, which sum to 75. The included-studies list has 78 entries, with 39 articles and 4 proceedings. The difference is explained by three studies reported with two applications each (Akbas 2009a and 2009b, Fatokun 2014a and 2014b, and Majid 2006a and 2006b). After those duplicates are removed the list gives 37 articles and 3 proceedings, which matches the text. This is an explanation the paper gives in its own text, so the count reconciliation was treated as consistent.

A third alternative concerns the decimal format. Several values in Tables 6, 7 and 11 use a comma decimal with the separator dropped, so a value such as 1560 could read as 1560 rather than 1.560. The reading 1.560 is the only one that gives a p of 0.119 for a two-sided z-test, so the reading is supported by the printed p-values. Because the comma-decimal values cannot be bound to tokens in the kernel, they were used only for derivation.

No funnel-plot, trim-and-fill, or publication-bias statistic is printed, so no publication-bias alternative could be tested. The Results describe the Q values as heterogeneity tests, and no retracted study was identified by precheck.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the five checks listed in proof.json. Those checks cover the subgroup and overall Q statistics printed in the Results text and the education-level count reconciliation. They do not cover the pooled effect sizes, the standard errors, or the confidence intervals in Tables 6 through 11, because per-study effect sizes are not printed and the kernel's meta-analysis check requires study-level data. Tables 1 to 5 are images and could not be read. The Table 7 and Table 11 values were checked only by derivation, and the Abstract and any supplementary material were not checked. The verdict does not extend to the claim that concept maps have a large effect, which depends on the pooled estimate that could not be rerun. A reviewer with the study-level data extraction sheet, or with the figure images of Tables 1 to 5, could extend the verification to those rows.
