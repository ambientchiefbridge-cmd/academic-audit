# Audit Report: Endometrial Receptivity Analysis (ERA): data versus opinions

- Work ID: `appl-pmc8045472`
- Track: `applied-econ` (as scaffolded)
- DOI: `10.1093/hropen/hoab011`
- PMCID: `PMC8045472`
- Journal: Human reproduction open

## Target Work & Canonical Source Anchors

The target is a 2021 narrative review and rebuttal by the developers of the endometrial receptivity analysis (ERA), published in Human Reproduction Open. The article summarizes transcriptomic research, clinical applications and a 2020 randomized trial, and responds to published criticism. Most of its numbers are quoted from other studies and have no denominators or source tables in this article. The one numeric table is Table I, which the article reproduces with permission from Shi et al., NEJM 2018, comparing fresh and frozen embryo transfer groups (1077 frozen, 1080 fresh). The canonical source is the PMC JATS XML cached for this work. The trial registration NCT03558399 appears in the text as an ongoing study and no results from it are tabulated here.

Printed values used: the event counts and group denominators in Table I, the printed percentages, absolute differences with 95% intervals, rate ratios with 95% intervals, and P values. Derived values: rates from the counts, Wald differences and log-scale rate-ratio intervals, and uncorrected chi-square, Yates and Fisher p values. No figure was used as a numeric source.

## Audited Claims & Verbatim Quotes

The table claims audited are the printed event percentages, the absolute differences and their intervals, the rate ratios and their intervals, and the P values for nine outcomes. The table is anchored in `proof.json` by verbatim quotes obtained from `desk.py quote`, for example "7/1077 (0.6) 22/1080 (2.0) -1.4 (-2.4 to -0.4) 0.32 (0.14 to 0.74) 0.005", "20/615 (3.3)" and "1.36 (0.77 to 2.42)". The table's provenance line reads: "Reproduced with permission from Shi et al. , NEJM , 2018." No statistical test is named in the article, and that line is the only methods-type anchor available.

Text numbers in the review were examined only where their denominators are stated or derivable from the table. Several text percentages without stated denominators are listed under discrepancies below.

## Deterministic Forensic Verification

Seven checks were sealed. Each reproduced within rounding.

1. Ovarian hyperstimulation row, P value. Counts 7 of 1077 and 22 of 1080 give 0.65 and 2.04 percent, matching the printed 0.6 and 2.0. The uncorrected chi-square p is 0.0052, which rounds to the printed 0.005.
2. Gestational diabetes row, P value. Counts 18 of 586 and 24 of 615 give 3.07 and 3.90 percent, matching the printed 3.1 and 3.9. The uncorrected chi-square p is 0.4334, matching the printed 0.43.
3. Preeclampsia row, P value. The fresh-group count 20 of 615 gives 3.25 percent, matching the printed 3.3. The uncorrected chi-square p is 0.2849, matching the printed 0.28. The frozen-group percentage is excluded here (see discrepancies).
4. Preterm delivery row, P value. Counts 91 of 586 and 80 of 615 give 15.53 and 13.01 percent, matching the printed 15.5 and 13.0. The uncorrected chi-square p is 0.2114, matching the printed 0.21.
5. Ovarian hyperstimulation row, rate ratio. The rate ratio is 0.3191 with Wald log-scale interval 0.137 to 0.744, matching the printed 0.32 (0.14 to 0.74). The geometric midpoint of the printed interval is 0.3219.
6. Preeclampsia row, rate ratio. The rate ratio is 1.3643 with interval 0.770 to 2.417, matching the printed 1.36 (0.77 to 2.42). The geometric midpoint of the printed interval is 1.3651, which sits on the rounding boundary; the printed-rounding ranges overlap at 1.3592 to 1.365.
7. Preterm delivery row, rate ratio. The rate ratio is 1.1938 with interval 0.904 to 1.577, matching the printed 1.19 (0.90 to 1.58). The geometric midpoint of the printed interval is 1.1925.

All nine printed absolute-difference intervals also reproduce to one decimal place under Wald limits, and all nine printed rate ratios reproduce to two decimals. These were recomputed but are not separate checks, because their verdict would not change.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The preeclampsia frozen-group percentage is printed as 0.9. The count 26 of 586 gives 4.44 percent. The printed absolute difference of 1.1 equals 4.4 minus 3.3, and the printed rate ratio of 1.36 matches 26 of 586 over 20 of 615 (1.3643), not 0.9 over 3.3 (0.27). The count and the other cells therefore agree with 4.4, and the printed 0.9 is the only cell that does not. Because one printed cell is contradicted by its own count and by the other cells in its row, it is treated as a single-cell typographic error and is not counted. The value 0.9 equals 5 of 586 (0.85 percent), the printed figure for the gestational hypertension row, so a transposition between rows is a possible explanation; this is not asserted.

The printed differences in the gestational hypertension and preterm rows are rounded from rounded percentages. For gestational hypertension the printed difference of minus 0.2 matches the difference of the printed percentages (0.9 minus 1.1), while the exact difference is minus 0.285. For the abortion or fetal reduction row the printed minus 0.2 matches 0.5 minus 0.7, while the exact difference is minus 0.138. Both misses are below 0.2 points, so neither is counted.

## Falsification Checks & Alternative Explanations

The P values in rows 3 and 9 match a Fisher or Yates form rather than the uncorrected chi-square (uncorrected p values are 0.75 and 0.42, Fisher or Yates p values are 1.00 and 0.69). The article does not name a test, so a different test form cannot be ruled out, and the mismatch is not counted. The check sealed for row 1 uses the uncorrected chi-square, which matches the printed 0.005; the Fisher value of 0.0077 does not.

Several text percentages cannot be reproduced from the stated sizes. The review states that 25.9 percent of patients with recurrent implantation failure had a displaced implantation window in a cohort of 85. The count 22 of 85 gives 25.88 percent. The same paragraph reports that these patients were classified as 84 percent pre-receptive and 16 percent post-receptive. With 22 patients, the nearest counts are 18 of 22 (81.8 percent) and 4 of 22 (18.2 percent), so the split does not reproduce. The article does not state the denominator for the split. The split reproduces with 21 of 25 and 4 of 25, or with 16 of 19 and 3 of 19, but neither denominator is stated, so this is not counted.

The pilot in oocyte recipients reports a 60 percent clinical pregnancy rate and a 19 percent rate after routine transfer, in 17 patients. Counts of 10 of 17 (58.8 percent) and 11 of 17 (64.7 percent) do not give 60, and 3 of 17 (17.6 percent) and 4 of 17 (23.5 percent) do not give 19. The pregnancy-rate denominator is not stated, so this is not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the seven checks above, which cover one reproduced table in a review article. It does not evaluate the clinical claims, the cited trials or cohort studies, the ERA test's accuracy, the commentary on critics, or the many statistics quoted from other publications, none of which are reproduced in this article with their source data. The Shi et al. source data were not available, so the table was recomputed from its own printed counts only. The article names no statistical test for Table I; the uncorrected chi-square form was selected because it reproduces four of the printed P values, and the choice is stated as such rather than as a settled method. The discrepancies above are recorded for transparency and do not change the verdict.
