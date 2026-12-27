# Audit Report: On-admission anemia predicts mortality in COVID-19 patients: A single center, retrospective cohort study.

- Work ID: `nutr-pmc8007204`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajem.2021.03.083`
- PMCID: `PMC8007204`
- Journal: The American journal of emergency medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8007204` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8007204&retmode=xml` (SHA-256: `0df6d4019ab55ccfd6bba9b07a064fd7dee3f452f382f53122dac0fcbb564536`)

The target is a single-center retrospective cohort of hospitalized COVID-19 patients. The results section reports a final analytic cohort of 733 patients, split by severe outcome (296 without, 437 with) and by admission anemia status (295 without anemia, 438 with anemia, of whom 105 had mild and 333 had moderate-to-severe anemia). Tables 3 to 5 report logistic regression odds ratios for the composite severe-outcome endpoint and for all-cause mortality. The source was read in full from the cached JATS text.

## Audited Claims & Verbatim Quotes

Table 1 has the header "All patients N = 733", with 296 patients without and 437 with severe outcomes. Table 2 has the headers "No Anemia N = 295 (40.2)", "Anemia N = 438 (59.8)", "Mild N = 105 (14.3)" and "Mod-Severe N = 333 (45.5)". The Results sentence reads "333 patients (45.5%) had moderate-severe anemia". The footnote to both tables states: "If no n is written, n = 733, whole sample."

The Table 2 heart failure row prints 25 (8.5), 92 (21.0), 25 (8.5) and 20 (19.0) for no anemia, anemia, mild and moderate-to-severe. The Table 1 smoking row prints 235 (38.9), 81 (32.8) and 154 (43.1). The Table 1 prolonged stay row prints 129 (17.6), 40 (13.8) and 89 (42.0), with its own n of 502.

Table 4 prints, in the unadjusted mortality model, 1.496 with interval 0.913 to 2.451 and p 0.011 for mild anemia, and 0.998 with interval 0.006 to 0.999 and p 0.006 for platelet count.

## Deterministic Forensic Verification

Every count and percentage pair in Tables 1 and 2 was recomputed on its column n, and all 117 odds-ratio rows in Tables 3 to 5 and the text were run through the ratio-interval kernel. Ten checks fail and are sealed.

- `chk-t2-modsev-pct` and `chk-text-modsev-pct`: 333 of 733 is 45.43 percent, which rounds to 45.4, not 45.5.
- `chk-t2-hf-row`: 25 of 105 is 23.8 percent, not 8.5, and 20 of 333 is 6.0 percent, not 19.0. The two counts add to 45, while the anemia column prints 92.
- `chk-t2-history-anemia`: 248 of 438 is 56.6 percent, not 56.5.
- `chk-t2-comorbidity-bases`: seven cells in the kidney disease, immunosuppression, coronary disease, asthma and COPD rows miss their printed share by 0.1 to 0.3 points on the column n.
- `chk-t1-ckd`: 94 of 296 is 31.8 percent, not 31.9, and 177 of 437 is 40.5 percent, not 40.6.
- `chk-t1-smoker`: 235 of 733 is 32.1 percent, not 38.9; the two outcome columns compute to 27.4 and 35.2, not 32.8 and 43.1.
- `chk-t1-prolonged-stay`: 129 of the printed row n of 502 is 25.7 percent, not 17.6.
- `chk-t4-mild-ci-p`: the interval 0.913 to 2.451 includes 1 and implies a Wald p of about .110, not .011.
- `chk-t4-platelet-ci`: the interval 0.006 to 0.999 has a log midpoint of 0.077, not 0.998.

The remaining 115 odds-ratio rows pass, including every adjusted estimate for anemia.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the heart failure row, the mild cell repeats the no-anemia cell, and 20 (19.0) fits the mild n of 105. A one-column shift would explain this: mild 20 (19.0) and moderate-to-severe 72 (21.6) would add to 92.

For the mild-anemia row, .11 printed as .011 would close the gap. For the platelet row, the printed lower limit 0.006 equals the p-value beside it, and a lower limit of about 0.997 fits the other two numbers.

The smoking shares all reproduce on 604, 247 and 357 patients. The prolonged stay value 17.6 reproduces on 733, while the two outcome columns reproduce on 290 and 212, which add to 502. The kidney disease and other comorbidity cells reproduce when one or two patients are removed from the column n. The 45.5 share reproduces on 732, but the no-anemia share of 40.2 needs 733.

## Falsification Checks & Alternative Explanations

Missing data is the likely source of the smoking, kidney disease and small comorbidity mismatches. The tables do not say so: the footnote gives the whole sample for every row without a printed n, and those rows print none. Missing data cannot explain 248 of 438 printed as 56.5, because a smaller base raises the share. It also cannot explain the heart failure row, where the counts do not add up.

The Table 1 sex row prints 39.2 and 60.8, which do not fit the column n. They are row percentages of the 372 men printed in the same row, so this row is explained and is not sealed. The Table 2 prolonged stay row prints its own n of 502, and its four shares fit bases that add to 502.

The Methods describe logistic regression with 95% confidence intervals and name no asymmetric interval method. The P-values in Tables 1 and 2 used sampling weights and were not recomputed.

## Limitations & Scope of Verdict

This verdict covers the printed numbers in the cached full text. Record-level data, analysis code and the supplementary file were not available, so no model was refitted. The failures sit in descriptive tables and in two unadjusted Table 4 cells. The adjusted mortality odds ratios, 1.523 (1.008 to 2.303) for any anemia and 1.671 (1.090 to 2.563) for moderate-to-severe anemia, are consistent with their p-values and are not changed. The adjusted mild-anemia row prints p .212, so the paper does not rest a conclusion on the unadjusted .011. The checks show that printed values disagree; they do not establish the cause.
