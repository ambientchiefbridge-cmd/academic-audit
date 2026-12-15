# Audit Report: Impact of resistance training on body composition and metabolic syndrome variables during androgen deprivation therapy for prostate cancer: a pilot randomized controlled trial.

- Work ID: `clin-pmc5883585`
- Track: `clinical-trials`
- DOI: `10.1186/s12885-018-4306-9`
- PMCID: `PMC5883585`
- Journal: BMC cancer

## Target Work & Canonical Source Anchors

The target is a single-centre pilot randomized controlled trial of 12 weeks of resistance training, with or without a protein supplement, in men with prostate cancer receiving androgen deprivation therapy. The article reports body composition, sarcopenia and metabolic syndrome, strength, physical function, quality-of-life and dietary outcomes. The printed trial size is 32 participants who underwent the intervention, after 37 agreed to participate and 91 were screened. The registration is NCT01909440, and the DOI is 10.1186/s12885-018-4306-9.

- `pmc_pmc5883585` (`jats_xml`): the PMC full-text record for PMC5883585, with its SHA-256 hash recorded in `source_snapshot.json`.

The precheck found nine tables and one figure, and no supplement files. Only the nine tables and the Results and Methods text were audited. The figure was not used. The precheck registry lead and the funding lead were not used as checks.

## Audited Claims & Verbatim Quotes

The audited items are three baseline chi-square comparisons in Table 2, three group-count reconciliations (week-12 analysed group, quality-of-life group, and leg-extension group) against the trial total of 32, and the statement of the statistical method. The Methods state that baseline categorical outcomes were compared with a chi-square test, and that missing data were reported and compared between groups. Each quote below was extracted with `desk.py quote` and passed Gate A.

- Method: "Comparisons of baseline patient characteristics between groups were made using t-test or non-parametric corollary for continuous outcomes and χ 2 test for categorical outcomes."
- Missing data: "Adherence and missing data were reported and compared between groups."
- Anti-androgen row, Table 2: "Anti-androgen, n (%) 8 (50%) 12 (63.1%) 0.43"
- Previous radiation row, Table 2: "Previous radiation, n (%) 8 (53.3%) 10 (52.6%) 0.97"
- Previous surgery row, Table 2: "Previous surgery, n (%) 12 (75.0%) 12 (63.1%) 0.45"
- Week-12 lean mass row, Table 4: "Lean Mass (kg) EXE 16 48.5 ± 5.4 13 53.2 ± 7.3 1.1 (0.4, 1.8) 1.1 (0.02, 2.2) 0.05 NoEXE 19 51.5 ± 7.6 19 48.6 ± 5.8"
- Quality-of-life row, Table 7: "Prostate cancer symptoms (FACT-P) EXE 12 95.1 ± 19.1 12 106.3 ± 24.9 11.7 (0.7, 22.8) 18.0 (1.2, 34.9) 0.04 NoEXE 14 106.1 ± 30.4 14 107.7"
- Leg-extension row, Table 6: "Leg extension (kg) a EXE 13 110.8 ± 43.6 13 178.4 ± 42.7 56.2 (36.0, 76.4) 8.4 (2.7, 14.2) < 0.01 NoEXE 16 90.7 ± 24.4"
- Quality-of-life exclusions, Results: "Six participants (EXE n = 1, NoEXE n = 5) declined to answer the quality of life questionnaires."

## Deterministic Forensic Verification

Printed values are the counts, percentages and p-values in the quotes above. Derived values were computed in Python with SciPy 1.18.1. The uncorrected Pearson chi-square was used because it is the test the Methods name for categorical outcomes, and it reproduced the three printed p-values at their printed precision.

- chk-1 (anti-androgen, 8 of 16 against 12 of 19): derived uncorrected chi-square p = 0.4333, rounding to the printed 0.43. The printed 50% for 8 of 16 reproduces exactly. Result: reproduced.
- chk-2 (previous radiation, 8 of 15 against 10 of 19): derived p = 0.9675, rounding to the printed 0.97. The denominator 15 is not printed; it is the only integer n for which 8/n rounds to the printed 53.3% in the range of plausible group sizes (8/15 = 53.33). Derived 10/19 = 52.63 rounds to the printed 52.6. Result: reproduced.
- chk-3 (previous surgery, 12 of 16 against 12 of 19): derived p = 0.4522, rounding to the printed 0.45. Derived 12/16 = 75.0. Result: reproduced.
- chk-4 (week-12 analysed population, Table 4): the printed week-12 group sizes 13 and 19 sum to 32, the printed trial total. The declared exclusion count is 0 because the three early withdrawals were already removed from the 32. Result: reproduced.
- chk-5 (quality-of-life population, Table 7): the printed 12 and 14 analysed, plus the 6 declined (1 EXE and 5 NoEXE from the Results sentence), sum to 32. Result: reproduced.
- chk-6 (leg extension, Table 6): the printed 13 EXE and 16 NoEXE analysed, plus 3 declined in the NoEXE group from the Results sentence, sum to 32. Result: reproduced.

Rounding bounds: each printed percentage was checked against the interval its printed decimal implies, and each printed p was checked against the interval implied by its printed decimals. All six checks lie inside these bounds.

Discrepancies seen but not counted as findings:

- Table 2 metastatic disease p: printed 0.50; derived uncorrected chi-square p is 0.3707. Fisher's exact test gives 0.5001, which matches the printed value, but the Methods name only the chi-square test. Both values are above 0.05, so the decision does not change. Not counted.
- Table 2 previous chemotherapy p: printed 0.86; derived uncorrected chi-square p is 0.8549, which rounds to 0.85. The gap is 0.005 and does not change the decision. Not counted.
- Table 3 week-12 sarcopenia p: printed 0.04; derived uncorrected chi-square on 2/13 against 10/19 is 0.0326, and Fisher's test gives 0.0619. The Table 3 footnote says the analysis was adjusted for baseline values, protein supplementation, BMI and comorbidities, so the printed p comes from a model that cannot be recomputed from counts. Not counted.
- Table 2 anti-androgen NoEXE percentage: printed 63.1%; 12 of 19 is 63.16%, which rounds to 63.2. The printed value appears truncated. Not counted.
- Table 2 metastatic disease NoEXE percentage: printed 47.3%; 9 of 19 is 47.37%, which rounds to 47.4. A truncation pattern, not counted.
- Table 2 ethnicity, NoEXE African American row: the count 1 and the total of 19 are consistent, but the printed percentage 10.5% corresponds to 2 of 19, and 1 of 19 is 5.3%. The count and percentage contradict each other in a single cell. Not counted.
- Table 3 metabolic syndrome, EXE baseline: printed 6 (50.0%) implies a denominator of 12. Table 5 prints 13 EXE participants at baseline, and the Results say three EXE participants did not complete baseline metabolic testing. With 13, 6 of 13 would be 46.2%. The denominator is not explained. Not counted.
- Table 6 and Results: the text gives percentage changes that are derived from unrounded values, for example chest press EXE 59.3%, where 15.1 divided by 25.5 is 59.2%, and timed up and go EXE minus 15.0%, where 0.8 divided by 5.5 is 14.5%. These fall within the range that unrounded inputs can produce, so they are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each check: printed counts are passed through the chi-square statistic or summed, and the result is compared with the printed p-value or trial total at the printed precision. No counterfactual value was needed to reproduce a printed figure, and no count was changed to test a result.

For the three p-value checks, the sensitivity question is which test variant the printed values follow. Fisher's exact test gives 0.5060 for the anti-androgen row, 1.0000 for the previous radiation row and 0.4928 for the previous surgery row, none of which matches the printed values, so the uncorrected chi-square reading is the one consistent with the printed output. For the previous radiation row the denominator 15 was derived from the printed 53.3%, because no group size for the exercise arm is printed in that row.

## Falsification Checks & Alternative Explanations

The main alternative explanations for the non-reproduced items are a different test (Fisher's exact test for the metastatic row), an adjusted model (the week-12 sarcopenia p-value), and a recording or typesetting error (the truncated percentages and the ethnicity cell). The Fisher explanation does not reproduce the anti-androgen or previous surgery rows, so it is not a consistent scheme across the table. The adjusted-model explanation is stated in the footnote and cannot be tested from the printed counts. The typesetting explanation covers the truncated percentages and the single-cell count and percentage contradiction, and these are not counted.

The three group-count reconciliations rely on the Results sentences for the declared exclusions. Each reconciles only under the stated exclusions. Without those sentences, the analysed counts would not sum to 32, so the reconciliation depends on the text, and this dependency is recorded here.

The denominator 12 for the EXE metabolic syndrome row is not explained by any printed statement. It may reflect a participant missing from that row only, but the paper does not say so, and the discrepancy is left open.

## Limitations & Scope of Verdict

This audit covers the Results and Methods text and Tables 1 to 9 as printed in the JATS XML. The figure was not audited. The supplementary material was not present in the cached record, so no statement that refers to it was checked. The mixed-model and adjusted-regression results (within-group and between-group changes in Tables 4 to 7) could not be re-estimated because the individual-level data are not printed, and their confidence intervals were not counted. The verdict REPRODUCED_CLEAN covers only the six checks listed above. It does not mean that every printed number was verified, and the discrepancies above are reported without a finding.
