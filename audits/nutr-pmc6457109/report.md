# Audit Report: Stress related disorders and risk of cardiovascular disease: population based, sibling controlled cohort study

- Work ID: `nutr-pmc6457109`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.l1255`
- PMCID: `PMC6457109`
- Journal: BMJ (Clinical research ed.), 2019;365:l1255

## Target Work & Canonical Source Anchors

The target is a population-based, sibling-controlled cohort study of Swedish patients with stress related disorders (PTSD, acute stress reaction, adjustment disorder and other stress reactions) and incident cardiovascular disease. The canonical source is the PMC JATS XML, `pmc_pmc6457109`, with SHA-256 `690d24fa6f832ac0463d051914973703feb663884d85b52c68f698eeaa348690` as recorded in `source_snapshot.json`. Precheck found three tables, two figures and one supplement. The study reports 136 637 exposed patients, 171 314 unaffected full siblings and 1 366 370 matched unexposed people, with 106 180 sibling clusters.

Prior scrutiny: Crossref lists a published correction dated 2019-04-23 (doi 10.1136/bmj.l1850). The PMC correction notice states that a figure 2 label was changed from "fatal cerebrovascular events" to "fatal cardiovascular events" and that one results hazard ratio for one year or longer, after adding psychiatric and somatic history, was corrected from 1.28 to 1.29. The cached JATS XML already reads 1.29 in that sentence. The figure label is outside the table-based checks in this bundle.

## Audited Claims & Verbatim Quotes

The audited claims are the cohort composition in Table 1, the hazard ratios and confidence intervals in Tables 2 and 3, and the text sentences that restate table values. Each sealed check cites a verified quote from `desk.py quote`. For example, the Table 1 education block is anchored by the verbatim fragment "Educational level: <9 years 3780 (3.56) 9270 (5.41) 5207 (3.81) 45 425 (3.32) 9-12 years 75 863 (71.45) 118 617", and the Table 2 sibling fully adjusted row by "1.64 (1.45 to 1.84)".

The methods sentence used for the Table 1 checks is: "We retrieved information about educational level, family income, and marital status from the Longitudinal Integration Database for Health Insurance and Labor Market." The methods sentence used for the hazard-ratio checks is the Statistical analysis statement that hazard ratios were "derived from conditional Cox regression models".

Several text sentences restate table values and were matched directly. The abstract hazard ratio of 1.64 (1.45 to 1.84) for the first year matches the Table 2 sibling row "As above + history of severe somatic diseases". The abstract 1.29 (1.24 to 1.34) beyond one year, and 1.71 (1.59 to 1.83) and 1.36 (1.33 to 1.39) in the matched cohort, also match Table 2. The results sentence that 1617 people had a cardiovascular event in the first year equals 811 plus 806 in Table 2, and the 18 522 events beyond one year equals 7246 plus 11276.

## Deterministic Forensic Verification

Twenty-eight checks were sealed. Fourteen are `supplement_conservation` count-sum checks on the four Table 1 breakdowns (education, family income, marital status and type of stress related disorder), one per printed cohort column: four columns for each of the first three breakdowns and two for the disorder-type breakdown, which prints only for the two exposed columns. Each count-sum reconciles exactly to the printed cohort total with zero gap (106 180; 171 314; 136 637; 1 366 370). Fourteen are `table_ratio_and_subgroup` checks that test every printed hazard-ratio interval in Table 2 for a symmetric log-scale midpoint at two decimals; all fourteen reproduce within the kernel's half-unit rounding. All 28 return REPRODUCED_CLEAN.

The count-sum checks use the supplement kernel because the Table 1 counts are space-separated (for example "75 863") and the contingency kernel's cell bindings cannot bind such tokens. In a trial run the contingency kernel's percentage test was applied to the same four breakdowns, 50 cells in all, and reproduced every printed percentage at two decimals. That trial run is not sealed. The remaining 20 printed percentages in Table 1 (sex, history of other psychiatric disorder, history of severe somatic diseases, family history of cardiovascular disease, and psychiatric comorbidity) were recomputed by hand from their printed counts and cohort totals and reproduce at two decimals.

The `log_ratio_ci_midpoint` mode was run on all 150 printed hazard-ratio triples in Tables 2 and 3. It flagged none of them. By hand, five of the 150 do not reproduce a symmetric log-scale midpoint within rounding. These five are not sealed, for the reason given below. They are:

- Table 3, sibling cohort, history of severe somatic diseases "Yes", all stress related disorders: 1.30 (1.15 to 1.50). Implied midpoint 1.313, with a rounding-feasible range of 1.308 to 1.318. Kernel asymmetry z 0.151; the printed point differs from the implied midpoint by 1.0%.
- Table 3, sibling cohort, history of severe somatic diseases "No", acute stress reaction: 1.32 (1.27 to 1.41). Implied midpoint 1.338, feasible range 1.333 to 1.343. Kernel z 0.512; difference 1.4%.
- Table 3, sibling cohort, history of severe somatic diseases "No", adjustment disorder and other stress reactions: 1.26 (1.20 to 1.37). Implied midpoint 1.282, feasible range 1.277 to 1.287. Kernel z 0.516; difference 1.8%.
- Table 3, sibling cohort, previous psychiatric disorder "Yes", PTSD: 2.16 (1.23 to 4.55). Implied midpoint 2.366, feasible range 2.360 to 2.372. Kernel z 0.273; difference 9.5%.
- Table 3, matched cohort, previous psychiatric disorder "Yes", PTSD: 1.35 (1.10 to 1.70). Implied midpoint 1.368, feasible range 1.362 to 1.373. Kernel z 0.116; difference 1.3%.

Printed values, derived values and figure readings are kept apart. Printed values are the counts, percentages, hazard ratios and confidence limits in the tables and text. Derived values are the sums, midpoints and person-year figures computed from printed numbers. No value was read from a figure image.

Other arithmetic in the text was recomputed and reproduces. The exclusions in the Methods (156 537 minus 139, 15 899, 24 and 3 838) leave 136 637. The "most (63%)" women statement matches the printed male share of 37.50% in the sibling exposed column, since 100 minus 37.50 is 62.50.

Derived values that were not sealed: the sibling-cohort and matched-cohort person-year totals printed in the Results (2 268 901 and 12 001 887), which the text attributes to Table 1, are not printed in Table 1. Summing events divided by the printed period-specific rates in Table 2 gives 2 239 188 (1.31% below the printed sibling total) and 11 911 046 (0.76% below the printed matched total). The abstract rate of 10.5 per 1000 person-years for exposed patients reproduces from the matched cohort (derived 10.52); the sibling-cohort unaffected siblings' rate of 8.4 reproduces (derived 8.42); the matched unexposed rate of 6.9 reproduces (derived 6.91).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed checks no counterfactual value is needed, because every printed count reconciles and every printed Table 2 interval reproduces within rounding. For the five unsealed hazard-ratio cells, the symmetric log-scale midpoint would have to lie inside the ranges listed above for the printed point estimate to be consistent with its interval. Each printed point differs from the implied midpoint by 1.0% to 9.5% of the point estimate, and the printed limits carry half-unit rounding of 0.005 at two decimals, which does not close those gaps. A reader who knows the interval method used for those cells could recheck them. The Methods name only Cox regression, and the printed intervals in Table 2 and in the other Table 3 rows are consistent with symmetric log-scale intervals.

The person-year gaps are 29 713 (sibling cohort) and 90 841 (matched cohort). Whether the rates and the person-year totals share one analytic sample cannot be determined from the paper. The sensitivity of the rate arithmetic to that question was not modelled.

## Falsification Checks & Alternative Explanations

For the Table 1 count-sum checks, the first alternative considered was a denominator other than the full cohort column, such as a total excluding the "Unknown" category. Under that alternative the printed percentages would not reproduce, and they do reproduce against the full column totals, so that alternative is ruled out for the 50 percentages in the four breakdowns and for the 20 others.

For the five hazard-ratio cells, the benign alternative is that those intervals were computed by a non-Wald method that produces asymmetric intervals on the log scale. The Methods do not state such a method, and the kernel does not take it into account, so the cells are reported rather than sealed. The printed `P for difference=0.002` for attained age below 50 versus 50 years in the sibling cohort is consistent with a Wald contrast built from the printed intervals (derived z of about 3.07, two-sided p about 0.002), but that is a derived statistic and is not sealed.

Text-to-table label mismatches were observed. The Results give age bands of 29 to 41 and 42 or older, whereas Table 3 prints 29 to 42 and 43 or older; the hazard ratios attached to those bands match the table. This is a labelling difference and does not affect any kernel check.

## Limitations & Scope of Verdict

The verdict covers the 28 sealed checks: the Table 1 count-sum reconciliations and the Table 2 hazard-ratio intervals. It does not cover figure values, including the heart failure, cerebrovascular and conduction disorder ratios reported only in figure 2, which were not read from an image. The supplementary tables (A to H) are referenced by the paper and were not available in the cache, so their numbers were not tested. The age-standardised rates mentioned in the Results (for example 8.7 versus 4.5 per 1000 person-years) are not printed in any table and were not tested.

The REPRODUCED_CLEAN verdict is limited to the sealed checks. Five printed Table 3 intervals and the person-year totals are described in this report without being sealed, for the reasons given above. Nothing in this report asserts a cause for those values. The verdict does not evaluate the study's design, its confounding control or its conclusions.
