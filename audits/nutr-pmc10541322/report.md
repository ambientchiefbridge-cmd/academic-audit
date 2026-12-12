# Audit Report: Exploratory profiles of phenols, parabens, and per- and poly-fluoroalkyl substances among NHANES study participants in association with previous cancer diagnoses

- Work ID: `nutr-pmc10541322`
- Track: `nutrition`
- PMCID: `PMC10541322`
- Journal: Journal of Exposure Science & Environmental Epidemiology

## Target Work & Canonical Source Anchors

The audited article is a cross-sectional analysis of NHANES participants aged 20 years and older, comparing self-reported previous cancer diagnoses with urinary phenol, paraben and PFAS biomarker concentrations. The canonical source is the PMC JATS XML for PMC10541322, captured in the source snapshot. The article reports two analytical datasets, a PFAS population of 16,696 people and a phenol/paraben population of 10,428 people. Both totals match the sums of the printed men and women columns in Table 1 (8,010 plus 8,686, and 5,084 plus 5,344).

No figure image was read for any value in this report. Every number below is either printed in the XML, derived by arithmetic from printed numbers, or a bound computed from a printed number.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 race percentages, the Table 2 reproductive-cancer and prostate-cancer percentages, and two odds ratios from the Results section. The XML prints the race row Non-Hispanic White as 3358 (41.9%) for men in the PFAS population. It prints 2232 (41.8%) for women in the phenol/paraben population. Table 2 prints reproductive-cancer counts of 207 (3.3%) for men in the PFAS population and 255 (3.7%) for women in the PFAS population.

The Results section prints the odds ratio for PFDE in melanoma among women as OR:2.07, 95% CI: 1.25, 3.43. It prints the odds ratio for PFOS in ovarian cancer among White women as OR in White women: 4.34, 95% CI: 1.24, 15.1. The Methods section states that the associations were evaluated using logistic regression models adjusted for key covariates.

## Deterministic Forensic Verification

Six checks were run, and all six returned REPRODUCED_CLEAN. Four were contingency checks on counts and percentages, and two were log-ratio checks on odds ratios.

The first two checks tested the race distributions. For men in the PFAS population, the five race categories were entered as a single column with a column total of 8,010, and all five printed percentages were compared at one decimal. The same procedure was applied to women in the phenol/paraben population, with a column total of 5,344. The race categories in both columns sum exactly to the printed column N.

The third and fourth checks tested the reproductive-cancer percentages for men and women in the PFAS population. Each Yes count was entered with its No count, and the row total equals the printed table N (6,360 for men and 6,886 for women). The printed percentages 3.3 and 3.7 were compared at one decimal.

The fifth and sixth checks tested the odds ratios by the log-scale midpoint method at two decimals. The PFDE odds ratio 2.07 with interval 1.25 to 3.43 and the PFOS odds ratio 4.34 with interval 1.24 to 15.1 both passed.

Table 2 also contains a set of percentages that were recomputed and matched the printed values for the prostate, testicular, breast, ovarian, melanoma and thyroid rows. These rows were not entered as separate checks because they repeat the same arithmetic as the reproductive-cancer checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the men-PFAS race column, the recomputed percentages are 41.92, 21.14, 15.13, 9.13 and 12.68. Each rounds to its printed value at one decimal. For the women-phenol race column, the recomputed percentages are 41.77, 22.06, 15.79, 10.25 and 10.12. The printed 10.3 for the Other Hispanic category sits at 10.254 before rounding, so it is the least distant value from a rounding boundary in that column.

For the reproductive-cancer checks, the men-PFAS value 207 of 6,360 is 3.255 percent, and the women-PFAS value 255 of 6,886 is 3.703 percent. Both round to the printed values with no adjustment.

For the odds-ratio checks, the geometric midpoint of the printed PFDE bounds is 2.0706, with a rounding-bound range of 2.0650 to 2.0763. The printed 2.07 lies inside that range. For the PFOS odds ratio, the geometric midpoint is 4.3271, with a rounding-bound range of 4.3177 to 4.3366. The printed point range 4.335 to 4.345 overlaps the midpoint range, so the printed value is consistent with its bounds.

Sensitivity to rounding is small for every clean check. No printed value required a count or bound change to reproduce.

## Falsification Checks & Alternative Explanations

Each clean check carries the methods quote as its required falsification field. The quote states that logistic regression models adjusted for key covariates were used. The recomputed values depend on printed counts and printed bounds only. The adjusted models themselves were not recomputed, so the odds-ratio checks test arithmetic consistency, not the regression estimates.

A survey-weighting explanation was considered for the race and cancer percentages. The printed percentages match unweighted counts over the printed denominators, and the Methods excerpt quoted here does not state whether NHANES survey weights were applied. The match therefore describes the table as printed.

A discrepancy was observed in the uterine-cancer rows and was not counted. In Table 2, the uterine-cancer rows for women print 51 (0.8%) and 37 (1.1%), and their Yes and No counts sum to 6,266 for the PFAS population and 3,469 for the phenol/paraben population. Those sums are 620 and 338 below the table N of 6,886 and 3,807. The printed percentages match the smaller sums, not the table N. The reproductive-cancer row uses the full table N, so the reproductive total and the uterine row use different denominators. The Table 2 caption describes participants with complete data on the cancer outcome, which may account for the smaller sums, but the text does not name the uterine-specific exclusion. A contingency check on this row would therefore depend on an undisclosed missing-data rule, so it was reported rather than entered as a finding.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency between printed counts, printed percentages and printed odds-ratio intervals in the PMC JATS XML. It does not assess the regression models, the covariate set, the exposure measurements, or the causal interpretation. The typeset PDF and the NHANES supplementary tables were not examined, and the verdict does not extend to them.

The uterine-cancer denominator discrepancy is not resolved by the audited text. A reader can check it against the full Table 2 footnotes in the typeset article. The verdict is REPRODUCED_CLEAN because six substantive checks passed and no defect check was confirmed. The uncounted discrepancy is noted in the falsification section and does not change the verdict code.

Derived values in this report include the race and reproductive totals, the uterine denominators 6,266 and 3,469, the 620 and 338 differences, the geometric midpoints and rounding ranges. Printed values are the counts, percentages and odds ratios taken from the XML.
