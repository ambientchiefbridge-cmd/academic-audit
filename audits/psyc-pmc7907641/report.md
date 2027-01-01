# Audit Report: A Virtual, Randomized, Control Trial of a Digital Therapeutic for Speech, Language, and Cognitive Intervention in Post-stroke Persons With Aphasia.

- Work ID: `psyc-pmc7907641`
- Track: `psych-behavior`
- DOI: `10.3389/fneur.2021.626780`
- PMCID: `PMC7907641`
- Journal: Frontiers in neurology

## Target Work & Canonical Source Anchors

The audited article reports a Phase II randomized decentralized trial in which adults with post-stroke aphasia received either a tablet-based home therapy program (experimental, CT-R) or paper workbooks (control) for ten weeks. Thirty-six people were enrolled and 32 completed the study (17 experimental, 15 control). The primary outcome is the change in the Western Aphasia Battery-Revised Aphasia Quotient (WAB-AQ). Secondary outcomes are the WAB Language and Cortical Quotients, the Brief Test of Adult Cognition by Telephone (BTACT) and the Stroke and Aphasia Quality of Life Scale-39 (SAQOL-39).

Canonical sources used in this bundle are the PMC JATS XML for the article (`pmc_pmc7907641`, SHA-256 recorded in `source_snapshot.json`) and the ClinicalTrials.gov record NCT04488029 (`ctgov_nct04488029`). The article's Supplementary Table 1 (individual anonymised participant data) was not retrieved. Figures were not read; every value below comes from the XML text and tables.

## Audited Claims & Verbatim Quotes

The abstract states: "average age 59.8 years" for the experimental group, and "time post-stroke: 36.1 months" for the control group. Table 1 prints "58.9 (10) 64.2 (9.9)" for age and "53.0 (56) 38.1 (32)" for time post-stroke, with experimental values first and control values second. Both pairs describe the same groups, the same 32 completers and the same baseline time point, so each pair is a matched comparison.

The Discussion states that the workbook group's SAQOL-39 changes are "-0.05 to -0.36 (SAQOL_communication, SAQOL_psychosocial, respectively)". Table 2 prints the control-group pre and post means as "2.59 (0.82) 2.74 (0.86)" for communication and "3.75 (0.54) 3.64 (1.05)" for psychosocial. The changes derived from those printed means are +0.15 and -0.11.

The primary result is stated in the abstract, Results and Table 4 as a WAB-AQ interaction of 6.43 points with covariates (p < 0.01). The Discussion states that the WAB-CQ interaction is "by 4.97 points higher than the control at follow-up". The Results and Table 4 give 4.01 for the WAB-CQ interaction, controlling for other factors. The Discussion gives no adjustment for its 4.97 value.

The Methods describe the repeated-measures analyses as follows: "As follow-up analyses, RANOVAS were performed to further examine treatment-related effects in the two groups." Table 4 prints the repeated-measures F statistics with their error df, for example "Group* Time 0.239 (27) 0.62".

## Deterministic Forensic Verification

Four claim-consistency checks were run and sealed, and all four are discrepancies. Each check compares two printed values that describe the same endpoint, arm, time, population, adjustment, scale and unit, and the tolerance is the sum of the half-units of the two printed decimals.

1. Experimental mean age: 59.8 (abstract) against 58.9 (Table 1). Gap 0.9 years against a tolerance of 0.1. The Results mean of 61 years is consistent with 58.9 and 64.2 (weighted mean 61.4) and not with 59.8 (weighted mean 62.0).
2. Control time since stroke: 36.1 months (abstract Methods) against 38.1 months (Table 1). Gap 2.0 months against a tolerance of 0.1. The overall Results mean of 46 months matches the weighted mean of Table 1 (46.0), whereas 36.1 would give 44.9.
3. Workbook SAQOL-39 communication change: -0.05 (Discussion) against +0.15 derived from the printed Table 2 means. Gap 0.20 points against a tolerance of 0.01.
4. Workbook SAQOL-39 psychosocial change: -0.36 (Discussion) against -0.11 derived from the printed Table 2 means. Gap 0.25 points against a tolerance of 0.01.

Table 4 repeated-measures F-tests were run in full. Thirty rows print an error df (27 or 26). Each F statistic with df (1, printed df) was recomputed over the rounding bounds of the printed F. Twenty rows reproduce the printed p value. Ten do not, and those are listed with their recomputed intervals: BTACT Verbal Fluency Group*Time, F 0.239, interval 0.6285 to 0.6292, printed 0.62; BTACT Digit Span Group, F 2.48, interval 0.1266 to 0.1273, printed 0.12; BTACT Number Series Time and Group*Time, F 1.07, interval 0.3090 to 0.3112, printed 0.30 in both rows; BTACT Backward Counting Group, F 0.652, interval 0.4263 to 0.4266, printed 0.42; BTACT Delayed Recall Group*Time, F 0.476, interval 0.4959 to 0.4964, printed 0.49; SAQOL-39 Communication Time, F 4.33, interval 0.0469 to 0.0472, printed 0.04; SAQOL-39 Physical Group*Time, F 0.46, interval 0.5011 to 0.5057, printed 0.52; SAQOL-39 Energy Group, F 1.00, interval 0.3250 to 0.3274, printed 0.32; SAQOL-39 Energy Group*Time, F 0.35, interval 0.5563 to 0.5618, printed 0.06.

None of these ten F-tests was sealed. Each needs a numerator df of 1, which follows from the two-group, two-time design but is not printed as a number, and the kernel requires a bound token for every df. They are therefore reported as inconclusive rather than as sealed checks. The printed error df of 27 is also 3 below 30, the value expected from 32 completers in two groups (32 minus 2). The Results state that all participants completed all parts of the study, and no exclusion count is printed for these analyses.

Counts: Table 4 F rows run 30; reproduced 20; not reproduced 10; sealed 0. Claim-consistency checks run 4; sealed 4. Weighted-mean checks on the overall age, time since stroke and education values (61, 46 and 15 in the Results) were run and are within tolerance. Table 1 count sums (sex and handedness against group sizes 17 and 15) reconcile but are count-only. GRIM was run on the BTACT and WAB means and is inconclusive (see below).

Sealed checks are listed in `proof.json` as: `chk-age-exp-abstract-vs-table1`, `chk-ctl-time-poststroke-abstract-vs-table1`, `chk-saqol-comm-control-change-text-vs-table2`, `chk-saqol-psych-control-change-text-vs-table2`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the two text-to-table claims, the counterfactual is the value that the table prints: a mean age of 58.9 and a control time since stroke of 38.1 months. Those values reproduce the overall Results means (61 years, 46 months), so the abstract values are the ones that do not reproduce. For the SAQOL-39 claims, the counterfactual is the change implied by the printed Table 2 means, +0.15 for communication and -0.11 for psychosocial. Neither text value reproduces under any rounding of the printed means.

For the ten Table 4 F-tests, the printed p values would match the recomputed values only under a different error df or a different rounding rule. The printed p values reproduce at other error df only in some rows: the Digit Span Group row at error df of 32 or more, the Number Series rows at 49 or more, the Backward Counting Group row at 34 or more, the Delayed Recall Group*Time row at 32 or more, the SAQOL-39 Communication Time row at 34 or more, and the SAQOL-39 Energy Group row at 28 or more. The Physical Group*Time row reproduces only at error df of 6 to 10. The Verbal Fluency Group*Time and SAQOL-39 Energy Group*Time rows reproduce at no error df from 1 to 199. Six of the ten printed values equal the central recomputed value truncated rather than rounded to two decimals (Verbal Fluency Group*Time, Digit Span Group, Backward Counting Group, Delayed Recall Group*Time, SAQOL-39 Communication Time and SAQOL-39 Energy Group). The two Number Series rows print 0.30 where the central value is 0.3101, and the Physical and Energy Group*Time rows fit neither convention.

The WAB-CQ discrepancy (4.97 in the Discussion, 4.01 in the Results and Table 4) was not sealed because the Discussion does not state its adjustment. The unadjusted difference of the printed Table 2 changes is 3.91 (4.69 minus 0.78), which matches neither value. The primary WAB-AQ interaction of 6.43 could not be recomputed because no standard error is printed.

## Falsification Checks & Alternative Explanations

The text-to-table discrepancies could be rounding, a different population or a different adjustment. Rounding is excluded by the size of each gap (0.9, 2.0, 0.20 and 0.25 units, against tolerances of 0.1, 0.1, 0.01 and 0.01). A different population is excluded because each pair is explicitly the same group of completers. A different adjustment is not stated in the abstract, and the Table 1 values are descriptive, so the matched context holds. For the SAQOL-39 pairs, the same Discussion sentence gives experimental-group changes of 0.24 (mean score) and 0.60 (energy), and both equal the Table 2 post minus pre differences (3.77 minus 3.53 and 3.48 minus 2.88). The sentence therefore reports the Table 2 quantity, and only the two workbook values depart from it.

The Table 4 discrepancies could be a different error df, a truncation convention or a correction for multiple tests. The paper prints df 27 and states no correction, so the stated df governs. Truncation explains six of the ten rows, but the paper does not state a truncation rule, so it is noted here and not used to clear any row. No multiple-testing correction is printed for any row. The Greenhouse-Geisser and Huynh-Feldt corrections do not apply because the numerator df is 1 for every two-level factor.

The BTACT and WAB means were tested for integer granularity at n = 17 and n = 15. Seven of the nine experimental-group means tested fail at integer item scores; for example, the Immediate Recall pre-treatment mean 2.21 is not a multiple of 1/17 at two decimals. The paper does not state the BTACT scoring, so half-point or averaged scoring cannot be excluded, and no single n from 10 to 20 reproduces all experimental-group means (n = 14 fits 10 of 12). These means are therefore inconclusive and not sealed. The correlations in the Results (r = -0.45, -0.07 and -0.09) give two-sided p values of 0.0098, 0.70 and 0.62 at n = 32, which is consistent with the text; the correlation sample size is not printed, so they are also inconclusive.

## Limitations & Scope of Verdict

The verdict rests on four sealed claim-consistency discrepancies. It does not assess the trial's efficacy, the mixed-model results or the primary WAB-AQ estimate, because Table 4 prints no standard errors for its coefficients. The Table 4 coefficient p values (for example, "Intervention group* post-treatment | 6.43 | <0.01") are not testable on their own.

The WAB-CQ intervention-group coefficient row prints its p value as "0.0.41" in the source; this malformed value was not tested. Individual participant data (Supplementary Table 1) were not retrieved, so no row-level recomputation was possible. Figures, including the CONSORT diagram and the aphasia-subtype charts, were not read. The cached ClinicalTrials.gov record was compared by hand, not by the registry tool: its primary outcome (WAB-AQ at baseline and at 10 to 12 weeks) and its actual enrolment of 36 agree with the article. The verdict covers only the printed text and tables listed above, and it makes no claim about the trial's design quality or its conclusions.
