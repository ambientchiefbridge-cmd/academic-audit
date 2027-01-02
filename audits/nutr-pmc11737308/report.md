# Audit Report: Physical activity and incident cardiovascular disease in breast cancer survivors: the Pathways Study.

- Work ID: `nutr-pmc11737308`
- Track: `nutrition-epi`
- DOI: `10.1093/jncics/pkae123`
- PMCID: `PMC11737308`
- Journal: JNCI Cancer Spectrum

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC11737308 (`pmc_pmc11737308`, SHA-256 `fd4795b627e4567bcf8ef39d288e6759f0ae210ad4d1551da98b8f4f935d6805`). The paper reports a prospective cohort of 4504 women with invasive breast cancer (Pathways Study). It analyses 4079 women, reports a primary composite cardiovascular-disease hazard ratio for meeting the physical activity guidelines, gives per-outcome hazard ratios (Table 2), per-quartile estimates (Table 3), attributable-risk estimates (Table 4), and baseline characteristics stratified by guideline status (Table 1).

Supplementary Tables S1 to S3, Supplementary Figure S1 and the flowchart in Figure 1 were not downloaded or read. Figure 2 (cumulative incidence curves) was not read. Checks use the printed text and tables only. Values are labelled printed when they appear in the article, and derived when they were recomputed from printed values. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are: (1) the participant flow in the Statistical analysis paragraph, examined and left unsealed; (2) the Table 1 counts and percentages by race, stage, radiation and CVD events; (3) the abstract's cardiac-arrest hazard ratio and its confidence interval compared with Table 2; (4) the primary hazard ratio and its confidence interval; (5) the per-outcome P values in Table 2, compared with their confidence intervals.

Quoted passages examined include: "Of the 4504 women enrolled in the Pathways Study, 372 were excluded because they were missing information on prevalent CVD before their breast cancer diagnosis, 41 were missing information on physical activity, and 61 were diagnosed with metastatic breast cancer"; the Table 1 rows for non-Hispanic Black (196 (7%), 134 (10%), 162 (6%)), ER status negative (459 (17%)), Stage I (689 (54%)) and radiation Yes (1814 (45%)); and the abstract sentence giving the cardiac-arrest hazard ratio as 0.68 with a 95% confidence interval of 0.49 to 0.99, compared with the Table 2 row giving 0.68 (0.46 to 0.99).

## Deterministic Forensic Verification

6 checks are listed in the proof. Five record a discrepancy: four Table 1 margin or percentage checks and one abstract-against-Table 2 claim mismatch. One records a reproduced value (the primary hazard ratio midpoint).

1. Non-Hispanic Black, Total column. The printed No (134) and Yes (162) counts sum to 296. The printed total is 196. Changing one digit closes the gap. The printed 7% reproduces on 296 (7.26%, derived) and not on 196 (4.81%, derived). Tier 2, no headline impact.
2. ER negative, Yes column. Printed 459 of 2790 gives 16.45% (derived), which rounds to 16%, not the printed 17%. On the block sum of the ER rows (2789) the value is 16.46% (derived), still 16%. Tier 3, no headline impact.
3. Stage I, No column. Printed 689 of 1289 gives 53.45% (derived), which rounds to 53%, not 54%. The stage rows sum exactly to 1289 in that column, so no smaller base applies. Tier 3, no headline impact.
4. Radiation Yes, Total column. Printed 1814 of 4079 gives 44.47% (derived), which rounds to 44%, not 45%. The radiation rows sum to 4079. Tier 3, no headline impact.
5. Cardiac arrest, abstract against Table 2. The abstract gives the lower confidence limit as 0.49. Table 2 and the Results text give 0.46. The log-scale midpoint of 0.49 to 0.99 is 0.70 (derived), which does not match the printed hazard ratio of 0.68. The midpoint of 0.46 to 0.99 is 0.675 (derived), which rounds to 0.68. Tier 2, no headline impact.
6. Primary hazard ratio midpoint. HR 0.75 with 95% CI 0.60 to 0.94 gives a log-scale midpoint of 0.7516 (derived), which rounds to 0.75. Reproduced.

Every printed P value in Table 2 was compared with the P implied by its hazard ratio and confidence interval, using a Wald z on the log scale and the rounding bounds of each printed value. All 18 rows in Table 2 fall inside their rounding bounds (derived); the closest rows are cardiac arrest for meeting guidelines (printed P .04, derived range .0401 to .0580) and valvular disease (printed P .21, derived range .189 to .229). Only one row is sealed, as a representative check. The Table 3 trend P values cannot be recomputed from the printed values.

Rows checked in Table 1 (all 40 categorical rows against the column totals 4079, 1289 and 2790) and the count-sum checks: 40 rows run; the rows that fail their own column base and are not explained by a block sum are the four sealed checks above. Rows that reproduce only on their own block sum are listed under unsealed rows below.

## Unsealed rows and reasons

- Participant flow. The printed exclusions (372, 41 and 61) total 474 (derived), while 4504 less the 4079 analysed is 425 (derived), a difference of 49. The paper does not state that the three exclusion reasons are mutually exclusive. If 49 women met two reasons, the flow closes. Figure 1 was not read. Not sealed: a sum over reasons that may overlap is not a deterministic failure.
- Former smoker, Total column (printed 39%). On the smoking block sum of 4072 the value is 38.56% (derived), which rounds to 39%. The block is 7 short of 4079, which the paper does not explain. Not sealed: the percentage reproduces on its own block, and the shortfall is a block the participants could leave unanswered.
- Never smoker, Yes column (printed 58%). On the smoking Yes block of 2783 the value is 57.60% (derived), which rounds to 58%. Not sealed, for the same reason.
- College graduate, Yes column (printed 30%). On the education Yes block of 2789 the value is 29.51% (derived), which rounds to 30%. On 2790 it is 29.50%, outside the rounding bound. Not sealed: the education block is one short of its column, so the block is its own base.
- Endocrine therapy rows (printed 25% and 75% in Total; 75% in Yes). On the endocrine block sum of 4050, the Total values are 25.26% and 74.74% (derived). On the endocrine Yes block of 2770, the Yes percentage is 74.98% (derived). Not sealed: the block is 29 short of 4079 in total and 20 short in the Yes column.
- HER2 rows (printed 14% in No, 87% in Total, 87% in Yes). On the HER2 block sums (1236 for No, 3909 for Total, 2673 for Yes), the values are 13.59%, 86.62% and 86.72% (derived). Not sealed: the HER2 block is 170 short of 4079 in total; the paper does not state why.
- Ischemic heart disease, Total column (printed 5%). The printed 182 of 4079 gives 4.46% (derived). The Methods state that women with a prevalent condition were excluded from analyses of the same incident condition, so the base for each outcome is smaller than 4079. The base is not printed; any base from 3310 to 4044 (derived) reproduces 5%. Not sealed: the base cannot be determined from the text.
- Arrhythmia, Yes column (printed 10%). The printed 264 of 2790 gives 9.46% (derived). The per-event base is not printed, and the same exclusion rule may apply. Not sealed.
- Race and ethnicity block. The American Indian and Alaska Native row is not printed. With 296 for non-Hispanic Black, the three printed rows and the White row leave 83 for that group (derived, 2.0% of 4079), which matches the text. With 196 the remainder would be 183 (4.5%, derived), which does not match the text. This supports the sealed count correction above and is not a separate finding.
- Table 4 attributable-risk percent (37%) and population attributable-risk percent (15%). The Methods do not state the formula or the exposure prevalence. The crude event-rate attributable risk from Table 1 is 32.3% (derived), and 1 minus the adjusted hazard ratio is 25% (derived). Neither reproduces 37%. Inconclusive: the method is not stated.
- Abstract and Results sentences on the primary hazard ratio and the continuous and quartile estimates were compared with Tables 2 and 3. They agree at the printed precision. The quartile hazard ratios in the Results (quartile 3, 0.67 and 0.55; quartile 4, 0.66 and 0.56) match Table 3.
- Figure 1 flowchart and Figure 2 curves: not read.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Table 1, each sealed row was tested for the smallest change that would close it. For the non-Hispanic Black count, a change from 196 to 296 closes the count and makes the printed 7% reproduce. For the ER, Stage I and radiation percentages, no single base between the printed total and the printed block sum reproduces the printed value, so the correction is not a base change.

For the abstract cardiac-arrest interval, a lower limit of 0.46 makes the printed hazard ratio of 0.68 consistent with the log-scale midpoint (0.675, derived). A lower limit of 0.49 would require a hazard ratio of about 0.70 (derived).

The effect of these findings on the primary result is not tested. No refit was performed, because individual-level data were not available.

## Falsification Checks & Alternative Explanations

Participant flow: the alternative that some women met two exclusion reasons was considered. It closes the gap, and the paper does not rule it out, so the flow is reported and left unsealed.

Table 1 percentages: for each sealed row, the own block sum was tested first, then the overall total. The four sealed rows do not reproduce on either base. The rows that do reproduce on their own block sum are listed as unsealed; they are not findings by the block rule.

The abstract interval: the alternative that the abstract is correct and Table 2 is wrong was considered. The midpoint check favours the table value (0.46), because the table value produces a midpoint consistent with the printed hazard ratio. The Results text also gives 0.46.

Table 2 P values: the alternative that the P values are not Wald-based was considered. The paper does not state the P-value method. Every Table 2 row nevertheless falls inside the range implied by a Wald z on the log scale, so no sealed finding depends on that choice.

## Limitations & Scope of Verdict

The verdict covers the printed text and the printed Tables 1 to 4. It does not cover the supplementary tables, Figure 1, or Figure 2, which were not downloaded or read. No individual-level data were available, so no model was refitted. The sealed findings are arithmetic and internal consistency findings. None changes the direction of the primary hazard ratio or the significance decision at the printed P of .01. The headline impact is recorded as not affecting the headline for all five. The participant-flow difference of 49 is reported above and is not part of the verdict.
