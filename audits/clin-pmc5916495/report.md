# Audit Report: Six-year positive effects of a mindfulness-based intervention on mindfulness, coping and well-being in medical and psychology students; Results from a randomized controlled trial.

- Work ID: `clin-pmc5916495`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0196053`
- PMCID: `PMC5916495`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2018 randomized controlled trial follow-up report on a seven-week abridged mindfulness-based stress programme in first- and second-year medical and psychology students at two Norwegian universities. The trial is registered as NCT00892138. The canonical source is the PMC JATS XML recorded in the bundle snapshot, with the efetch URL and SHA-256 listed there. The audit used the cached copy of that XML.

The baseline sample is 288 students, with 144 in each arm. Table 1 prints these totals, and its counts reconcile to 144 and 288 in every categorical row checked. The Results text reports 219 women, 176 medical and 112 psychology students, and 43 men in the control arm against 26 in the intervention arm. Those figures agree with Table 1 (derived male counts are 144 minus the printed women counts, 26 intervention and 43 control).

The article contains two tables. Table 1 gives baseline characteristics with chi-square and t-test p-values. Table 2 gives correlations and means and standard deviations across five time points. Figures 1 to 3 were not used, and the supplementary protocol and text were not fetched.

## Audited Claims & Verbatim Quotes

The baseline comparison statement in the Statistical analysis section says that an independent-sample t-test was used to compare the arms at baseline. That sentence is the methods quote for the Table 1 rows. It does not name the test used for categorical rows, which is discussed under the verification section below.

The completer comparison is described by the sentence "An additional T-test was used to determine if between group differences existed in the primary variables at baseline for study completers and non-completers." The Results text reports this comparison as t(285) = 2.83, p = .005. The missing-data result is reported as a chi-square with df = 228 and p = .67. The model fit statistics for the latent growth models are reported in the Results section with chi-square, df, and p values. The methods state that model fit was evaluated with X2/df, CFI, and RMSEA.

## Deterministic Forensic Verification

Five contingency checks (chk-1 to chk-5) were run on the Table 1 categorical rows. Each is a 2x2 table with the arms as columns. The printed group totals, 144 and 144, reconcile with the column sums in every check. The printed percentages were recomputed from the counts, including the overall column (for example 219 of 288 is 76.0%). Every printed percentage reproduced at its printed precision. Where a derived value fell exactly on a half unit, the printed value matched one of the two rounding variants (for example 37.5% printed as 38 and 62.5% printed as 62).

The printed p-values were compared with three candidate tests on each table. Uncorrected chi-square gave 0.0189 for women, 0.5435 for site, 0.6287 for study field, 0.1223 for relationship status, and 0.2353 for number of children. Those values do not round to the printed .03, .63, .72, .16, and .34. Yates-corrected chi-square gave 0.0272, 0.6270, 0.7169, 0.1567, and 0.3424, and Fisher's exact test gave 0.0268, 0.6271, 0.7170, 0.1565, and 0.3427. Both the Yates and Fisher values round to every printed p-value. The paper does not name the test for these rows, so the basis for the Yates-corrected reading is that it is the one scheme consistent across all five rows. The corrected scheme is not stated in the paper and is inferred from the consistency of the printed values.

Nine test statistics were recomputed (chk-6 to chk-14). One is the completer t-test, t(285) = 2.83, which gives a two-sided p of 0.00499 and matches the printed .005. One is the missing-data chi-square, 218 on 228 df, which gives 0.6715 and matches .67. Seven are the structural-equation fit chi-squares: DM 24.70 on 13 df (0.0253, printed .03), AFC 27.84 on 13 df (0.0095, printed .01), PFC 25.34 on 13 df (0.0208, printed .02), SS 49.75 on 13 df (below .001), the final model 157.28 on 106 df (0.0009, printed .001), the initial multivariate model 356.50 on 121 df (below .001), and the change between those two models, 199.22 on 15 df (below .001). The reported X2/df ratios also reproduce to two decimals (for example 356.50/121 = 2.95).

Some values were not recomputed. The Table 1 age row (23.6 and 24 years with SDs of 4.7 and 5.7) gives a t-test p near 0.5 at the printed precision, but the control mean is printed with no decimal place, so the rounding bounds are too wide for a deterministic check, and the row was not counted. The Table 2 correlations were not tested because their p-values appear only as asterisks. The latent-growth coefficients (beta values with p) have no printed standard errors, so they cannot be tested.

Every value in this section is one of three kinds. Printed values are the counts, percentages, means, test statistics, degrees of freedom, and p-values in the article text and tables. Derived values are the recomputed p-values, the Yates and Fisher alternatives, the X2/df ratios, and the complements (for example 288 minus 219 gives 69 men). No value was read off a figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two discrepancies were found in the text and were not counted. First, the Discussion describes the intervention as "8 x 1 1/2 hour booster sessions over four years", while the Results describe optional booster sessions across a six-year follow-up. This is a text inconsistency in the description of the programme and does not involve a recomputable value. Second, the booster attendance categories in the Results text (21%, 25%, 5%, and 46% declined) sum to 97%. The denominator is not printed, and the text does not identify a category for the remaining 3%, so the sum cannot be tested as a conservation check. A reconciliation of those categories to a total would require a printed denominator.

For the completer t-test, the printed df of 285 implies 287 cases in the two-group comparison, while 288 students were enrolled. One missing case in that comparison would account for that difference, but the paper does not state it. Under either df the two-sided p is 0.0050 (df 285) and 0.0050 (df 286), so the printed p is not sensitive to the one-case difference. For that reason the df mismatch is not counted as a finding.

## Falsification Checks & Alternative Explanations

The categorical p-values were tested against the three plausible schemes described above. The uncorrected chi-square does not reproduce any printed value. The Yates and Fisher schemes reproduce every printed value at the printed precision. The verdict rests on the Yates and Fisher readings, and the report does not claim the paper stated a test it did not state.

Whole-row duplication was checked before any repeated-value reasoning was applied. No two rows of Table 1 are duplicated across all columns. Table 2 contains repeated coefficient values, but those are correlations between different variable pairs and are not whole-row copies.

The structural-equation fit statistics are internally consistent with their printed X2/df ratios and p-values, which leaves no recomputation mismatch to explain. The change statistic (199.22 on 15 df) equals the difference between the two reported chi-squares (356.50 minus 157.28) and the difference in df (121 minus 106), which is consistent with a nested-model comparison.

Attendance and reported practice percentages in the Results text were checked by hand. The figures 112 of 140 (80%), 28 of 48 (58%), 35 of 138 (25%), and 21 of 58 (36%) reproduce at the printed precision. These were not counted as checks.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 baseline counts and percentages, the Table 1 p-values under the Yates and Fisher schemes, nine printed test statistics, and their p-values. It is a reproducibility verdict on the printed numbers. It is not a verdict on the trial design, randomization, blinding, attrition handling, or the validity of the outcome measures.

Not audited: Figures 1 to 3, the Table 2 correlations and their significance markers, the latent-growth coefficients without standard errors, the study flow dropout percentages (which depend on the flow diagram), the supplementary protocol and text, and the registered outcomes on ClinicalTrials.gov. The test used for the categorical Table 1 rows is not named in the paper, so the Yates reading is inferred rather than stated, and the verdict is limited to the consistency of that reading across the printed rows.

The verdict is REPRODUCED_CLEAN because fourteen substantive checks verified, which exceeds the two-check minimum. The discrepancies listed above were recorded in the report and not counted.
