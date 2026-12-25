# Audit Report: Trends in excess mortality associated with atrial fibrillation over 45 years (Framingham Heart Study): community based cohort study.

- Work ID: `nutr-pmc7418071`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.m2724`
- PMCID: `PMC7418071`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc7418071` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7418071&retmode=xml` (SHA-256: `fd76c8afaeae6b7cf88d953750519c4b9c97d45a80e600b2aad65f645f75fefe`)

The paper is a community-based cohort analysis of newly diagnosed atrial fibrillation and all-cause mortality in the Framingham Heart Study, reported for three calendar periods (1972-85, 1986-2000 and 2001-15). Table 1 prints the participant counts for each period: 5671, 6177 and 6174 participants without atrial fibrillation at entry, and 305, 596 and 468 participants who developed atrial fibrillation. The abstract prints the same three sample sizes. The supplementary tables (S1 to S11) and supplementary figures (S1 to S9) are cited in the text but were not retrieved, so no value in them was checked. The canonical source is the JATS XML of the PMC version; the figure images were not read.

## Audited Claims & Verbatim Quotes

The audited claims are the descriptive percentages of Table 1 and the percentages in the Results text that accompany atrial fibrillation counts, together with the hazard ratios, confidence intervals, P values and restricted mean survival differences in the abstract, Results, Table 2 and Table 3.

The Table 1 row for previous myocardial infarction reads "Previous myocardial infarction (%) 4.7 (n=265) 4.7 (n=287) 3.5 (n=213)", under the header "Time period 2 (1986-2000; n=6177)" for the second period. The text reads "43 (7.8%) in period 2" for atrial fibrillation detected at a study examination, and "265 (44.4%) in period 2" for atrial fibrillation secondary to a precipitant, with the period-2 atrial fibrillation total given as "596 (9.6%) in period 2". The paper states that "For all analyses, we used multiple imputations to account for missing values for body mass index, systolic and diastolic blood pressure, smoking status, diabetes, drug treatment for hypertension," and lists further imputed variables after that point. Myocardial infarction and stroke are not in the list.

## Deterministic Forensic Verification

Seventy-eight percentage rows were run: Table 1 (all period columns, both the all-participant and atrial fibrillation halves) and the percentages in the Results text. Each printed percentage was recomputed as count divided by denominator and rounded to the printed decimal, using half-up rounding. Thirty-nine hazard-ratio intervals (36 in Tables 2 and 3, 3 in the Results text) were tested for containment and for agreement with the geometric midpoint of their bounds. Nine checks were sealed as contingency margin checks, one per failing value. These values were computed, not printed:

- Table 1, previous myocardial infarction, period 2: 287 of 6177 is 4.6463 percent, which rounds to 4.6; the printed 4.7 differs by 0.0537 points.
- Table 1, previous myocardial infarction, period 3: 213 of 6174 is 3.449951 percent, which rounds to 3.4; the printed 3.5 differs by 0.050049 points. This row lies at the half-unit boundary.
- Table 1, previous stroke or TIA, period 1: 133 of 5671 is 2.345265 percent, which rounds to 2.3; the printed 2.4 differs by 0.054735 points.
- Results text, examination-detected atrial fibrillation, period 2: 43 of 596 is 7.2148 percent; the printed 7.8 differs by 0.5852 points.
- Results text, precipitant-associated atrial fibrillation, period 2: 265 of 596 is 44.4631 percent, which rounds to 44.5; the printed 44.4 differs by 0.0631 points.
- Table 1, use of statins, period 1: 99 of 5671 is 1.7457 percent, which rounds to 1.7; the printed value is 1.8.
- Table 1, no high school degree, period 2: 867 of the 5688 participants in the four education rows is 15.2426 percent, which rounds to 15.2; the printed value is 15.3.
- Table 1, college graduate, atrial fibrillation period 1: 34 of the 287 participants in the four education rows is 11.8467 percent, which rounds to 11.8; the printed value is 11.9.
- Table 1, some college, atrial fibrillation period 2: 115 of the 559 participants in the four education rows is 20.5725 percent, which rounds to 20.6; the printed value is 30.6.

The sealed rows are 9 of the 78 percentage rows. Apart from the nine sealed rows, the rows below do not reproduce at printed precision. They were not sealed, and each is stated with its reason. All other rows reproduce on their header n or on the atrial fibrillation n.

Education rows (Table 1 all participants, and the atrial fibrillation subgroups) reproduce for most cells on the sum of their own block, because the percentages leave out participants with missing education. The three sealed education checks use the printed header n as the denominator (6177, 305 and 596), since a sum of four printed cells cannot be entered as one printed number. The result does not depend on that choice. The true denominator cannot be smaller than the block sum, because the block sum counts people whose education is known, and every larger denominator gives a lower percentage. All three printed values are above the block-sum value, so no allowed denominator reproduces them. The four printed percentages in the atrial fibrillation period 2 column sum to 110.0 with 30.6 and to 100.0 with 20.6, so the 30.6 may be a one-digit typo.

One more education cell misses on its block sum and was not sealed: high school only, period 3, printed 23.7% (1353 of 5696 is 23.7535%, which rounds to 23.8). The Table 1 footnote prints 7.7% missing education for that period, which allows 5696 to 5701 participants, and 5697 or more gives 23.7. The printed value is therefore possible.

Covariate rows for variables the paper lists as imputed (smoking, diabetes, antihypertensive treatment and statins) do not all reproduce on the header n. The Table 1 footnote prints the share of missing values in each period for all participants, for example 1.7%, 0.2% and 0.1% for smoking. After those missing values are removed, the all-participant cells reproduce, with one exception. Statin use in period 1 has 0.1% missing, which leaves 5663 to 5668 participants, and 99 of that number is still 1.7%. That cell is sealed. The footnote does not print missing values for the atrial fibrillation columns, where several cells miss on the header n (for example smoking in period 1, 59 of 305 is 19.3443% against a printed 20.1%). Those cells are inconclusive and were not sealed.

The text states a Table 2 sex comparison for period 2 with P = 0.005. The test is not named. A z test on the log hazard ratios, with standard errors taken from the printed intervals, gives P of about 0.0005 (between 0.0002 and 0.0008 across the rounding of the printed values). The same method gives P of 0.06 and 0.07 for periods 1 and 3, which match the printed values. The paper does not state the test, so the P = 0.005 value was not sealed.

The abstract states that the survival difference decreased by 31%. From the unrounded text values (-2.85 to -1.99 years) the decrease is 30.2%; from the abstract's rounded values (-2.9 to -2.0) it is 31.0%. The figure is recorded as inconclusive because no kernel mode tests a derived percentage.

Count sums were checked and reconcile: the women and men counts in each period add to the period totals (3094 + 2577 = 5671, 3474 + 2703 = 6177, 3501 + 2673 = 6174); the Table 2 death counts add to the Table 3 cause-specific totals (1053, 1357 and 922 in the three periods). These are count-only sums and are not counted as substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed check asks whether the printed percentage equals the count divided by the denominator, rounded to the printed decimal. For each sealed row the counterfactual is the integer count (or denominator) that would reproduce the printed value. Over the printed denominator these are: 288 to 293 for the period-2 myocardial infarction cell; 214 to 219 for the period-3 cell; 134 to 138 for the period-1 stroke cell; and 100 to 104 for the period-1 statin cell. For the education cells the closest reading is a printed percentage of 15.2, 11.8 and 20.6 on the block sums. For the two text percentages no integer count over 596 reproduces the printed value. The count 43 reproduces 7.8% only over a denominator of 548 to 554, and the count 265 reproduces 44.4% only over a denominator of 597. The paper does not state either alternative denominator, and the supplementary tables that would give the denominators (S3 and S4) were not retrieved.

The sensitivity of the headline claims to these nine values is not established by the paper. The Table 1 percentages are descriptive. The text does not say that they feed the Cox models or the survival analysis, so the nine sealed values are not treated as inputs to the hazard ratios. The hazard ratios and restricted mean survival differences could not be recomputed from the printed counts, so no counterfactual was computed for them.

## Falsification Checks & Alternative Explanations

For each sealed row, the benign alternatives the paper does not rule out were run. For the myocardial infarction and stroke rows, the header n is the only denominator the stated methods allow, because these variables are not among the variables the paper lists as imputed. For the period-2 myocardial infarction row, the printed value would need between 5 and 134 participants with unknown status, which the paper does not report, so under the stated methods the printed value cannot be reproduced. Half-up and half-even rounding give the same result for the period-2 and period-1 rows, which are not at a boundary. The period-3 myocardial infarction row sits 0.00005 points beyond the boundary, and a rounding convention that treats exact halves differently would not change its result.

For the two text percentages, the paper refers to supplementary tables S3 and S4 for the detection and precipitant counts, and those tables were not retrieved. The denominators that would reproduce the printed values (548 to 554 for the examination-detected count, and 597 for the precipitant count) are not stated in the text, and the text gives 596 as the period-2 atrial fibrillation total. The checks were kept as findings because the printed denominator is 596 and no benign alternative is stated in the paper. A reviewer with the supplementary tables could confirm or clear them.

Averaging over the 30 imputed datasets is not an explanation for the myocardial infarction or stroke rows, because the paper does not list those variables as imputed. For the covariate rows that the paper does impute, averaging could change a percentage but not the count printed beside it. The statin cell in period 1 would need at least 14 missing values (0.25%), and the footnote prints 0.1%. For the atrial fibrillation columns the missing share is not printed, so those rows were not sealed.

The hazard-ratio intervals contain every printed estimate. Five geometric midpoints differ from the printed estimate by up to 0.009, within the combined rounding of the estimate and its two bounds, so they were not treated as findings.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the nine sealed rounding and arithmetic checks, all in descriptive percentages. The severity tier is tier2_table_arithmetic, and the headline impact is recorded as does_not_affect_headline. The headline hazard ratios and survival differences were not recomputed, because the paper prints neither the person-time nor the event counts needed, and the supplementary material was not retrieved. The figure images were not read, so no value read from a figure is used. The verdict is provisional, and it does not judge the analysis as a whole.
