# Audit Report: Proof of Concept of a Gamified DEvelopmental Assessment on an E-Platform (DEEP) Tool to Measure Cognitive Development in Rural Indian Preschool Children

- Work ID: `educ-pmc7299081`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2020.01202`
- PMCID: `PMC7299081`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc7299081` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7299081&retmode=xml` (SHA-256: `053b5e533a40a8d10ee7446beb2fa816bc2a46b52eec5a18b5a8ead91d47a931`)
- `ctgov_nct02059863` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02059863` (SHA-256: `7d21729f15ae6051933143b312d9e8a8eb1da65036670934d8c039f3b9354dd6`)

The paper reports a cross-sectional proof-of-concept study of 200 children aged 34 to 40 months, drawn from a cohort in Rewari district, Haryana, India. Each child played the DEEP tablet games and completed the cognitive subscale of the Bayley Scale of Infant and Toddler Development, 3rd Edition (BSID-III). A supervised machine learning ensemble was trained on 140 children and tested on 60, and the predicted DEEP score was compared with the BSID-III cognitive score. Table 1 gives participant profiles, Table 2 gives feature counts (262 tablet features, 709 derived, 971 in total, 522 used for modelling and 31 in the final model), Table 3 lists the 31 selected features, and Table 4 gives model metrics for the training set (N = 137) and the test set (N = 58). The ClinicalTrials.gov record cached for this audit was not used in any check, because the paper makes no registry-based claim. The supplementary material (Figures S1 to S6 and Supplementary Tables S1 to S7) was not retrieved. The paper states that the datasets are available on request; they were not retrieved.

## Audited Claims & Verbatim Quotes

The checks quote printed text and tables from the cached full-text JATS XML. The sealed checks are these.

- chk-01: Table 1, stunting, training set, 31.65% with N = 140.
- chk-02: Results, "contributing 26 of 31 (83.8%) features".
- chk-03: Results, "12 of 31 (32.4%) features represented all nine games".
- chk-04: Results, "among the high scorers ( N = 21), 17 (80.9%) were unable to attempt all levels".
- chk-05: Discussion, "the sensitivity of the test set was 0.692 and specificity was 0.667", set against the Results sentence "For the test set, the corresponding values were 0.69 and 0.70" and against Table 4, which prints 0.697 for test-set specificity.
- chk-06: Table 1, underweight, training set, 28.57% with N = 140.
- chk-07: Table 4, accuracy, training set, 83.21% with N = 137.
- chk-08: Table 4, accuracy, test set, 70.69% with N = 58.
- chk-09: Results, "only 3 (7.1%) played < 10 levels" among N = 42.

## Deterministic Forensic Verification

Nine kernel checks were run and all nine were sealed: five failures (chk-01 to chk-05) and four passing checks (chk-06 to chk-09). The bundle verdict is FINDING_CONFIRMED. Each failing check is listed below with its tier.

Failures:

- chk-01 (`grim`, n = 140, 31.65%). At n = 140 the attainable proportions are k/140. The nearest are 44/140 = 0.3143 (31.43%) and 45/140 = 0.3214 (32.14%), and neither rounds to 31.65% at two decimals. The printed value is reproduced only by 44/139 = 31.655%, which needs a training denominator of 139. That denominator fails on the underweight row of the same table, where 40/139 = 28.78% does not match the printed 28.57%, and it does not fit the printed training p-value of 0.84 under the chi-square test. Tier 2 (table arithmetic).
- chk-02 (`grim`, n = 31, 83.8%). 26/31 = 83.871%, which rounds to 83.9%. The printed 83.8% is 0.071 points below the exact value, outside the half-unit of 0.05. Tier 3 (minor rounding).
- chk-03 (`grim`, n = 31, 32.4%). 12/31 = 38.710%. The printed 32.4% is 6.3 points below the exact value. The count 12 agrees with a tally of Table 3: the three rows labelled across games (rows 5 to 7) and the nine rows whose game column includes across games (rows 16, 18, 20, 22, 23, 27, 28, 30 and 31). The discrepancy lies in the printed percentage. Tier 2 (table arithmetic).
- chk-04 (`grim`, n = 21, 80.9%). 17/21 = 80.952%, which rounds to 81.0%. The printed 80.9% is 0.052 points below the exact value, just outside the half-unit of 0.05. Tier 3 (minor rounding).
- chk-05 (`claim_consistency`, matched, test-set specificity). The Discussion gives 0.667 and the Results give 0.70 for test-set specificity at the same cut-off of 67.62 and the same test set. Table 4 gives 0.697, which agrees with the Results. The gap between the Discussion and the Results is 0.033, against a tolerance of 0.0055 (two half-units). The Discussion value differs from the Table 4 value by 0.030, which is the same as a single changed digit (9 to 6 in the second decimal place). Tier 2 (table arithmetic).

Passing checks (sealed as REPRODUCED_CLEAN):

- chk-06 (`grim`, n = 140, 28.57%). 40/140 = 28.571%, which reproduces.
- chk-07 (`grim`, n = 137, 83.21%). 114/137 = 83.212%, which reproduces. No other whole count gives this value.
- chk-08 (`grim`, n = 58, 70.69%). 41/58 = 70.690%, which reproduces. No other whole count gives this value.
- chk-09 (`grim`, n = 42, 7.1%). 3/42 = 7.143%, which rounds to 7.1%.

Count rows checked by hand and not sealed. Table 2 row totals reproduce: the tablet features sum to 262, the derived features to 709 and the totals to 971. The feature-set column sums to 412, and 412 + 83 + 1 + 26 = 522. The selected column sums to 31 (1 + 3 + 4 + 22 + 1). Table 3 lists 31 features, of which 26 include the matching-shapes or jigsaw game, which agrees with the printed 26. The training and test counts (140 and 60) sum to 200, and the text's 195 predictions equal 137 + 58. Count-only sums are not substantive checks, so they are recorded here and not sealed.

Rows checked by hand and not sealed, with the reason for each:

- Table 1, mean age (p = 0.06, Student t). The printed means (37.25 and 37.47) and SDs (0.86 and 0.68) with n = 140 and 60 give a pooled Student t of 1.759 on 198 degrees of freedom, and a two-sided p of 0.080. Over the rounding ranges of the four printed inputs, the Student p lies between 0.066 and 0.097, so no rounding reproduces 0.06. The footnote names Student's t-test, so the Welch form (p = 0.056, which would reproduce 0.06) is not applied. The statistic is derived rather than printed, so the kernel has no printed value to bind, and the row is listed here and not sealed.
- Table 1, percentage p-values for sex (0.98) and preschool enrolment (0.06). The counts behind the percentages are derived from the printed percentages and column totals, not printed. Pearson chi-square gives p = 0.9754 for sex and p = 0.0646 for enrolment, which round to the printed values. Not sealed, because the counts cannot be bound.
- Table 1, continuous rows (height, weight, head circumference, BSID-III composite scores). Each printed interval is symmetric about its mean, and its half-width divided by 1.96 gives an SD between 1.4 and 13 units. That is the pattern of a mean plus or minus 1.96 SD, not an interval of the mean: the standard error of the height mean would be about 0.31 cm, not 3.65 cm. The SDs are therefore inferred. From the inferred SDs, the Student p-values are 0.673 (height, printed 0.67), 0.651 (weight, printed 0.67), 0.911 (head circumference, printed 0.91), 0.843 (BSID-III cognitive, printed 0.84), 0.158 (motor, printed 0.15) and 0.453 (language, printed 0.46). The motor value would round to 0.16 under these inferred SDs. Because the SDs are inferred, none of these rows is sealed.
- Table 1, training stunting row: the row is sealed as chk-01. The test-set stunting value (18 of 60 = 30.00%) reproduces.
- Table 4, Pearson correlations and their intervals. The printed r = 0.67 with intervals 0.57 to 0.76 (training) and 0.49 to 0.79 (test). A Fisher-z interval gives 0.566 to 0.753 for n = 137 and 0.498 to 0.791 for n = 58. The paper does not state the interval method, so the difference cannot be attributed to a stated method and is not sealed.
- Table 4, ICC(2,1). The printed 0.604 (0.49 to 0.70) for the training set and 0.66 (0.49 to 0.79) for the test set agree with the text's statement that ICC(2,1) is at least 0.60. The intervals are not recomputed because the method is not stated.
- Table 4, ROC metrics. Sensitivity, specificity and AUC cannot be tested, because the class counts are not printed.
- Table 4, error metrics. The printed RMSE follows from the printed bias and SD: sqrt(0.05^2 + 3.72^2 x 136/137) = 3.707 (printed 3.71), and sqrt(0.13^2 + 3.65^2 x 57/58) = 3.621 (printed 3.62). The printed mean absolute errors and SDs are consistent with these RMSE values within rounding. These are hand computations, and no kernel mode tests them.
- Cut-off score. The Results and Discussion give a cut-off of 67.62, which they describe as maximising sensitivity plus specificity in the training set. The Table 4 footnote gives 67.19, which it describes as optimising accuracy. The two statements name different criteria, so they are not the same quantity, and the difference is not sealed.
- Fine-motor correlation (r = -0.25, interval -0.37 to -0.11). A Fisher-z interval gives -0.38 to -0.11 at n = 180, -0.38 to -0.11 at n = 195 and -0.38 to -0.12 at n = 200. The analysis n is not printed and the interval method is not stated, so the row is not sealed.
- Text percentages. "57% (N = 113)": 113/200 = 56.5%, rounded half-up to 57%, at the half-unit boundary. "43.5%" (87/200), "95.5%" (191/200) and "4.5%" (9/200) reconcile exactly. The 56.5% case is recorded here as a rounding boundary.

Summary of the verdict on the sealed rows. The nine sealed checks cover the stunting, feature-count, floor-and-ceiling and specificity values, and the accuracy and underweight values reproduce. The failures involve one changed digit in the Discussion, two percentages that do not match their printed counts, one percentage that no count out of 140 reproduces, and minor rounding in two others.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed text and tables to the nine sealed checks. The counterfactual value for each failing percentage is the value that the printed count implies, computed from the printed count and denominator: 83.871% for chk-02, 38.710% for chk-03 and 80.952% for chk-04. For chk-01, the value implied by the training denominator of 140 is 31.429% (44/140) or 32.143% (45/140), and the printed 31.65% is reproduced only at n = 139.

For chk-05, the value that would be consistent with Table 4 and the Results is 0.697 (Table 4) or 0.70 (Results). The Discussion value would need to be 0.697 or 0.70 for consistency, and the printed value differs from the consistent value by 0.030 to 0.033.

For the Table 1 mean-age p-value that was not sealed, the counterfactual under the Student test is a p between 0.066 and 0.097, and the counterfactual under Welch's test is 0.056.

## Falsification Checks & Alternative Explanations

- For chk-01, the smaller denominator 139 was tested against the other counts of the same table. The underweight row (40/139 = 28.78%) does not reproduce at 139, so 139 is not accepted as the explanation for the printed 31.65%. A single missing height would affect stunting only, but the paper reports no missing height, and the printed p of 0.84 for this row is reproduced by 44/140 against 18/60 (0.841) and not by 44/139 (0.817).
- For chk-02, chk-03 and chk-04, no alternative denominator within the printed N gives the printed percentage within half a unit. The printed denominators in the text (31, 31 and 21) agree with the printed counts.
- For chk-05, the two sentences were compared for the same quantity (test-set specificity), the same cut-off (67.62) and the same population (test set, N = 58). The Table 4 footnote gives a different cut-off (67.19) for the accuracy row, and the paper does not say which cut-off produced the Table 4 specificity. The Results value of 0.70 and the Table 4 value of 0.697 agree with each other, so the Discussion value is the only one that differs.
- For the Table 4 cut-off difference, the paper names two different criteria, so the difference is not a kernel failure.
- For the Table 1 continuous rows, the SDs are inferred from the printed interval half-widths, and the paper does not state that inference. Those rows are reported above and not sealed.

Cutting off the extra digits instead of rounding would give the printed 83.8% and 80.9% for chk-02 and chk-04, but the paper states no such convention and it does not explain 32.4%. No benign explanation was identified for the one-digit change in the Discussion. The rounding differences in chk-02 and chk-04 are small enough that they would not change any conclusion the paper draws from those figures.

## Limitations & Scope of Verdict

The verdict covers the printed text, Tables 1 to 4 and the table footnotes in the cached full-text XML. The supplementary material, including Supplementary Tables S1 to S7 and Figures S1 to S6, was not retrieved. Some hand-checked rows depend on it, for example the feature definitions, the prediction-error plots and the case-level data. The paper states that the datasets are available on request; they were not retrieved, so the machine learning pipeline was not re-executed and no metric was recomputed from case-level data. The ROC sensitivity, specificity and AUC values cannot be tested without class counts. The interval method for correlations and the source of the Table 1 intervals are not stated, so those values are not sealed.

The verdict is limited to internal numerical consistency. It makes no judgement about whether the machine learning approach is valid, whether the sample is representative, or whether the test-set results generalise. The paper itself discusses the small number of children at the extremes of the BSID-III distribution and the homogeneity of the sample.

The findings are small. Each concerns one printed number. None changes the sample size, the number of features, the model-selection procedure or the Table 4 accuracy values, which reproduce as whole-number counts (114 of 137 and 41 of 58).
