# Audit Report: Dose of physical activity, physical functioning and disability risk in mobility-limited older adults: Results from the LIFE study randomized trial.

- Work ID: `appl-pmc5562326`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0182155`
- PMCID: `PMC5562326`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5562326` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5562326&retmode=xml` (SHA-256: `ed7435e7f0c0b5d1153950af6b2c54a4ae9dd6cf39115635da8c04c12e86f68d`)
- `ctgov_nct00116194` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00116194` (SHA-256: `7bca9f2be6d4dc5c83b3825763821737665fe38a15639d527a5bf96b8bee4c94`)

The article reports a multicenter single-masked randomized trial (LIFE study, 1,635 randomized adults aged 70 to 89 years, 818 to a physical activity program and 817 to health education). The analysed sample was 1,131 participants (566 physical activity, 565 health education) with accelerometry or self-report data. The analysis examines change in accelerometer-measured activity and in self-reported walking plus weight training from baseline to 24 months, in relation to gait speed, the Short Physical Performance Battery (SPPB) and onset of major mobility disability. Supplementary files listed in the article were not retrieved. Figures 1 to 3 were not read as images; values that appear only in figures are not tested here.

## Audited Claims & Verbatim Quotes

The checks cover the printed numeric content of Tables 1 to 7 and the Results and Discussion statements that repeat table values. Tables 2 and 3 give baseline characteristics by quartile of accelerometry change. Table 6 and Table 7 give hazard ratios for major mobility disability in the physical activity arm and the entire sample. Table 4 and Table 5 give least-squares means for gait speed and SPPB by quartile of self-reported change.

The sealed mismatch in the Results text reads: "For the physical activity arm alone, the onset of major mobility disability was reduced by 24% (P = 0.412), 22% (P = 0.489), and 77% (P = 0.001) in quartiles 2, 3, and 4 of change in accelerometry-based activity respectively". Table 6 prints 0.484 for the quartile 3 row ("0.78 (0.40, 1.55) 0.484"). The text value and the table value are the same comparison, so the two printed values were compared under the matched-claim rule.

The third sealed mismatch is in the Abstract, which gives "overall P < 0.001" for change in accelerometry-measured activity in the physical activity arm. Table 6 prints an overall p of 0.003 for that test, and the Results text gives "P ≤ 0.003".

The sealed percentage mismatch is in Table 2: the African American row prints "21 (18.0%)" in the Q4 column, where the header gives n = 117.

## Deterministic Forensic Verification

Rows run: Tables 2 and 3 (race rows, female rows, and the printed p values for race and female), Tables 6 and 7 (hazard ratio p values against their CIs), and the text statements listed below. Substantive checks sealed: 8 in total, of which 3 failed (one contingency row cell and two text-to-table p values) and 5 passed. All 32 printed percentage cells in Tables 2 and 3 were run and sealed; one cell failed.

Sealed, failing:

1. `chk-t2-aa-row-pct` (contingency, tier 3, does not affect the headline). Printed 18.0% for 21 of 117 gives 17.9487% (derived). The printed value differs from the rounded value by 0.0513 percentage points against a half-unit of 0.05. No integer denominator reproduces 18.0% for count 21. The other three cells of this row reproduce (25.6%, 15.5%, 19.0%).
2. `chk-pa-accel-q3-p-text-vs-table6` (claim consistency, tier 3, does not affect the headline). Text p 0.489 versus Table 6 p 0.484, a gap of 0.005 against a tolerance of 0.001 (two half-units at three decimals).

3. `chk-abstract-overall-p-vs-table6` (claim consistency, tier 3, does not affect the headline). Abstract overall P < 0.001 versus Table 6 overall p 0.003. The test uses the upper bound 0.001, so the gap is at least 0.002 against a tolerance of 0.001.

Sealed, passing (substantive, recorded for coverage):

4. `chk-t2-race-chi2-p`: Table 2 race rows with column totals 117, 116, 116 and 117. Uncorrected Pearson chi-square 4.882 on 6 df, p = 0.559 (derived), matching the printed 0.56.
5. `chk-t2-white-other-pct`: eight percentages in the White and Other rows, all reproduce at one decimal.
6. `chk-t2-female-pct`: four female percentages in Table 2, all reproduce at one decimal.
7. `chk-t3-race-chi2-p-pct`: Table 3 race rows, twelve percentages and column totals 152, 134, 105 and 61; uncorrected chi-square 4.252 on 6 df, p = 0.643 (derived), matching the printed 0.64.
8. `chk-t3-female-pct`: four female percentages in Table 3, all reproduce at one decimal.

Derived, not sealed:

- Female p values (Table 2 printed 0.88, Table 3 printed 0.12). The male counts are not printed, so they were derived by subtraction. Derived chi-square p values are 0.878 and 0.118 (derived), which round to the printed values.
- One-way ANOVA p values for age, number of chronic conditions, body mass index, SPPB and gait speed in Tables 2 and 3. The F statistics are not printed, so these cannot be bound to the kernel. Recomputed from the printed means, SDs and n (derived), the F-test p values fall within the bounds from rounding the means and SDs for all ten rows. The bounds are wide because SDs are printed to one decimal place, so these rows do not test the printed values precisely.
- Hazard ratio p values in Tables 6 and 7 against their printed CIs. The Wald p from the log-scale CI (derived) falls inside the range over the rounding bounds of the hazard ratio and both CI limits for all twelve printed rows. No row is flagged.
- Baseline counts: quartile sizes in Table 2 (117 + 116 + 116 + 117 = 466) and Table 3 (152 + 134 + 105 + 61 = 452) equal the printed 24-month sample sizes in Table 1 for the physical activity arm (466) and the health education arm (452) (derived sums). Arm totals 566 + 565 = 1,131 and 818 + 817 = 1,635 also sum as printed.
- Text values in the Results that repeat Table 6 and Table 7 reproduce: the highest-versus-lowest hazard ratio 0.23 (0.10 to 0.52) and p = 0.001 in the abstract; the percentage reductions 24%, 22% and 77% (1 minus 0.76, 0.78 and 0.23, derived); the increase of 7% and reductions of 57% and 75% for self-reported quartiles (derived from 1.07, 0.43 and 0.25).

Not sealed, with reason:

- Abstract and conclusion give a dose threshold of "> 48 minutes per week" for the greatest benefit. Table 2 footnote gives the highest accelerometry quartile as "≥ 43" minutes per week, and the Discussion gives "approximately 43 minutes per week". The paper does not state what the 48 refers to, so the two values may describe different quantities. Left unsealed for reviewer judgment.
- Results give the SPPB difference between lowest and highest quartiles as "between 0.5 and 1.5"; the Discussion gives "between 0.5 and 1.0". Both statements refer to the figure of the physical activity arm, and no printed table carries that difference. Unsealed.
- Gait speed difference "between 0.05 and 0.10 m/s" and the month 6 p value "P = 0.06" for the entire group refer to figures. Unsealed.
- Table 1 Wilcoxon p values: the test needs individual data, so no kernel check applies.
- Table 4 and Table 5 p values for gait speed and SPPB trends: the models are mixed-effects least-squares fits with unstated covariance details; no recomputation was attempted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the failing percentage, the printed count 21 with denominator 117 gives 17.9487% (derived). Rounding to one decimal gives 17.9. To print 18.0%, the denominator would have to lie between 116.35 and 116.99 (derived), which contains no integer. With denominator 116 (the Q2 and Q3 n) the value is 18.10% (derived), which also does not print as 18.0. The printed count implied by 18.0% at n = 117 is 21.06 (derived), so the count 21 is the only integer consistent with the printed percentage. The miss is therefore a single printed value that is slightly outside its rounding interval; the count itself is not contradicted.

For the p-value mismatch, the Wald p from the printed hazard ratio 0.78 and CI 0.40 to 1.55 is 0.472 (derived). Across the rounding bounds of the hazard ratio and both CI limits, the derived p ranges from 0.456 to 0.489 (derived). The printed Table 6 value 0.484 lies inside that range. The printed text value 0.489 covers 0.4885 to 0.4895 and overlaps the upper end of the range by 0.0001 (derived). The CI therefore does not decide which printed value is the Table 6 model. If the text value came from a model without hospitalization, as the "data not shown" sentence suggests, the discrepancy would be a difference of models, not a numerical error. The article does not print that second model, so the check stays a sealed mismatch between printed values.

For the overall p value, the Abstract and Table 6 would agree if the Abstract printed 0.003. The entire-sample result is printed as P ≤ 0.001 in the Results, so the Abstract may carry the entire-sample value in a sentence about one arm.

No sealed mismatch changes a significance decision: both overall p values are below 0.05, the text p value 0.489 and the table p value 0.484 are both above 0.05, and the Table 2 percentage does not enter any test.

## Falsification Checks & Alternative Explanations

For the Table 2 percentage, the alternatives were: (a) a different denominator, which the block sum and the header rule out; (b) a different count, which no integer count near 21 explains at n = 117 while also giving 25.6%, 15.5% and 19.0% in the same row; (c) a typo in the percentage, which is the most likely explanation of a 0.05 point gap. The paper does not state a rounding rule, so the check uses both half-up and half-even rounding, and the printed value fails under both.

For the text p value, the alternatives were: (a) the text refers to a different model, for example one without hospitalization, which the paper says was run but does not print; (b) a transcription difference between text and table. The paper states that the Table 6 footnote model applies to the physical activity arm. The sealed check therefore assumes the text cites Table 6, which is what the paragraph states.

For the overall p value, the Abstract sentence quotes HR 0.23 (0.10 to 0.52) and P = 0.001 for the top quartile, which is the Table 6 accelerometry row, so the two values describe the same test.

The passing checks were tested against the same rounding rule and show no disagreement. The chi-square p values were recomputed as uncorrected Pearson tests because the paper names only a chi-square test; Yates and Fisher forms apply only to 2 by 2 tables, and none of these tables is 2 by 2.

The unsealed items are listed above with their reasons. The dose threshold of 48 minutes is the item most likely to need reviewer judgment, because it appears in the abstract and conclusion and conflicts with the 43-minute quartile cut in the table footnote.

## Limitations & Scope of Verdict

The verdict rests on printed summary tables and text. No individual-level data were retrieved, so mixed-effects and Cox model outputs were not refitted. The supplementary files were not retrieved; the statement that the time-dependent Cox model and mixed models include specific covariates is taken from the Methods text. The software used for the Cox models is not named, so the Wald test of the hazard ratios is assumed. Figure values were not read as images. The one-way ANOVA p values cannot be sealed because F is not printed, and their derived bounds are wide. The three sealed mismatches are small, do not change any printed significance decision, and are reported as rounding or transcription discrepancies. The overall verdict is FINDING_CONFIRMED on the basis of the sealed checks listed above. Other kernel checks were not run where the paper prints no statistic to bind.
