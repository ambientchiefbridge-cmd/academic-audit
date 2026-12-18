# Audit Report: Associations of healthy lifestyle and socioeconomic status with mortality and incident cardiovascular disease: two prospective cohort studies.

- Work ID: `nutr-pmc8044922`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.n604`
- PMCID: `PMC8044922`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text (`pmc_pmc8044922`, SHA-256 `c2785ab3fca442a4126102accf4dcf00e6381021073249024c3e4b171a96584a`), retrieved for this run. The study pairs a US National Health and Nutrition Examination Survey (NHANES) sample of 44,462 adults with a UK Biobank sample of 399,537 adults. Socioeconomic status (SES) is a latent-class variable with three levels, and the outcomes are all-cause mortality, CVD mortality and incident CVD. The paper has two tables and two figures. Precheck found no retracted references and no prior scrutiny. Precheck located one supplement file, which was not reviewed.

Values in this report are labelled as printed (copied from the JATS table or abstract text), derived (computed by the auditor from printed values), or read from a figure image (none were used).

## Audited Claims & Verbatim Quotes

The audited statements are the baseline counts and percentages in Table 1 for both cohorts, the adjusted and unadjusted hazard ratios and confidence intervals in Table 2, the printed mediation proportions, and the matching abstract values. The abstract hazard ratios (2.13, 1.96, 2.25 and 1.65, each with its interval) and the four mediated percentages (12.3, 4.0, 3.0 and 3.7) match the adjusted column and the mediation column of Table 2 exactly. The abstract absolute risks per 1000 person-years were not recomputable, because person-time is not printed.

Verbatim anchors for the sealed checks are the Table 1 UK Biobank mean-age and men rows and four adjusted hazard-ratio rows in Table 2. Each was located with `desk.py quote` and is stored in `proof.json`.

## Deterministic Forensic Verification

Rows run and sealed. Six rows were sealed, and all reproduce: two weighted-mean rows (UK Biobank mean age across the three SES groups, 79,697, 210,935 and 108,905 participants with printed means 52.5, 55.7 and 59.5; and the UK Biobank percentage of men, printed 51.4, 48.1 and 43.5 by group and 47.5 overall, treated as the mean of a binary indicator) and four log-scale midpoint rows for adjusted hazard ratios (UK Biobank all-cause 1.96 (1.87 to 2.06), CVD mortality 2.25 (2.00 to 2.53), incident CVD 1.65 (1.52 to 1.79), and US NHANES all-cause 2.13 (1.90 to 2.38)).

Derived values. The UK Biobank weighted mean age is 56.097, against a printed 56.1. The weighted percentage of men is 47.504, against a printed 47.5, and the printed count 189,813 of 399,537 gives 47.51 percent. The four midpoint rows test only interval symmetry and are not counted toward the minimum of two substantive checks; the two weighted-mean rows carry the clean verdict. The geometric midpoints of the four sealed intervals are 1.9627 (printed 1.96), 2.2494 (printed 2.25), 1.6495 (printed 1.65) and 2.1265 (printed 2.13). All four differ from the printed ratio by less than 0.005, which is the half-unit of two decimals.

Rows run and not sealed. I also ran the other sixteen hazard-ratio rows in Table 2 (both unadjusted and adjusted columns, both cohorts, all three outcomes) through the same midpoint kernel, and all pass. The eight mediation proportions were tested by hand: each printed value lies inside the rounding bounds of a log-scale ratio formula, 1 minus ln(adjusted HR) divided by ln(unadjusted HR). The table does not state this formula, so these rows were not sealed.

UK Biobank Table 1 was checked by hand across 24 rows and 96 printed cells. The income, occupation and education partitions each sum to 399,537 (105,098 + 206,809 + 87,630; 372,167 + 27,370; 188,002 + 153,752 + 57,783), and every printed percentage reproduces from the printed counts within 0.05 point. These rows were not sealed, because the JATS prints thousands separators as spaces (for example "105 098"), and the flow-mode binding gate cannot match a spaced token to an integer parameter.

US NHANES Table 1 was also checked. Counts in the three SES columns sum to the printed group totals, but printed percentages do not reproduce from those counts. The footnote says the NHANES estimates are survey-weighted, so these percentages were not counted. Two examples show the size of the gap: the "White ethnicity or race" row gives 21,392 of 44,462 (48.1 percent unweighted) against a printed 73.6 percent, and the men row gives 21,869 of 44,462 (49.2 percent) against a printed 48.7 percent. The table does not print the weighted denominators, so the gap cannot be assessed further.

Sibling variables. Table 1 has one continuous row for UK Biobank (mean age), which was sealed. The NHANES mean age (printed 46.5; unweighted group means give 46.41) is survey-weighted and was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the UK Biobank mean-age row, the derived weighted mean is 56.097. The kernel flags a weighted-mean row only when the printed total differs from the derived value by more than two half-units of the printed decimal (0.10 here). The row would therefore flag only if the printed total were below 55.997 or above 56.197. The printed 56.1 lies inside that band.

For each sealed hazard ratio, the kernel's asymmetry rule flags a row only when the rounding intervals of the printed ratio and of the derived midpoint do not overlap and the printed ratio differs from the derived geometric midpoint by more than the larger of 0.0125 and 3 percent of the ratio. For the four sealed rows that threshold is 0.0588 (UK Biobank all-cause), 0.0675 (CVD mortality), 0.0495 (incident CVD) and 0.0639 (NHANES all-cause). The printed ratios differ from their derived midpoints by 0.004 or less, and the printed ratios lie inside their printed intervals, so neither condition holds.

## Falsification Checks & Alternative Explanations

For the mean-age row, the main alternative is that the printed means use a different age reference, such as age at baseline versus age at analysis; the table does not state which, and the row was run on the printed values as given. For the hazard ratios, the main alternative is that the printed intervals were computed on the additive scale rather than the log scale. The midpoint agreement at the 0.005 level argues against that explanation for all four sealed rows, and the same holds for the other twelve rows that were run.

For the NHANES percentages, the survey weights are the stated explanation. This is plausible but cannot be tested without the weighted denominators, so the discrepancy is reported and not counted. For the mediation proportions, only the log-scale formula was tested. Other formulas were not tested, so the formula is treated as unidentified rather than confirmed, and no finding is raised.

## Limitations & Scope of Verdict

The verdict covers the six sealed rows and nothing beyond them. The supplement was not reviewed. Person-time, covariate values and NHANES survey weights are not printed, so absolute risks, adjusted incidence rates and the NHANES percentages could not be recomputed. The UK Biobank Table 1 partitions were checked by hand but not sealed because of the spaced-digit format described above. The verdict is REPRODUCED_CLEAN for the sealed rows and does not address any other printed value.
