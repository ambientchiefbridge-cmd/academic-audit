# Audit Report: Re-evaluating malarial retinopathy to improve its diagnostic accuracy in paediatric cerebral malaria: A retrospective study.

- Work ID: `clin-pmc12445540`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004727`
- PMCID: `PMC12445540`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text (`pmc_pmc12445540`, SHA-256 `6a0349f7facf91457d279abc01075853e355e303a1f412fcc8b876d3738ddc34`), retrieved 2027-01-01. The article is a retrospective diagnostic-accuracy analysis of autopsy cases from the Blantyre Autopsy Study (Malawi, 1996 to 2010). Of 84 children with retinal data, 65 met the WHO clinical definition of cerebral malaria during life, and 18 of those 65 had no cerebral parasite sequestration at autopsy. The article prints four tables: Table 1 (demographics by sequestration and retinopathy group), Table 2 (contingency tables for three analysis sets), Table 3 (performance metrics with 95% intervals and p values) and Table 4 (causes of death for the 18 non-sequestration cases). It also has two figures, a STARD flow chart and a management algorithm.

The cached record shows no retraction, and the precheck recorded zero retracted references, so no `prior_scrutiny` object is recorded. The supporting analyses S1 to S3, the supporting data files S1 to S6 and the supplementary table S1 are listed in the article but were not retrieved.

Values in this report are labelled as printed (copied from the JATS tables or text), derived (computed in this audit from printed values), or read from a figure image. No figure-based value was used.

## Audited Claims & Verbatim Quotes

Four groups of claims were audited. First, the Table 1 counts and percentages for male sex, fever, anaemia and the Blantyre Coma Score (BCS) categories, in four groups: CPS-/MR- (n = 27), CPS-/MR+ (n = 10), CPS+/MR- (n = 5) and CPS+/MR+ (n = 42), plus the All column (n = 84). CPS is cerebral parasite sequestration and MR is malarial retinopathy. Second, the 2 by 2 counts in Table 2 for all data (n = 84), ophthalmologist-graded (n = 60) and re-coded (n = 60). Third, the sensitivity, specificity, predictive values and likelihood ratios in Table 3 that these counts produce. Fourth, the abstract and Results figures that repeat those Table 3 values (89.4%, 73.0%, 94.3%, 76.0%, 88.0%, 80.8%, 84.6%, 91.7%, 84.4% and 90.5%).

Verbatim anchors were taken from the JATS table wraps `pmed.1004727.t001`, `t002` and `t003`. For Table 2 (all data) the anchor reads "All data ( n = 84) Malarial retinopathy Cerebral sequestration + - + 42 5 - 10 27". For the fever row the anchor reads "No. fever (%) * 71 (85.5) 18 (69.2) 8 (80) 4 (80) 41 (97.6)". The extraction prints en dashes in numeric ranges as hyphens; no range was bound in any sealed check.

## Deterministic Forensic Verification

Rows run. Table 1 has seven categorical rows across five columns, which gives 35 printed percentages. Counted after the final seal, 33 of the 35 reproduce at the printed denominator. The two that do not are in the fever row: 71 (85.5) does not fit 84 (71/84 = 84.5), and 18 (69.2) in the CPS-/MR- column does not fit 27 (18/27 = 66.7). Table 2 was run against Table 3 for three analysis sets, giving 18 printed values: sensitivity, specificity, PPV, NPV and the two likelihood ratios for each set. All 18 reproduce at printed precision. Table 4 was checked by hand: 4 of 18 is 22.2% (printed 22%), 3 of 18 is 16.7% (printed 17%) and 18 of 65 is 27.7% (printed 28%).

Sealed checks. Five contingency checks are sealed and all five reproduce. Check chk-1 covers the male and anaemia rows over five columns (10 percentages). Check chk-2 covers the four Blantyre Coma Score rows over four columns, with row totals 30, 33, 17 and 4 and column totals 27, 10, 5 and 42 (20 percentages, including the All column). Checks chk-3, chk-4 and chk-5 cover sensitivity, specificity, PPV and NPV for all data, the ophthalmologist-graded set and the re-coded set (12 percentages). Together they account for 42 printed percentages. The six likelihood-ratio values printed under the PPV and NPV labels were checked by hand and reproduce (LR+ 3.3, 3.9 and 7.9; LR- 0.1 in all three sets), and were not sealed.

Fever row, left unsealed. The fever counts in the four groups total 71 (18 + 8 + 4 + 41), which matches the printed All value. The printed percentages fit a denominator of 83 in every cell: 71/83 = 85.5% and 18/26 = 69.2%. The sub-column denominators 26, 10, 5 and 42 sum to 83. The other Table 1 rows reproduce on 84. The article prints no missing count for fever. The Methods do say that some clinical data were missing: "Where metadata was missing, we used multiple imputation by chained equations to impute missing data". Under the rule for an unanswered item whose block sums below N, this row is listed here as unsealed rather than sealed as a finding. The rounding bound is the deciding test: 71/83 = 85.54 lies inside 85.45 to 85.55, while 71/84 = 84.52 lies 0.93 points outside it. The three other fever cells reproduce on their printed n (8 of 10, 4 of 5 and 41 of 42).

Table 3 intervals, unsealed. The printed 95% limits for the twelve proportions do not reproduce under the Wilson, Agresti-Coull or Clopper-Pearson methods on the printed counts. For example, the all-data sensitivity is printed as 77.6 to 95.6; Wilson gives 77.4 to 95.4 and Clopper-Pearson gives 76.9 to 96.5. The all-data NPV is printed as 75.2 to 90.7, while Wilson gives 68.2 to 93.1. The Methods state that the metrics were computed with the testCompareR package using standard formulae but name no interval method, and no kernel mode tests a single-rate interval. Every printed point estimate lies inside its printed interval. The likelihood-ratio intervals also do not reproduce under log-scale delta intervals: the all-data LR+ is printed as 2.0 to 5.7 and the delta interval gives 1.93 to 5.67. The ophthalmologist LR+ is printed as 2.1 to 7.7 and the delta interval gives 1.95 to 7.93.

Table 3 p values, unsealed. The Methods say all p values were Holm-adjusted, so the printed p values are adjusted values and the kernel nhst check, which tests unadjusted p values, does not apply. The printed specificity p of 0.065 is reproduced by an unadjusted paired Wald test on the 25 CPS-participants (12.0 points, z = 1.85, two-sided p = 0.0648). That test is not the one the Methods name, so the value was not sealed. The unadjusted unpaired Wald test gives p of about 0.26. The remaining p values (0.34) are not reproduced by any test named in the article.

Text claims, unsealed. The Results state that specificity improved by 12% with a 95% interval of -4.5% to 26.8% (p = 0.065). The 12.0-point difference (88.0 minus 76.0) matches Table 3. The interval does not reproduce under a paired Wald interval (-0.7 to 24.7), an unpaired Wald interval (-9.0 to 33.0) or a Newcombe unpaired interval (-9.0 to 33.9), and no method is stated.

Participant flow, checked by hand. The article reports 103 autopsies, of which 84 had retinal data, and says that nineteen cases had missing data for either the index or the reference test. The Methods split the nineteen into four cases with missing reference-test data and 15 with missing index-test data. 4 + 15 = 19 and 103 - 19 = 84, which matches the N of every analysis table (Table 1 groups 27 + 10 + 5 + 42; Table 2 rows 47 + 37). The counts agree. The word "nineteen" is not printed in digits, so the flow was not sealed.

Label mismatch. In Table 3 the second "Positive predictive value" and "Negative predictive value" rows carry likelihood-ratio values (3.3, 3.9, 7.9 and 0.1). The Discussion's negative likelihood ratio of 0.1 matches. This is a labelling issue; it is not a kernel failure, and it is recorded here only.

Worst-case values, checked by hand and not sealed. Adding 9 false positives and 6 false negatives (15 cases in all, derived) to the all-data table reproduces the Results text: specificity 27/46 = 58.7%, PPV 42/61 = 68.9%, LR+ 1.9, sensitivity 42/53 = 79.2%, NPV 27/38 = 71.1% and LR- 0.4. The split of 9 and 6 is inferred from these values and is not printed in the article text.

Not audited. The supplementary analyses S1 to S3 and the supporting data files were not retrieved. The STARD flow chart (Figure 1) and the management algorithm (Figure 2) were not examined. Table 1 median (range) rows cannot be tested from counts.

Summary count. Five checks sealed (chk-1 to chk-5). Of the 35 Table 1 percentages, 30 are sealed and 3 further fever cells reproduce at printed n but are not sealed. Of the 18 Table 2 and 3 values, 12 are sealed and 6 likelihood ratios are hand-checked.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows how the re-coding changes the 2 by 2 counts for the ophthalmologist-graded set. Re-coding moves three CPS-participants from MR+ to MR- (their only retinal sign was 1 to 5 haemorrhages in a single eye). The false-positive count falls from 6 to 3, and the true-negative count rises from 19 to 22. The true-positive and false-negative counts do not change (33 and 2), so sensitivity stays at 94.3%. Specificity moves from 76.0% (19/25) to 88.0% (22/25), a 12.0-point gain. All three numbers are derived from the printed Table 2 counts.

Sensitivity of the reported values to the fever denominator: the fever row gives 85.5% on 83 and 84.5% on 84, and 69.2% on 26 and 66.7% on 27. No other printed percentage changes under either denominator. Sensitivity of the specificity test to its method: the printed p of 0.065 is reproduced by an unadjusted paired Wald test and not by the unpaired test (p about 0.26). The p values are Holm-adjusted according to the Methods, so the test choice and the family size both change the reported figure. No alternative value was sealed.

Counterfactual for the interval method. If the intervals were Wilson intervals, the all-data sensitivity would be 77.4 to 95.4 instead of 77.6 to 95.6. The printed limits differ from that Wilson interval by 0.2 percentage points at each end. No sealed check uses an interval, so this does not affect any sealed result.

## Falsification Checks & Alternative Explanations

Each sealed check states its methods quote. Checks chk-1 and chk-2 use the Table 1 footnote that defines the starred counts, which reads "*indicates the number of participants meeting specified condition (percentage)". Checks chk-3, chk-4 and chk-5 use the Methods sentence stating that sensitivity, specificity, predictive values and likelihood ratios were calculated with the testCompareR package.

Alternative explanations for the fever row were tested. (1) A denominator of 84 fits only if the printed percentages are wrong; the other Table 1 rows reproduce on 84, so this reading cannot be excluded for this row alone, and it is the reading the rounding bound rejects. (2) A denominator of 83 fits every fever cell, and it is consistent with one participant lacking a fever entry in the CPS-/MR- column. This is a plausible explanation, and the article does not exclude it. (3) A mis-transcribed count would have to alter two cells in the same row to produce both mismatches; no single transcription error does this. On these grounds the row is listed as unsealed, with both denominators stated.

The exclusions stated in the Methods were considered as a source of a different denominator. They are already removed from the 84, since 103 - 4 - 15 = 84, so they do not change any sealed check.

Alternative explanations for the specificity p value: an unadjusted paired test, an unadjusted unpaired test and a Holm-adjusted value over an unnamed family. Only the first reproduces 0.065, and the article says the value is adjusted, so the question is unresolved and no p value is sealed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the five sealed checks: the Table 1 male, anaemia and Blantyre Coma Score rows, and the sensitivity, specificity, PPV and NPV values in Table 3 for the three analysis sets. It does not assess the clinical validity of malarial retinopathy, the reference standard or the selection of the autopsy cohort, which the article itself discusses. It does not cover the supplementary analyses or the figures, none of which were retrieved or examined.

Two items stand outside the sealed checks and could change the reading of the article. The fever row fits a denominator of 83 but not 84, and the article does not print the missing count. The printed Table 3 intervals and the specificity interval use a method the article does not state, and they do not reproduce under the standard methods tested. These items are recorded above with the numbers that show them.

The verdict depends on the printed values in the JATS source, retrieved 2027-01-01. No source figure, supplement or data file was used, and no value was taken from a figure image.
