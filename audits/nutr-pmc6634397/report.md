# Subtypes in patients with opioid misuse: audit report

![Mechanism diagram of the verified checks](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is the study by Afshar, Joyce, and colleagues on latent-class subtypes of opioid misuse built from electronic health record data in hospitalized adults, published in PLoS ONE in 2019 (DOI 10.1371/journal.pone.0219717; PMCID PMC6634397). The canonical source is the PMC JATS XML recorded in the source snapshot. All statistics below come from the article text and Tables 1 to 4. No value was read from a figure image. The Fig 1 fit plot and the supplementary appendices (S1 to S6) were not analyzed, and no supplementary data file was downloaded for this audit.

The cohort is 6,224 encounters from 228,884 inpatient encounters at one academic center. A four-class latent class model was selected, and the class sizes printed in Table 2 are 2,270 (Class 1), 798 (Class 2), 2,442 (Class 3), and 714 (Class 4).

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Table 2 (cohort characteristics by class) and Table 4 (discharge disposition and 30-day readmission by class). The Table 2 header reads "Overall (n = 6224) Class 1: High hospital utilization with known opioid-related conditions (n = 2270) Class 2: Illicit use, low SES, and psychoses (n = 798)" and continues with Classes 3 and 4. The age block reads "≤ 25 413 (6.6) 234 (10.3) 43 (5.4) 58 (2.4) 78 (10.9) 26-35 1062 (17.1)", and the insurance block reads "Medicare 1504 (24.2) 681 (30.0) 90 (11.3)". The Table 4 disposition block reads "Home 4397 (70.6) 1652 (72.8) 549 (68.8)". The Table 4 readmission row reads "30-day unplanned readmission 725 (12.0) 309 (13.9) 67 (8.6) 292 (12.3) 57 (8.3)".

## Deterministic Forensic Verification

Rows run: 6. Rows sealed: 6. Rows released: 0.

Each sealed row is a supplement_conservation check in denominator_conservation mode. It tests whether the mutually exclusive printed subgroup counts sum to the printed total, and it records whether the printed percentages reproduce. The sums and percentages are derived, and the totals and subgroup counts are printed.

Row chk-1 (class sizes): printed total 6,224 with class counts 2,270, 798, 2,442, and 714. Sum 6,224. Derived class percentages 36.47, 12.82, 39.23, and 11.47 reproduce the printed 36.5, 12.8, 39.2, and 11.5 in the text. Result: partition confirmed.

Row chk-2 (overall age): counts 413, 1,062, 1,209, 1,790, and 1,750 sum to 6,224. Derived percentages 6.64, 17.06, 19.42, 28.76, and 28.12 reproduce the printed 6.6, 17.1, 19.4, 28.8, and 28.1. Result: partition confirmed.

Row chk-3 (overall race): counts 2,443, 3,037, 571, and 173 sum to 6,224. Derived percentages 39.25, 48.80, 9.17, and 2.78 reproduce the printed 39.3, 48.8, 9.2, and 2.8. Result: partition confirmed.

Row chk-4 (overall insurance): counts 1,504, 1,081, 2,248, and 1,391 sum to 6,224. Derived percentages 24.17, 17.37, 36.12, and 22.35 reproduce the printed 24.2, 17.4, 36.1, and 22.3. Result: partition confirmed.

Row chk-5 (overall discharge disposition): counts 4,397, 314, 386, 161, and 966 sum to 6,224. Derived percentages 70.65, 5.04, 6.20, 2.59, and 15.52 reproduce the printed 70.6, 5.0, 6.2, 2.6, and 15.5. Result: partition confirmed.

Row chk-6 (Class 1 discharge disposition): counts 1,652, 67, 128, 45, and 378 sum to 2,270. Derived percentages 72.78, 2.95, 5.64, 1.98, and 16.65 reproduce the printed 72.8, 3.0, 5.6, 2.0, and 16.7. Result: partition confirmed.

Every other class-level percentage in Table 2 was also recomputed against its class count, and each reproduces to one decimal place, with the exception of the household-earnings row, which is a median and was not tested as a count.

Discrepancies recorded but not counted:

- The 30-day readmission row. The printed percentages reproduce only if in-hospital deaths are removed from the denominator. With the printed class sizes as denominators, the derived values are 11.65 (overall, printed 12.0), 13.61 (Class 1, printed 13.9), 8.40 (Class 2, printed 8.6), 11.96 (Class 3, printed 12.3), and 7.98 (Class 4, printed 8.3). With in-hospital deaths removed (6,063, 2,225, 783, 2,369, and 686), the derived values are 11.96, 13.89, 8.56, 12.33, and 8.31, which reproduce the printed values. The methods do not state that deaths were removed. Because a plausible denominator resolves the mismatch, it is recorded here and not counted.
- The Results text says Class 1 had the lowest rates for positive urine drug screens. Table 2 shows Class 3 with 91 of 2,442 opioid-positive screens (3.7 percent), below Class 1 with 176 of 2,270 (7.8 percent). This is a statement about the text, not a recomputed count, and it was not counted.
- The Results text says polysubstance use had the highest topic probability in all four classes. Table 3 shows the alcohol-use topic at 20.8 percent in Class 3, above the polysubstance topic at 7.9 percent. This was not counted.
- The Results text says Class 4 had the highest probability for the trauma topic. Table 3 shows 7.3 percent for Class 4 and 7.4 percent for Class 2, a difference of 0.1 point under the 0.2 threshold. This was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

The readmission row is the only sensitivity-sensitive output. Under the printed class sizes as denominators, five derived values differ from printed values by 0.20 to 0.35 points. With one-decimal percentages, the half-unit is 0.05, so a row flags only when the difference exceeds 2 times 0.05, which is 0.10 point. Under that rule all five readmission rows would flag. With in-hospital deaths removed, the largest difference is 0.04 point (Class 2, 8.56 against 8.6), and no row flags. The removal of deaths is therefore the only denominator tested that reproduces the printed readmission percentages.

A contingency test on the readmission counts was computed but not sealed. A chi-square test across the four classes gives p = 8.4e-06 with the printed class sizes and p = 1.2e-05 with deaths removed, so both are below the printed threshold of 0.001. The methods do not name the test used for the Table 4 p-values, so no contingency row was sealed for this paper.

The Table 3 topic probabilities were summed within each class as a further reconciliation. The twenty topic values in each class sum to 100.1 (Class 1), 100.2 (Class 2), 99.3 (Class 3), and 100.1 (Class 4). Each sum lies within the plus or minus 1.0 range implied by twenty values rounded to one decimal, so these sums are consistent and were not sealed.

## Falsification Checks & Alternative Explanations

The first alternative is that the partitions were built from a different cohort than the printed total. The checks show that the printed subgroup counts sum exactly to 6,224 or 2,270, so no subgroup appears to be missing from the printed partitions. This does not confirm the cohort definition, which is described in the methods.

The second alternative is that the readmission denominator includes deaths and the percentages were computed on a different basis. This is the explanation that reproduces the printed values, and it is recorded above as an undisclosed denominator choice.

The third alternative is that the percentages were rounded from unrounded counts reported elsewhere. The checks used printed counts only, and every printed partition percentage reproduced within its rounding bound, so no evidence of a separate basis was found in the partitions that were sealed.

The methods quote used for each sealed row is the statement that the analysis cohort included consecutive adult emergency department and inpatient encounters meeting criteria for opioid misuse. It was recorded as the methods statement for each partition.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that six substantive partition checks were verified against the printed counts. It does not assess the latent class model, the choice of four classes, the class-probability values, the topic model, or the validation sensitivity and specificity. The model fit statistics (BIC, aBIC, cAIC) were not recomputable from printed information.

The readmission mismatch and the text-table discrepancies were recorded, not counted, so the verdict does not rest on them. The supplementary appendices and the patient-level sensitivity analysis in S6 were not analyzed. The Table 2 household-earnings median was not tested.

The report describes printed values and the deterministic outputs of the checks listed above. It makes no claim about the reason for any printed discrepancy.
