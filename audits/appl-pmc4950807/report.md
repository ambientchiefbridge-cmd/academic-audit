# Audit Report: The impact of internal displacement on child mortality in post-earthquake Haiti: a difference-in-differences analysis.

- Work ID: `appl-pmc4950807`
- Track: `applied-econ`
- PMCID: `PMC4950807`
- Journal: International journal for equity in health
- Funding: University of Hawai'i at Manoa RTRF start-up funds (JATS funder group)

## Target Work & Canonical Source Anchors

The target is a difference-in-differences study of displacement status (camp, non-camp internal displacement, non-displaced) and infant and child mortality after the January 2010 earthquake, using the 2012 Demographic and Health Survey for Haiti. The canonical source is the PMC JATS full text (`pmc_pmc4950807`, SHA-256 `d12c526d3e1e5df2fa4f7841fb059da870e1c5878741c608b31fc48edd2cc06a`, retrieved through the NCBI efetch endpoint recorded in the snapshot). No trial registry applies to this observational study, and no supplement was found by the precheck.

The matched analytic sample is 21,417 births from 6,011 households (text, and Table 1 column totals, which sum to exactly these values). The pre-matched sample in Table 4 sums to 29,013 births from 7,646 households (derived from the printed columns). The precheck found five tables and zero figures. The JATS editorial metadata give received 2016-04-06, accepted 2016-07-11, and published 2016-07-19.

## Audited Claims & Verbatim Quotes

The audit tested the printed odds ratios and confidence intervals in Tables 2, 3, and 5, and one regression coefficient reported in the text. Four odds ratios were submitted to the ratio kernel for log-scale symmetry and point containment:

- Table 2, infant mortality, camp by post-earthquake interaction: "2.34* 1.15 to 4.75"
- Table 2, under-5 mortality, camp by post-earthquake interaction: "2.34* 1.10 to 5.00"
- Table 3, indoor spraying, camp compared with non-displaced: "22.53*** 11.08 to 45.80"
- Table 3, anemia level, camp compared with non-camp IDP: "1.57* 1.07 to 2.30"

The text reports a displacement coefficient for water access, printed as "-5.37 (95 % CI -9.41 to -1.32)", described as an OLS result that is not shown. The methods sentence that describes the estimation of the linear and ordered models reads: "for which an ordinary least squares model and an ordered logit model are estimated respectively."

## Deterministic Forensic Verification

Five checks were run. All five reproduced cleanly. The four odds ratios each have a geometric midpoint equal to the printed estimate within the printed precision: 2.337 for the infant interaction, 2.345 for the under-5 interaction, 22.527 for indoor spraying, and 1.569 for anemia (all derived as the square root of the product of the bounds). The kernel's log-scale asymmetry z values were 0.003, 0.006, 0.000, and 0.004 respectively, and no point-containment anomaly was found. The regression coefficient of -5.37 lies inside its printed interval, and the interval midpoint is -5.365 (derived), which rounds to the printed value. No standard error or t-statistic is printed, so the algebraic SE check was not run.

Every odds ratio in Tables 2, 3, and 5 (69 printed rows) was also passed through the same log-scale kernel, and none was flagged. The four rows above were selected as the checks in the bundle.

No Table 1 or Table 4 percentage row was used as a verified check, because the unit of analysis for those rows is not stated (see Limitations).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram plots the four verified odds ratios and their printed intervals on a log scale, with the odds ratio of 1 marked. The positions are computed from the printed values. No figure image from the article was read.

For each verified odds ratio, the printed estimate sits at the log midpoint of the printed interval within rounding. The sensitivity of each check to rounding is small: moving each printed bound and estimate by half a unit in its last printed decimal shifts the geometric midpoint by at most 0.0065 for the infant, under-5, and spraying odds ratios and by at most 0.0054 for the anemia odds ratio (derived). For the water coefficient, the printed point lies 4.04 units above the lower bound and 4.05 units below the upper bound (derived).

If one of the printed intervals had been printed with its bounds swapped, or with the estimate outside the interval, the kernel would have flagged it. None was flagged, so no counterfactual value is required to reconcile these five printed rows.

## Falsification Checks & Alternative Explanations

The required falsification field for `table_ratio_and_subgroup` at REPRODUCED_CLEAN is `methods_quote`. The odds ratios use a logit model, stated in the methods as: "We use a logit model to analyze the impact of IDP on infant and child mortality". The anemia odds ratio is described in the methods as an ordered logit on an ordinal outcome, which means the printed odds ratio is a cumulative-model quantity and not the odds of severe anemia alone. The text describes the anemia result as "a significantly higher likelihood of having severe anemia", which is a different description from the printed model. This wording is noted and not counted.

The water coefficient uses the methods sentence on OLS estimation for continuous outcomes. The printed interval is symmetric about the printed estimate, which is consistent with a Wald-type interval.

Alternative explanations for the Table 1 percentage discrepancy were considered. The percentages may be weighted or computed on births rather than households; the camp column is consistent with births, but the table header states households. The percentages may also use a non-missing subset. The paper does not state the unit or the denominator for each row, so these explanations cannot be distinguished from the printed text.

## Limitations & Scope of Verdict

The audit covers the printed odds ratios and intervals in Tables 2, 3, and 5, the printed water coefficient in the text, and the printed Table 1 and Table 4 counts and percentages. It does not cover the DHS microdata, the replication code, or the unseen OLS results.

The Table 1 family-member-killed row, camp column, reads 8.83 percent. At the camp household count of 680 the nearest feasible percentages are 8.82 percent (60 households) and 8.97 percent (61 households) (derived). At the camp birth count of 2,076 the nearest feasible percentages are 8.82 percent (183 births) and 8.86 percent (184 births) (derived). No integer count at either printed denominator reproduces 8.83 percent. The non-camp column of the same row (5.20 percent) is also not reproduced at the non-camp birth count of 5,474 (derived). The Table 4 pre-matched camp value of 9.28 percent is also not reproduced at 767 households or 2,378 births (derived: 9.26 and 9.39 percent at 767; 9.25 and 9.29 percent at 2,378). Because the stated denominator for this row is not printed and a missing-data subset is possible, this row is reported as a discrepancy and is not counted in the verdict.

The camp-column wealth index, land ownership, female household head, and urban percentages are not reproduced at the camp household count of 680 but are reproduced at the camp birth count of 2,076 (kernel output). The unit of analysis for these rows is therefore not stated in the text, and this is not counted.

Two further printed items were noted and not counted. In Table 3, the measles row prints the third column (non-camp IDP compared with non-displaced) as "1,23" with a comma decimal. In Table 2, the under-5 post-earthquake row prints the third column (non-camp IDP compared with non-displaced) as "0.56* 0.31 to 1.00", and the implied Wald two-sided p-value for that estimate is 0.052 (derived), at the boundary of the printed significance star.

The verdict REPRODUCED_CLEAN covers the five verified checks listed above. It does not assess the causal design, the matching procedure, or the substantive conclusions about displacement and mortality.
