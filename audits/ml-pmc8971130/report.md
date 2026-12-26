# Audit Report: Early prediction of preeclampsia in pregnancy with cell-free RNA.

- Work ID: `ml-pmc8971130`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-022-04410-z`
- PMCID: `PMC8971130`
- Journal: Nature

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC8971130, recorded in `source_snapshot.json` with SHA-256 `45beb51d4b9f0ab85f9bcc7aeebf8143bad869ff9026fcfa06a488fce856df48`. The cached XML contains the main text, the Methods, the Extended Data figure legends and the Extended Data table captions. The bodies of Extended Data Tables 1 to 5 are not present in the cached XML, so they were not retrieved and no count inside them was tested. The Supplementary Tables and Supplementary Notes were not retrieved either.

The study is a prospective cohort of pregnant mothers recruited at Lucile Packard Children's Hospital, with a second cohort collected at separate institutions. The printed participant counts are discovery 73 (49 normotensive, 24 with preeclampsia), validation 1 39 (32 and 7) and validation 2 87 (61 and 26), giving 199 mothers and 404 samples. The paper trains a logistic regression classifier on an 18-gene cfRNA panel and reports its sensitivity, specificity and AUROC in the validation cohorts. It also reports two sets of differentially expressed genes (DEGs): 544 DEGs for preeclampsia versus normotensive pregnancies and 503 DEGs for preeclampsia with versus without severe features.

## Audited Claims & Verbatim Quotes

The claims tested were the classifier percentages in the validation cohorts, the trend-group shares of the 544 and 503 DEG sets, and the cohort counts that the paper uses for the classifier. Quotes are verbatim from the cached source.

- Validation 1 specificity: "specificity (56% [43-70%], 69% [59-78%], 100% [89-100%])", with the sample count "validation 1 ( n = 35 normotensive, 8 preeclampsia)".
- Validation 2 sensitivity: "sensitivity (75% [46-92%], 56% [42-72%], 60% [26-87%])", with the sample count "validation 2 ( n = 61 normotensive, 28 preeclampsia)".
- 503-DEG split: "groups 2 and 4 (286 genes, 56%)" and "groups 1 and 3 described the temporal behaviour of 217 genes (44%)", with "we identified 503 DEGs".
- 544-DEG split: "216 genes (40%)" and "328 genes (60%)", with "The 544 identified DEGs".
- Classifier training cohort: "We trained a logistic regression model on the discovery cohort ( n = 61 normotensive, 24 with preeclampsia)".

The Methods state the cohort counts as "88 individuals (60 normotensive, 28 with preeclampsia) in the discovery cohort".

## Deterministic Forensic Verification

Four rows were sealed as kernel checks. Three fail and one passes.

1. `chk-grim-val1-spec-56`, validation 1 specificity of 56% on 35 normotensive samples (grim, binary items, two decimals). The kernel reports arithmetic impossibility. Recomputed by hand: 19 of 35 is 54.29% and 20 of 35 is 57.14%, and no integer count rounds to 56%.
2. `chk-grim-val2-sens-56`, validation 2 sensitivity of 56% on 28 preeclampsia samples. The kernel reports arithmetic impossibility. Recomputed by hand: 15 of 28 is 53.57% and 16 of 28 is 57.14%. On the printed 26 preeclampsia participants, 14 of 26 is 53.85% and 15 of 26 is 57.69%, so the printed value does not reproduce on either printed denominator.
3. `chk-split-503-genes`, trend-group shares of the 503 DEGs (contingency, one row). The printed counts 217 and 286 sum to the printed total of 503. Their shares are 43.14% and 56.86%, which print as 43 and 57, not 44 and 56. The printed percentages fit 221 and 282, which also sum to 503.
4. `chk-split-544-genes`, trend-group shares of the 544 DEGs (contingency, one row). The printed counts 216 and 328 give 39.71% and 60.29%, which print as 40 and 60. This row reproduces and is the only substantive pass.

The number of rows run is 4 kernel checks plus the hand recomputations listed below. The number sealed is 4: three FINDING rows and one REPRODUCED row. Each finding is recorded with `severity_tier` `tier2_table_arithmetic`. The two validation rows have `headline_finding_impact` `unclear`, because the text does not resolve the validation denominators. The 503-gene split is marked `does_not_affect_headline`.

Hand-recomputed rows that reproduce and were not sealed, because a 0-decimal percentage check on these sizes is not a strong test: discovery specificity 85% (52 of 61 is 85.25%), discovery sensitivity 100% (24 of 24), validation 1 sensitivity 75% (6 of 8), validation 2 specificity 69% (42 of 61 is 68.85%), Del Vecchio sensitivity 60% (3 of 5), and Del Vecchio specificity 100% (17 of 17, the count in the Figure 3 legend). The Figure 2 values also reproduce: specificity 86, 79, 97 and 90% (31 of 36, 26 of 33, 36 of 37, 26 of 29) and sensitivity 85, 88, 65 and 71% (11 of 13, 14 of 16, 13 of 20, 12 of 17). The 43 (8%) of 544 DEGs also reproduces (7.90%), but it is a one-row share with no second printed count, so it was not sealed.

Count-only sums reproduce and are not substantive checks. These include 209 + 106 + 89 = 404, 73 + 39 + 87 = 199, 49 + 32 + 61 = 142, 24 + 7 + 26 = 57, the sample-level group counts 13 + 36, 16 + 33, 20 + 37 and 17 + 29 for the Figure 2 time groups, and 60 + 28 = 88 and 34 + 9 = 43 for the processed cohorts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the two validation rows, the printed denominator fixes the set of attainable percentages. With 35 samples the attainable values near 56% are 54.29% and 57.14%. With 28 samples they are 53.57% and 57.14%. A value of 56% needs a count that the printed denominator cannot supply, so the printed point estimate is one unit away from the value implied by its printed interval. The printed 90% Jeffreys interval for validation 1 specificity (43 to 70) matches 20 of 35 (43.31% to 70.13%) and not 19 of 35 (40.54% to 67.53%). The printed 90% interval for validation 2 sensitivity (42 to 72) matches 16 of 28 (41.72% to 71.52%) and not 15 of 28 (38.30% to 68.32%).

For the 503-DEG split, the printed percentages imply counts of 221 and 282 on the same denominator, each four counts away from the printed 217 and 286. The rounding window of half a percentage point does not reach the 0.86-point gap in either row.

Source of values. Every count and percentage in this report is printed in the cached text. Every percentage, share, Jeffreys interval and candidate count above was computed by hand from those printed values using exact binomial arithmetic and the beta-quantile form of the Jeffreys interval. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

Benign alternatives were rerun before sealing. For validation 1 specificity, the printed cohort count of 32 normotensive participants gives 18 of 32 = 56.25%, which reproduces. That alternative was not accepted. The same paragraph reports sensitivity of 75% for validation 1, which fits 6 of 8 printed samples, and 8 is a sample count, not the printed 7 participants. The classifier row therefore uses sample-level denominators, and 32 would mix two denominators in one row. The finding is sealed, and the headline impact is left unclear.

For validation 2 sensitivity, the alternative denominator of 26 participants gives no reproducing count, so that alternative does not clear the row. For the 503-DEG split, no printed alternative denominator exists: the four trend groups are stated to cover the 503 DEGs, and the printed group sizes sum to that total.

The printed Jeffreys intervals for the classifier rows were checked by hand. Discovery sensitivity 24 of 24 gives 92.4% to 100% (printed 92 to 100). Discovery specificity 52 of 61 gives 76.6% to 91.5% (printed 77 to 91). Validation 1 sensitivity 6 of 8 gives 46.2% to 92.4% (printed 46 to 92). Validation 2 specificity 42 of 61 gives 58.6% to 77.8% (printed 59 to 78). Del Vecchio sensitivity 3 of 5 gives 26.1% to 87.2% (printed 26 to 87). The kernel does not test single-rate intervals, so these matches are reported by hand and not sealed.

Unsealed items, each with the reason:

- Discovery cohort size. The Results introduction and the Methods final analysis give 49 normotensive participants in discovery, the Methods processed count gives 60, and the classifier sentence and Figure 3 legend give 61. The preeclampsia count is 24 in the Results, the final analysis and the classifier sentence, and 28 in the Methods processed count. The classifier numbers are sample counts. The sample definition used for the classifier is not stated as a count, so the 61 cannot be assigned to either definition.
- Del Vecchio specificity. The printed interval 89 to 100 matches 17 of 17 (89.47% to 100%) and not 8 of 8 (79.25% to 100%), while the text describes 8 normotensive controls in that cohort. The Figure 3 legend prints 17 normotensive or other-complication samples, which is the matching denominator (8 normotensive, 7 gestational diabetes and 2 chronic hypertension). The row therefore reproduces and is not sealed.
- Spearman correlations of at least 0.67 and 0.71 with P < 10^-15 (two-sided t-test). The sample size for the correlation is not printed, since the text says "nearly all" of the 544 DEGs.
- Mann-Whitney P values (for example 6 x 10^-7, 0.04, 10^-9). These are rank tests with no printed statistic, so the statistic test cannot recompute them.
- Figure 1d bracketed sample counts for normotensive groups (37, 36, 39, 30) differ from the Figure 2 group counts (36, 33, 37, 29). The definitions of the two sets are not stated.
- Validation 2 cases by gestational-age group (3 and 13 with the footnote "incomplete data") do not sum to the 26 participants. The footnote explains the shortfall, so this is not a finding.
- The subcategories of the 43 non-protein-coding DEGs (11 + 6 + 8 + 1 = 26) are introduced by "including", so they are not a partition and were not tested.
- AUROC and its 90% intervals use a binormal approximation, which the printed counts do not allow to be reproduced. Not tested.
- The sensitivity gains of 9% and 15% for samples before 14 weeks have no printed counts. Not tested.
- Extended Data Table 3, which holds the misclassified counts behind the classifier intervals, was not retrieved, so the printed intervals cannot be tied to its counts.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML text and the printed numbers in it. The Extended Data table bodies and the Supplementary Tables were not retrieved, so counts that appear only there were not tested, including the misclassified counts behind the classifier intervals. The authors' code repository was not retrieved and no analysis was re-executed.

The two validation rows are denominator-dependent findings. They show that the printed percentage cannot be produced from the printed sample count beside it. They do not show which denominator the authors used, and they do not recompute the AUROC or the classifier's threshold. The 503-DEG finding is a one-point mismatch between printed percentages and the printed group counts. The 544-DEG row reproduces.

Headline impact is recorded as unclear. The classifier's validation performance claims rest on AUROC and on the sensitivity and specificity values, and only the latter were tested here. The verdict makes no statement about the biological interpretation of the gene sets, the clinical utility of the panel, or the authors' intent.
