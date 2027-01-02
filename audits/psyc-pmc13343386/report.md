# Audit Report: Estimating the effects of hypothetical loneliness interventions on memory function among middle-aged and older adults in the United States.

- Work ID: `psyc-pmc13343386`
- Track: `psych-behavior`
- DOI: `10.1093/aje/kwag044`
- PMCID: `PMC13343386`
- Journal: American Journal of Epidemiology

## Target Work & Canonical Source Anchors

The article emulates a target trial of hypothetical interventions that would eliminate loneliness, either at baseline only or sustained over follow-up, compared with the natural course. It uses the Health and Retirement Study (2006 to 2018), an analytic sample of 10,136 participants (representing 50,209,090 community-dwelling adults), and targeted maximum likelihood estimation with Super Learner for time-varying confounding. The outcome is a composite memory score standardized to the baseline distribution.

The canonical source is the PMC JATS XML, `pmc_pmc13343386` (`jats_xml`), at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13343386&retmode=xml` (SHA-256: `a2de1401130c6af546f259eb88531120a9f41ac427ca455b8a9b842e70d4ddfd`). The supplementary material (Tables S1 to S15, Figures S1 and S2) was not retrieved, so no estimate printed only there is tested. Figure images were not read numerically.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four sets of printed counts and percentages were tested. Each is a contingency check with every printed percentage reproduced from its printed count and printed column denominator.

1. Table 2, race and ethnicity block. Rows: Non-Hispanic White 6340, 861, 242 (76.5, 58.9, 63.4); Non-Hispanic Black 1038, 285, 53 (12.5, 19.5, 13.9); Hispanic 708, 273, 67 (8.5, 18.7, 17.5); Other 207, 42, 20 (2.5, 2.9, 5.2). Printed column N: 8293, 1461 and 382 (the table header, which also gives 10 136 for the total column).
2. Table 2, comorbidities. Diabetes 1176 (14.2), 319 (21.8), 68 (17.8); hypertension 4061 (49.0), 828 (56.7), 206 (53.9); stroke 297 (3.6), 94 (6.4), 27 (7.1).
3. Table 2, sex. Women 4996 (60.2), 1044 (71.5), 100 (26.2).
4. Results, loneliness trajectories: "Among 8184 participants with loneliness assessed at all six waves"; "169 (2.1%) experienced persistent loneliness"; "5122 (62.6%) experienced persistent non-loneliness"; "2893 (35.3%) experienced transient loneliness".

Table 3 (TMLE estimates of mean memory change) and the Abstract values that repeat its 12-year row are listed in the inventory as not recomputable from printed values. The Abstract describes the sustained intervention as eliminating loneliness "for 10 years", whereas the Methods describe elimination "at each time point". This wording is not a printed statistic and is not tested.

## Deterministic Forensic Verification

Rows run: 4 contingency checks covering 27 printed cells (race block 12, comorbidities 9, sex 3, trajectories 3). Rows passed: 27. Rows sealed: 4.

- chk-1, race and ethnicity block, all 12 cells. The four race rows add to the printed column N exactly: 6340 + 1038 + 708 + 207 = 8293; 861 + 285 + 273 + 42 = 1461; 242 + 53 + 67 + 20 = 382. Each percentage equals its exact value rounded to one decimal. Examples: 6340 / 8293 = 76.450 (printed 76.5); 861 / 1461 = 58.932 (printed 58.9); 242 / 382 = 63.351 (printed 63.4). The 76.5 cell lies 0.00002 above the half-way point, which the half-up rule resolves to 76.5.
- chk-2, comorbidities, 9 cells: 1176 / 8293 = 14.181 (14.2); 319 / 1461 = 21.834 (21.8); 68 / 382 = 17.801 (17.8); 4061 / 8293 = 48.969 (49.0); 828 / 1461 = 56.674 (56.7); 206 / 382 = 53.927 (53.9); 297 / 8293 = 3.581 (3.6); 94 / 1461 = 6.434 (6.4); 27 / 382 = 7.068 (7.1).
- chk-3, women row, 3 cells: 4996 / 8293 = 60.244 (60.2); 1044 / 1461 = 71.458 (71.5); 100 / 382 = 26.178 (26.2).
- chk-4, trajectories: 169 + 5122 + 2893 = 8184 exactly. 169 / 8184 = 2.065 (2.1); 5122 / 8184 = 62.586 (62.6); 2893 / 8184 = 35.349 (35.3). The 80.7% of the analytic sample, 8184 / 10136 = 80.74, also matches.

Other rows of Table 2 were recomputed by hand. Many rows in the social contact, isolation, smoking, physical activity, self-rated health, pain, marital status and employment blocks print a Missing percentage, so their denominators are the column N less the printed missing share (for example 10,136 x (1 - 0.2390) for social activities in the total column). Each printed percentage in those rows reproduces at that denominator within the half-unit bounds of the printed percentage and of the printed Missing share. Those denominators are not printed as counts, so these rows cannot be bound and are not sealed. The two rows flagged by the automated denominator screen (Table 2, total and Missing columns) were recomputed in this way, and the Total column was recomputed at 10,136 minus the printed missing share.

The education block is explained. Its No column sums to 8291, two below the printed 8293. The printed Missing row gives 0.02% for that column, which is about 2 of 8293, so the shortfall is accounted for by the article's own missing data.

The text statement "Missing ... ranged from 0% to 59%" is consistent with the printed maximum of 58.52% (rounded to 59).

The TMLE estimates in Table 3 were examined for arithmetic. For example, the 12-year sustained difference is -0.56 - (-0.58) = 0.02, which matches the printed 0.02. The 12-year baseline difference is 0.00, and the printed intervals overlap the printed estimates at rounding. These values depend on the unrounded model output, so they are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

For the sealed checks, the counterfactual question is whether a single printed count could be changed so that the printed percentage would reproduce. No count changes were needed: all 27 percentages reproduce from their printed counts and printed denominators. For the education block, the counterfactual denominator is 8291 (the sum of the printed No-column counts), which gives 14.6% for the printed 1210 count as well, so the block reproduces on either denominator.

For the percentage reduction of 3.3% at 12 years, the printed estimates give 100 x (-0.58 - (-0.56)) / (-0.58) = 3.45%. Moving each printed value by its half unit gives a range of about 1.7% to 5.1%, which contains the printed 3.3%. The value cannot be tested without the unrounded estimates.

The figure images (Figures 2 and 3) were not read numerically.

## Falsification Checks & Alternative Explanations

Alternative explanations considered for the printed percentages:

1. The denominators of the rows with Missing shares are the column N less missing cases. This explains every row flagged by the automated denominator screen, and it is the reason those rows are not sealed: the denominator is not printed as a count.
2. The comorbidity and sex rows have a Missing share of 0.00% or near zero in every column, so the column N is the denominator. These rows are sealed.
3. The race block is a partition of each column: the four rows sum exactly to the printed column N. The percentages are therefore the share of the column, not a share of the total. This is consistent with the printed values.
4. The trajectory percentages use the 8184 participants with loneliness at all six waves. The three categories sum to 8184 exactly, so no other denominator is needed.

Not sealed, with the concrete reason for each:

- Table 3 TMLE estimates and the Abstract values that repeat them: the model output is not printed with enough precision to recompute the estimates, so no deterministic check applies.
- The "3.3% reduction" statement: stated to be calculated from unrounded estimates, so it cannot be tested from printed values.
- Abstract "for 10 years" against Methods "at each time point": a description of the intervention, not a statistic.
- Table 2 rows with printed Missing shares: denominators are not printed as counts. Each printed percentage reproduces within rounding, so there is no failing row to seal.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the four sealed contingency checks, which cover the race and ethnicity block, the comorbidity rows, the sex row and the loneliness trajectory percentages. The verdict does not cover the TMLE estimates, their confidence intervals, the sensitivity analyses, the subgroup analyses or the supplementary tables, because those are model outputs or supplementary files that were not retrieved and cannot be recomputed from the printed text. The Total column of Table 2 is not sealed because its denominator, 10 136, is printed with a space and cannot be bound as a single printed count.

The four sealed checks test the internal arithmetic of the printed counts and percentages. They do not test whether the TMLE estimates are correct, whether the confounder adjustment is adequate, or whether the missing-data imputation is appropriate, and they do not establish that the article's causal conclusions hold.
