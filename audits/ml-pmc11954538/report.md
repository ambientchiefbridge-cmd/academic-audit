# Audit Report: Multimodal Artificial Intelligence Models Predicting Glaucoma Progression Using Electronic Health Records and Retinal Nerve Fiber Layer Scans

- Work ID: `ml-pmc11954538`
- Track: `ml-compbio`
- DOI: `10.1167/tvst.14.3.27`
- PMCID: `PMC11954538`
- Journal: Translational Vision Science & Technology (2025)

## Target Work & Canonical Source Anchors

The study trains TabNet and XGBoost models to predict whether a patient with glaucoma undergoes glaucoma surgery within 12 months of a prediction encounter. The cohort is 1,472 patients from one academic ophthalmology department. The canonical source is the PMC JATS XML for PMC11954538 (source anchor listed in the bundle snapshot). The audited numbers are Table 1 (population characteristics, with columns No Surgery N = 1105, Surgery N = 367 and Total N = 1472), Table 2 (model performance metrics for the TabNet and XGBoost fusion, EHR-only and RNFL-only models), and the Abstract, Results and Methods paragraphs that restate those values. Figure 1, Figure 2, Figure 3 and Supplementary Figure S2 were not retrieved, and the linked code repository was not downloaded. No figure value is used in any check below.

The Methods state that the cohort was split 66% (N = 972) for training, 17% (N = 250) for validation and 17% (N = 250) for the test set, with stratified sampling. They also state that mean imputation was used for missing IOP, CCT and spherical equivalent values, that RNFL values outside 40 to 160 were filtered, and that a last-value-carried-forward method was used for missing RNFL information.

## Audited Claims & Verbatim Quotes

The Results state: "Of these patients, 29.9% ( N = 367) progressed to glaucoma surgery." The Abstract repeats the figure as "29.9% ( N = 367) progressed to glaucoma surgery", and the Methods give "(29.9% were positive class patients who progressed to surgery)". Table 1 prints Surgery N = 367 and Total N = 1472.

The Results also state: "Mean vCDR was 0.68 for both the right and left eye, whereas mean RNFL thickness was 75.86 (OD) and 75.44 (OS)," introduced by the sentence "Population characteristics for the entire study cohort of 1472 patients with glaucoma are summarized in Table 1." The Total N = 1472 column of Table 1 prints RNFL average thickness 75.68 (OD) and 75.1 (OS), and vertical cup-to-disc ratio 0.69 for both eyes.

Table 1 race/ethnicity rows, printed as count and percentage for each column, include White 308 27.87 / 116 31.61 / 425 28.87, Black 43 3.89 / 17 4.63 / 60 4.08, Asian 453 41.00 / 113 30.79 / 566 38.45, Hispanic 118 10.68 / 71 19.35 / 189 12.84, Other 162 14.66 / 46 12.53 / 208 14.13, and Declines to state 21 1.90 / 3 0.82 / 24 1.63. The Female row prints 574 51.95 / 185 50.41 / 759 51.56.

The Results also state AUROC values of 0.832 (TabNet fusion) and 0.747 (XGBoost fusion). Table 2 prints the same two values.

## Deterministic Forensic Verification

Twelve checks were sealed. Five are FINDING_CONFIRMED and seven are passing checks.

Findings: (1) the surgery share of 29.9% against the printed count of 367 out of 1,472, which reproduces as 24.9%, not 29.9%; (2) the White race row, where the No Surgery and Surgery counts (308 and 116) sum to 424 against a printed Total of 425; (3) the Surgery column of the race block, where the six printed counts sum to 366 against a printed Surgery N of 367; findings (2) and (3) are two margins of one table and are both consistent with a single missing count in the White Surgery cell, so they describe one underlying discrepancy; (4) the text RNFL mean for OD (75.86) against the Total column (75.68); (5) the text RNFL mean for OS (75.44) against the Total column (75.1).

Passing checks: the 18 race/ethnicity percentages in all three columns reproduce at two decimals from their counts and column denominators; the Female row (574 + 185 = 759, with percentages reproduced); raw subgroup weighted-mean conservation for Age (67.71), Best logMAR VA OD (0.16) and Best logMAR VA OS (0.19); and two text-to-table AUROC matches (0.832 and 0.747).

Row count: the contingency checks covered 1 Female row, 6 race rows across three columns (18 cells) and 1 text percentage; the margin checks covered the White row and the Surgery column. The weighted-mean check covered 13 continuous rows, of which 3 were substantive and sealed as passing. The IOP and spherical equivalent rows carry disclosed mean imputation and are not counted. The CCT rows are inconclusive, as explained below. The RNFL and vCDR rows carry disclosed filtering and carry-forward and are not counted. The two-row text-to-table RNFL comparison is sealed as findings, and the two AUROC comparisons are sealed as passing. Standard deviations were not reconstructed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the surgery share, 367 / 1,472 = 24.93% (derived). The printed 29.9% is reproduced by 440 / 1,472 = 29.89% (derived), which is the only integer count out of 1,472 that rounds to 29.9%. It is also reproduced by 367 / 1,227 = 29.91% (derived). The paper prints no denominator of 1,227 and states no exclusion that would produce it. The outcome itself is not one of the features the Methods describe as imputed or filtered, so missingness in the features does not change the outcome count.

For the RNFL comparison, the printed group means weighted by the printed group Ns give (1,105 x 75.86 + 367 x 75.14) / 1,472 = 75.680 (derived) for OD and (1,105 x 75.44 + 367 x 74.06) / 1,472 = 75.096 (derived) for OS. Both reproduce the printed Total column. The text values, 75.86 and 75.44, are the printed No Surgery column means for the same eyes.

For the race block, the White row has a gap of one: 308 + 116 = 424 (derived) against 425. Closing the gap by changing the Surgery White count from 116 to 117 would make the Surgery column sum to 367, but 117 / 367 = 31.88% (derived) and the printed 31.61% would then be incorrect. The Surgery column percentages sum to 99.73% (derived), so the single missing count is not explained by rounding. Neither margin is closed by a single transposed digit.

For the weighted-mean checks, the largest gap among the three sealed rows is 0.01 for VA OS, which equals the two-half-unit tolerance. CCT rows show a gap of 0.019 (OD) and 0.031 (OS) (derived). They are not sealed, because mean imputation for CCT is disclosed and no overall n is printed. A subset of 1,067 no-surgery and 367 surgery observations gives 547.62 for OD (derived), so the printed value is reproducible on a permitted subset.

## Falsification Checks & Alternative Explanations

The surgery share finding was rerun under the denominator 1,227 (derived above). That denominator reproduces 29.9%, but the paper states no exclusion, no complete-case subset and no n of 1,227 anywhere in the text or the table. The finding is therefore recorded as provisional on the stated denominator of 1,472.

The RNFL text-to-table findings remain sealed on the printed population. The Methods describe filtering and carry-forward of RNFL values, so a different RNFL subset could in principle produce a different mean. The text, however, attributes 75.86 and 75.44 to the entire cohort, and both values equal the No Surgery column means exactly. A subset that coincidentally reproduces both values is not ruled out by the paper.

The race margin findings were rerun under each printed denominator (1,105, 367 and 1,472). No printed denominator closes either margin. The table prints no missing or unknown race row, and the Declines to state row is present in each column. The paper does not state that any Surgery patient was excluded from the race variable.

The vCDR text value of 0.68 against the Total column value of 0.69 for both eyes has a gap of 0.01, equal to the two-half-unit tolerance. This is inside rounding and is not a finding.

Not sealed: the RNFL-only XGBoost specificity. The test set is stated as N = 250. Each of the other five printed Table 2 columns reproduces exactly from one integer confusion matrix with 58 positives and 192 negatives (derived by integer search), giving a derived test prevalence of 23.2%. For RNFL-only XGBoost, the matrix with TP = 17, FN = 41, FP = 24 and TN = 168 reproduces accuracy (0.740), recall (0.293), precision (0.415), NPV (0.804) and F1 (0.343), but gives specificity 0.875 against the printed 0.838 (derived). No integer matrix reproduces all six printed values. The verifier's classification kernel needs the counts, and the counts are not printed, so this discrepancy is reported here and not sealed.

The F1 values in Table 2 were recomputed by hand as the harmonic mean of the printed precision and recall. All six columns agree at printed precision. These were not sealed as checks.

## Limitations & Scope of Verdict

The audit covers the printed numbers in Table 1, Table 2 and the Abstract, Results and Methods text that restate them. It does not cover the figures, the supplementary figure, the code repository, the AUPRC values (printed in the text but not in a table), or the standard deviations, which were not reconstructed.

The findings are arithmetic and text-to-table discrepancies on printed values. They do not test whether the models were trained, validated or evaluated correctly, and they do not test the model's clinical performance. The verdict rests on the printed counts and percentages only. The counts that the five findings depend on are printed in Table 1, and the percentages are printed in the same table and the text.

Each finding is provisional on the stated population, and each would be resolved if the authors printed the n behind the overall values or an exclusion statement. The RNFL-only XGBoost specificity discrepancy is recorded as an unsealed observation, because the verifier cannot test it from the printed values.
