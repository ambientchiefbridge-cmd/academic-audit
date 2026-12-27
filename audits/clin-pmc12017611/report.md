# Audit Report: Greater Improvements in Vaccination Outcomes Among Black Young Adults With Vaccine-Resistant Attitudes

- Work ID: `clin-pmc12017611`
- Track: `clinical-trials`
- DOI: `10.2196/67370`
- PMCID: `PMC12017611`
- Registry: NCT05490329 (cached record, not compared in this run)

## Target Work & Canonical Source Anchors

The article reports a randomized trial of a digital health intervention for COVID-19 vaccine uptake among Black young adults. The baseline analysis groups the 360 participants into three vaccine attitude profiles: Profile 2 vaccine-receptive (n = 124), Profile 1 vaccine-neutral (n = 155) and Profile 3 vaccine-resistant (n = 81). The article then examines whether intervention effects differ by profile.

The canonical source is the PMC JATS full text for PMC12017611, read from the cached copy of the work record. Table 2 reports baseline characteristics by profile with a p value for each block. The Methods state which tests were used, and the quotation below is taken from the cached full text.

## Audited Claims & Verbatim Quotes

The Methods name the tests: "Differences in continuous variables across profiles were tested using ANOVA, while differences in categorical variables were assessed with the χ 2 test of independence." The audit therefore recomputed each categorical block p value as a Pearson chi-square on the printed counts, and each continuous p value from the printed summary statistics.

The Methods also state the missing-data rule for scale scores: "if a response was missing for any scale item, the summed score was set as missing and not calculated." This rule covers scale scores only. The Table 2 categorical rows do not state how unanswered items were handled. Only three blocks (arm, sex assigned at birth and gender identity) have counts that add up to all 360 participants. For the others the audit recomputed each p value on complete cases, with unanswered items as one added category, and with unanswered items split into two added categories in every possible way.

The abstract states that political affiliation, income, social support and recent flu vaccination differ by profile at P < .05. The Table 2 block p values for those rows are .001, .01, .02 and .01, and the abstract reports the same values. The Discussion gives 21 (6.4%) as the number of participants who received a new COVID-19 vaccine; with N = 360 this is 5.8%, which is the basis for the unsealed item listed below.

## Deterministic Forensic Verification

Seven checks were sealed with the contingency kernel. Four compare a printed block p value with a Pearson chi-square computed from the printed counts (chk-1, chk-2, chk-3 and chk-9). Three compare a single printed income percentage with its printed count and column n (chk-10 to chk-12).

Results of the four p-value checks:

- chk-1, randomization arm: printed .20, recomputed 0.1593.
- chk-2, sex assigned at birth: printed .08, recomputed 0.8284.
- chk-3, gender identity: printed .70, recomputed 0.6676.
- chk-9, employment status: printed .30, recomputed 0.22989 on complete cases, 0.2842 with the two unanswered items as a category and 0.2233 with them as two categories.

Results of the three percentage checks: 41 (34%) in the $25,000 to $49,999 row of profile 2 recomputes to 33.06% (chk-10); 63 (42%) in the 24,999-and-below row of profile 1 recomputes to 40.65% (chk-11); 46 (29%) in the $25,000 to $49,999 row of profile 1 recomputes to 29.68% (chk-12). The printed values differ from the correctly rounded ones (33, 41 and 30) by one unit in the last printed digit.

Five further block p values were recomputed and not sealed, because a possible treatment of unanswered items reproduces the printed value. Each entry gives the printed p, then complete cases, one added category, and an example with two added categories: past 12-month flu vaccination .01 (0.0047, 0.0032, 0.0113); any HPV vaccination .12 (0.0454, 0.1002, 0.1192); HPV full series .20 (0.1274, 0.0990, 0.2008); income .01 (0.0244, 0.0193, 0.0124); education .20 (0.1303, 0.2408, 0.2022). The table prints percentages on the full column n (or, in the two subgroup blocks, on the ever-vaccinated n), so participants without a printed category were in the denominator, and the number of categories they were spread over is not stated.

Rows run: the nine categorical blocks of Table 2 that were extracted contain 87 count-and-percentage cells. Against column n, 72 reproduce. Twelve cells, in the flu and HPV full-series blocks, are percentages of the ever-vaccinated subgroup; these reproduce on the subgroup denominators printed in the sibling rows (97, 114 and 48 for flu; 83, 86 and 39 for HPV), so they reproduce and are not listed as discrepancies. Three income cells do not reproduce against column n and are sealed as chk-10 to chk-12. The Hispanic/Latino cell in profile 3 (2 of 81, printed 3%) also does not reproduce; it is not sealed (see the limitations). Rows sealed: 7 (4 p values and 3 percentages), all failing at the stated tolerance.

Continuous rows were checked by hand, not by kernel, and are not sealed. The social support row, printed P = .02, recomputes to a P between 0 and 0.015 across rounding of the printed means and standard deviations, so the printed value lies outside that range. The age row, printed P = .05, recomputes to a P between 0.022 and 0.079, so the printed value lies inside it. The indicator rows printed at P < .001 were consistent with the printed summaries under the same hand check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed p-value check, the counterfactual is the p value recomputed under the stated test with the printed counts. The arm, sex and gender identity blocks have no unanswered items, so no missing-data reading applies to them. The sex row is the largest miss: 0.8284 against a printed .08. A p of .08 at 2 degrees of freedom needs a chi-square of about 5.05, and the counts give 0.377. The recomputed value would print as .83, or as .8 at one decimal, so a misplaced decimal point is a possible reading.

The other three sealed p values are closer. Printed .20, .70 and .30 stand against 0.1593, 0.6676 and 0.2299 (0.2842 with unanswered items as a category). Rounding to one decimal and then writing a trailing zero would turn 0.1593 into .20, 0.6676 into .70 and 0.2842 into .30. The table prints these values at two decimals beside others such as .12 and .05 and states no rounding rule, so the printed values do not reproduce at the precision shown. None of the four rows changes a decision at 0.05.

For the three percentage checks, the counterfactual is a one-digit change in the printed count. Changing 41 to 42 gives 33.87%, which prints as 34. Changing 63 to 65 gives 41.94%, which prints as 42. Changing 46 to 45 gives 29.03%, which prints as 29. The denominators are the printed column n values, 124 and 155.

## Falsification Checks & Alternative Explanations

Each p-value row was rerun under the named test with every treatment of unanswered items described above. A row was left unsealed when any of those treatments reproduced its printed value within half a unit. The four sealed rows fail under all of them. One-decimal rounding is the most likely benign reading for chk-1, chk-3 and chk-9, and it is stated here so that those three rows are read as small reporting differences. It does not explain chk-2.

Two categorical rows reproduce only under the unanswered-as-category reading and were not sealed: the flu-ever row (complete cases 0.0226; with the unanswered items as a category 0.0543, printed .05) and the political affiliation row (complete cases 0.0159; with the unanswered items as a category 0.0014, printed .001). The paper does not state its handling of unanswered items, so these two rows are listed here as unsealed items with that reason.

For the three income percentages, the alternative explanation tested was a different denominator. The single-digit counterfactuals above are the closest fit found. A different denominator was not exhaustively tested for every cell.

## Limitations & Scope of Verdict

The verdict covers the seven sealed contingency checks in Table 2. It does not rate the latent profile method, the model selection, the intervention's effectiveness, or the study's conclusions.

Several items could not be checked by kernel. The Hispanic/Latino cell in profile 3 (2 of 81 is 2.47%, printed 3%) reproduces only for denominators of 58 to 80, which would mean unanswered ethnicity items; a person can leave that item unanswered and no printed count rules it out, so the cell is listed as unsealed. The discussion figure 21 (6.4%) reproduces only for a denominator of 326 to 330, which the paper does not state, so it is unsealed.

The supplement was not located by the automated pre-screen and was not reviewed. The trial registry record was cached but was not compared with the article. Table 1 model-fit indices and the Table 3 interaction results were not recomputed, because the kernels need standard errors or counts that the paper does not print for those rows.
