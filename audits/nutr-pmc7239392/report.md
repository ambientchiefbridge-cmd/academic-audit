# Audit Report: Sugary drink warnings: A meta-analysis of experimental studies

- Work ID: `nutr-pmc7239392`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1003120`
- PMCID: `PMC7239392`
- Journal: PLoS Medicine (2020)

## Target Work & Canonical Source Anchors

The canonical source is `pmc_pmc7239392` (`jats_xml`, PMC efetch XML), with the SHA-256 recorded in `source_snapshot.json`. The paper is a random-effects meta-analysis of experimental studies of front-of-package and point-of-sale warnings on sugary drinks. Table 3 reports the characteristics of the included studies (caption: k = 26). Table 4 reports pooled effect sizes and heterogeneity statistics for the primary analyses (caption: k = 23 studies). Tables 1 and 2 are the inclusion criteria and the outcome definitions; they contain no printed statistics and were not used for any check. The supplementary files (23 supplements per precheck, for example the S6 Table and S7 Fig entries cited in the text) were not examined.

## Audited Claims & Verbatim Quotes

Two groups of printed values were audited. The first group is the heterogeneity Q statistics printed in Table 4 with their p-values. A subgroup statistic in the Results text (Qb = 4.04, p = 0.044) was recomputed by hand and reproduces, but it was not sealed as a check, because the sealing kernel requires a printed cell for the degrees of freedom and the quoted sentence does not print the number of moderator levels. The second group is the study-count blocks in Table 3, whose printed percentages and counts are reconciled against the stated total of k = 26 studies. Every quote used as a source locator in `proof.json` was extracted with `desk.py quote` from the cached JATS XML. The methods sentence used for the falsification field reads: "We combined the d ’s with Hedges’s corrections from individual studies using random effects meta-analysis." The Table 4 row used for the Calories check reads: "Calories purchased from beverages 2,338 3 -0.16 (-0.24, -0.07) 1.23 0.540 0.01."

## Deterministic Forensic Verification

Rows run: 14 kernel checks. Rows sealed: 14 in `proof.json`, with the seal and verify steps recorded in the reply.

Seven checks recompute a printed p-value from a printed Q statistic using the chi-square distribution (`nhst`, `test_type` chi2). The degrees of freedom are set to k minus 1 for each Table 4 row, which is the standard random-effects Q df. The printed p-values match this df in every row tested, and do not match df = k in any of them (for example, Purchases: df = 3 gives p = 0.2308, df = 4 gives p = 0.3669, printed 0.231). Recomputed values with bounds from the half-unit rounding of Q (derived, not printed):

- Purchases of sugary drinks (primary outcome): Q = 4.30, df = 3, printed p = 0.231, recomputed p = 0.2308 (bounds 0.2304 to 0.2313). Reproduced.
- Calories purchased from beverages: Q = 1.23, df = 2, printed p = 0.540 (checked at two decimals, printed as 0.54), recomputed p = 0.5406 (bounds 0.5393 to 0.5420). Reproduced.
- Noticed nutrition or trial labels: Q = 6.36, df = 1, printed p = 0.012, recomputed p = 0.0117 (bounds 0.0116 to 0.0117). Reproduced.
- Healthfulness perceptions: Q = 8.15, df = 8, printed p = 0.419, recomputed p = 0.4190 (bounds 0.4185 to 0.4194). Reproduced.
- Positive outcome expectancies: Q = 3.93, df = 1, printed p = 0.047, recomputed p = 0.0474 (bounds 0.0473 to 0.0476). Reproduced.
- Hypothetical purchases of sugary drinks: Q = 14.70, df = 5, printed p = 0.012, recomputed p = 0.0117 (bounds 0.0117 to 0.0118). Reproduced.
- Hypothetical coupon selection, non-sugary drinks: Q = 9.57, df = 1, printed p = 0.002, recomputed p = 0.0020. Reproduced.
- Subgroup Qb in the Results text (health versus nutrient warnings, two levels, df = 1 assumed): Qb = 4.04, printed p = 0.044, recomputed p = 0.0444 (bounds 0.0443 to 0.0446). Reproduced by hand; not sealed as a check (see Audited Claims).

Seven checks reconcile the Table 3 study counts with the stated total of 26 studies (`claim_consistency`, mode flow, partition true). The sealing kernel accepts only a fixed list of flow units, which does not include studies, so the study counts were entered with unit "observations". This is a labelling choice required by the kernel and does not change the arithmetic. Each printed percentage was also recomputed by hand as count divided by 26 (derived): Year published, 5 + 21 = 26 (printed 19% and 81%; recomputed 19.2% and 80.8%); Region, 12 + 9 + 4 + 1 = 26 (printed 46, 35, 15, 4; recomputed 46.2, 34.6, 15.4, 3.8); Setting, 18 + 2 + 2 + 3 + 1 + 0 = 26 (printed 69, 8, 8, 12, 4, 0; recomputed 69.2, 7.7, 7.7, 11.5, 3.8, 0); Exposure medium, 18 + 5 + 2 + 1 = 26 (printed 69, 19, 8, 4; recomputed 69.2, 19.2, 7.7, 3.8); Randomization, 19 + 7 = 26 (printed 73 and 27; recomputed 73.1 and 26.9); Consumption status, 4 + 9 + 13 = 26 (printed 15, 35, 50; recomputed 15.4, 34.6, 50.0); Number of exposure sessions, 26 + 0 = 26 (printed 100 and 0).

Sibling blocks of Table 3 were run as well, per the sibling rule. Warning topic (62, 50, 8 percent), Warning type (77, 31, 4 percent) and Comparators (77, 31, 12 percent) were not counted as partitions, because the table footnote states that these categories sum to more than 100 percent. The age-range rows use different denominators (7 of 22 studies that reported children; 24 of 26 for adults) and were not counted. The mean-age row (k = 14) and the gender row (mean proportions 0.58 and 0.42) are not counts and were not counted. Among the partition blocks that were counted, none failed.

Discrepancies seen but not counted as checks, because no kernel check type covers them or the brief excludes them:

- Heterogeneity I-squared in Table 4. The printed I-squared does not reproduce from the printed Q and df = k minus 1 for several rows. Printed versus recomputed: Purchases 16.61 versus 30.23; Calories 0.01 versus 0.00; Negative emotional reactions 97.39 versus 97.82; Thinking about health effects 93.69 versus 92.78; Healthfulness perceptions 1.68 versus 1.84; Positive product attitudes 99.74 versus 97.76; Perceived disease likelihood 83.02 versus 87.33; Added sugar 95.37 versus 94.81; Purchase or consumption intentions 89.36 versus 82.86; Hypothetical purchases 78.69 versus 65.99; Hypothetical coupon selection (sugary) 0.04 versus 0.00. Rows that do reproduce include Noticed labels (84.29 versus 84.28), Positive outcome expectancies (74.55 versus 74.55), Policy support (92.79 versus 92.78) and Hypothetical coupon selection (non-sugary) (89.55 versus 89.55). The paper does not state how I-squared was computed, so the difference may reflect a different basis, but this cannot be determined from the text.
- Total expenditure on beverages: Q = 0.46, df = 1, printed p = 0.495. The recomputed p at Q = 0.46 is 0.4976. The printed p is reproduced only if the unrounded Q lies between about 0.4645 and 0.4650, which is the upper edge of the rounding band for Q. Consistent at the edge; not counted.
- Grams of sugar purchased and Hypothetical coupon selection (sugary): Q printed as 0.00, with p-values of 0.949 and 0.972. Solving for the chi-square Q that gives each printed p (df = 1) yields Q of about 0.004 for p = 0.949 and about 0.001 for p = 0.972, both inside the printed rounding of 0.00. Those Q values carry no testable information at this precision. Not counted.
- Text Qb values: the Qb = 0.54 with printed p = 0.463 gives a recomputed p of 0.4624 (bounds 0.4604 to 0.4645), and Qb = 0.10 with printed p = 0.755 gives a recomputed p of 0.7518 (bounds 0.7459 to 0.7579). Both are consistent with rounding. Not counted.
- Pooled effect in the text: d = -0.17 with 95 percent CI -0.30 to -0.04 and p = 0.012. The z value derived from the CI width is 2.56, giving a derived p of 0.0104. Rounding bounds on d and the CI endpoints give a derived p between about 0.006 and 0.017, which contains 0.012. Not counted, because the standard error is derived from the CI and not printed.
- The seven rows printed with p < 0.001 (Negative emotional reactions, Thinking about health effects, Positive product attitudes, Perceived disease likelihood, Added sugar, Policy support, and Purchase or consumption intentions) were recomputed as p below 0.001 (for example Policy support, Q = 13.86, df = 1, p = 0.0002). They were not sealed as checks, because a bound-only check tests little.

Rows run: 14 kernel checks. Rows sealed: 14. Rows near a threshold: the Calories row (the printed 0.540 is inside the Q bounds only at this precision), the Total expenditure row (not sealed; edge of the Q rounding band), and the Qb row (not sealed; recomputed p = 0.0444 against a printed 0.044, inside the rounding bounds).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the path from the printed Q statistic and degrees of freedom to the recomputed p-value, and the path from the printed count blocks to the stated total. The sensitivity analysis is limited to rounding. For each Q statistic, the printed value carries a half-unit rounding of 0.005. Moving Q across that interval changes the recomputed p by at most 0.003 in the rows listed above, the largest change being in the Calories row (p from 0.5393 to 0.5420), and by less than 0.0001 in the Noticed, Hypothetical purchases and Coupon non-sugary rows. The printed p-values are therefore fixed by the Q values to the precision printed, and no counterfactual Q value outside the rounding interval would be needed to reproduce them.

For the I-squared discrepancies, the counterfactual value of Q that would reproduce a printed I-squared at df = k minus 1 can be computed as Q = df divided by (1 minus I-squared divided by 100). For the Purchases row, the printed I-squared of 16.61 implies Q = 3.00 divided by 0.8339, which is about 3.60, not the printed 4.30. This implied value is derived and is not asserted as the correct value; the printed Q and p-value agree with each other, and the printed I-squared is the value that disagrees.

## Falsification Checks & Alternative Explanations

The main alternative explanation for each Q-test check is a different degrees-of-freedom convention. This was tested directly. Using df = k for the same rows gives p-values that do not match the printed values (Purchases 0.3669, Noticed 0.0416, Healthfulness 0.5191, Positive outcome expectancies 0.1402, Hypothetical purchases 0.0227, Coupon non-sugary 0.0084). The df = k minus 1 convention reproduces every row tested, so the Q-test checks do not depend on an unstated correction.

The flow checks were tested against the alternative that the Table 3 categories are not mutually exclusive. The printed counts sum exactly to 26 in each partition block, and the category percentages reproduce from those counts. The blocks flagged by the table footnote (warning topic, warning type, comparators) are the only ones that do not sum to 26, and they were excluded for that reason.

The I-squared discrepancies have not been explained by any alternative in this audit. Possible explanations include a different Q basis, a different study count for the heterogeneity calculation, or a transcription error in the table. None of these can be tested from the main text, and the supplementary tables (the S6 and S7 Figure and Table entries) were not examined.

## Limitations & Scope of Verdict

The verdict covers the printed values in Tables 3 and 4 and the Results-text statistics quoted above. It does not recompute the pooled effect sizes, their confidence intervals, or the random-effects weights, because study-level effect sizes and sample sizes are not printed in the main text. The supplementary materials (23 files referenced by the precheck) were not examined and are outside the scope of this verdict. The I-squared discrepancies are reported above but are not counted as checks, because no kernel check type recomputes heterogeneity I-squared. The verdict is REPRODUCED_CLEAN on the 14 sealed checks; it does not address whether the pooled effects are correct, and it does not assess the study selection, risk of bias, or the conclusions drawn from the pooled estimates.
