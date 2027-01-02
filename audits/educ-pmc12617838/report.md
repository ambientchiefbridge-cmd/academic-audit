# Audit Report: Effect of functional badminton games on basic motor skills and sensory integration in 5-6-year-old preschool children: A randomised controlled trial

- Work ID: `educ-pmc12617838`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0335928`
- PMCID: `PMC12617838`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML of PMC12617838 (source `pmc_pmc12617838`, SHA-256 `7836d8a43a25c9cc52a725470e2ca25b705871f4ca814c001d4a23fadf5f7dd7`, retrieved from the NCBI E-utilities endpoint). The article reports a randomised controlled trial of functional badminton games in preschool children aged 5 to 6 years. The text states that "sixty children aged 5–6 years were recruited" and that there were "30 participants each randomly assigned to the control and experimental groups". The Methods give the intervention period as "from September 6 to December 6, 2023", which is 91 days, or 13 weeks, while the same sections describe a 12-week intervention (computed from the printed dates). Outcomes were basic motor skills, measured with the Test of Gross Motor Development, Third Edition (TGMD-3), and sensory integration, measured with a 58-item scale completed by parents.

The audit covers the article text and all ten printed tables. The figure images were not read. Supplementary files S1 and S2 (XLSX) were not downloaded, so no individual-level values were examined, and S3 (project proposal) and S4 (CONSORT checklist) were not downloaded. Every number below is either printed in the article, derived from printed values by the stated arithmetic, or read from the cached text.

## Audited Claims & Verbatim Quotes

The Methods state the tests used: "within-group differences were analyzed using paired-sample t-tests, while between-group differences were assessed with independent-sample t-tests", and the Bonferroni-adjusted threshold: "resulting in a significance threshold of P < 0.0167" (Section 2.2.5). The between-group comparisons in Tables 3 and 10 are therefore independent-sample tests with 30 and 30 children, which gives 58 degrees of freedom. The within-group comparisons in Tables 4 to 9 are paired-sample tests with 29 degrees of freedom.

The abstract states that the experimental group "achieved significantly greater improvements in locomotor subtest, ball skills subtest, and vestibular function" (P < 0.0167). Table 10 prints the vestibular function row as "58.97 ± 6.66" for the control group and "60.53 ± 5.93" for the experimental group, with t = 4.592 and P < .001. The same article's Section 4.3 discusses the sensory integration results.

For the ball skills subtest, the Results text gives "ball skills subtest (P < 0.01, d = 2.18)". Table 10 prints the control value as "39.37 ± 4.27". Table 5 prints the control post-test ball skills value as "77.73 ± 5.98" for the same group and time point. Table 3 prints the control pre-test two-hand strike as "7.72 ± 1.23" with t = 5.757, and Table 5 prints the control pre-test two-hand strike as "7.26 ± 1.22". These pairs are examined below.

## Deterministic Forensic Verification

**Table 3 (independent-sample baseline comparisons, df 58).** 26 rows were run. The kernel reproduced 5 rows within its rounding tolerance. 20 rows are sealed as MINOR_NHST_DRIFT, because the printed P value differs from the P value recomputed from the printed t at 58 degrees of freedom. One further row (standing long jump) reproduces only under Welch's degrees of freedom and is not sealed (see the Falsification section).

**Table 10 (independent-sample comparisons after the intervention, df 58).** 26 rows were run. The kernel reproduced 23 rows within tolerance. Three rows (skip, slide and overhand throw) miss at 58 degrees of freedom but reproduce under Welch's unequal-variance degrees of freedom, so they are not sealed. No Table 10 row is sealed.

**Paired-sample comparisons (Tables 4 to 9, df 29).** 52 rows were run. The kernel reproduced 52 of them within tolerance. These rows produce no finding.

**Cross-table values (claim_consistency, mode matched).** Eleven pairs of values for the same group, time point and endpoint differ by more than the two half-units of their printed precision, and are sealed as CLAIM_CONSISTENCY_MISMATCH: control post-test ball skills (77.73 in Table 5, 39.37 in Table 10); control post-test run (7.43 and 7.34); control post-test overhand throw (7.39 in Table 5, 7.43 in Table 10); control post-test locomotor subtest (38.36 and 38.17); control pre-test two-hand strike (7.72 in Table 3, 7.26 in Table 5); control pre-test kick (7.27 and 6.50); control pre-test ball skills (36.23 and 36.33); control pre-test overhand throw (6.07 and 6.10); control pre-test sit-and-reach (9.47 in Table 3, 9.38 in Table 4); experimental pre-test sit-and-reach (9.37 in Table 3, 9.53 in Table 7); and experimental pre-test balance beam (7.08 in Table 3, 6.70 in Table 7). The experimental horizontal jump pair (7.0 in Table 8, 7.03 in Table 10) agrees at the one-decimal precision of the first value and is not sealed. Every mean in Tables 3 and 10 was compared with its second copy in Tables 4 to 9 (104 pairs); the other 93 agree within rounding.

**Cross-table standard deviations (claim_consistency, mode matched).** The same 104 pairs were compared for their standard deviations, and eight differ by more than the two half-units: control post-test ball skills (5.98 in Table 5, 4.27 in Table 10), overhand throw (0.91 and 0.89), locomotor subtest (4.04 and 4.3) and horizontal jump (1.33 and 1.36); control pre-test kick (1.23 in Table 3, 1.00 in Table 5), overhand throw (1.59 and 1.64) and sit-and-reach (5.05 in Table 3, 5.11 in Table 4); and experimental pre-test balance beam (3.45 in Table 3, 2.79 in Table 7). Seven of the eight sit in rows whose means also differ.

**GRIM (n = 30).** The TGMD-3 means and subtotals printed with two decimals in Tables 3, 5, 8 and 10 number 112 values, and the sensory integration means in Tables 3, 6, 9 and 10 number 28. Of these 140 values, 125 are attainable as a mean of 30 integer totals and 15 are not. The 15 are sealed as ARITHMETIC_IMPOSSIBILITY:

- Table 5, control pre-test: slide (6.76), underhand throw (5.36) and two-hand strike (7.26).
- Table 5, control post-test: gallop (4.86), locomotor subtest (38.36), overhand throw (7.39), two-hand catch (4.36), one-hand dribble (4.46) and two-hand strike (5.66).
- Table 6, control group: pre-test vestibular function (57.56) and tactile defensiveness (85.76); post-test vestibular function (58.96) and learning ability (33.06).
- Table 3, control two-hand strike (7.72), and Table 10, control run (7.34).

Twelve of the 15 equal an attainable mean ending in two-thirds that was cut at two decimals instead of rounded: for example 203/30 = 6.7667 is printed as 6.76 in Table 5 and as 6.77 in Table 3. For those 12 the discrepancy is 0.01 and is consistent with truncation. The other three (7.39, 7.34 and 7.72) are not reproduced by rounding or by truncation.

**Means against t values (no kernel).** For 25 of the 52 rows in Tables 3 and 10, the printed t lies outside the range implied by the printed means and SDs, using independent-sample arithmetic with 30 children per arm and the rounding of every printed mean and SD. No kernel in the gate tests a t value against summary statistics, so these rows are unsealed discrepancies. The rows are:

- BMI (kg/m2) (Table 3): printed t 0.334, recomputed 0.387 from the printed means and SDs (rounding range 0.358 to 0.416).
- sit-and-reach test (cm) (Table 3): printed t 0.102, recomputed 0.08 from the printed means and SDs (rounding range 0.072 to 0.089).
- Balance beam walking test (s) (Table 3): printed t -0.703, recomputed 0.796 from the printed means and SDs (rounding range 0.783 to 0.809).
- standing long jump test(cm) (Table 3): printed t 0.195, recomputed 0.189 from the printed means and SDs (rounding range 0.187 to 0.191).
- Run (Table 3): printed t 1.007, recomputed 1.141 from the printed means and SDs (rounding range 1.108 to 1.173).
- Skip (Table 3): printed t -0.674, recomputed 0.618 from the printed means and SDs (rounding range 0.596 to 0.64).
- Slide (Table 3): printed t 1.72, recomputed 1.17 from the printed means and SDs (rounding range 1.15 to 1.191).
- Gallop (Table 3): printed t 1.072, recomputed 1.19 from the printed means and SDs (rounding range 1.169 to 1.211).
- Locomotor Subtest (Table 3): printed t 1.138, recomputed 1.208 from the printed means and SDs (rounding range 1.201 to 1.215).
- Underhand Throw (Table 3): printed t 0.158, recomputed 0.187 from the printed means and SDs (rounding range 0.159 to 0.214).
- Two-hand Catch (Table 3): printed t -0.828, recomputed 0.706 from the printed means and SDs (rounding range 0.668 to 0.745).
- Forehand Strike of a Ball (Table 3): printed t 1.406, recomputed 1.297 from the printed means and SDs (rounding range 1.271 to 1.323).
- Two-hand Strike of a Stationary Ball (Table 3): printed t 5.757, recomputed 6.787 from the printed means and SDs (rounding range 6.738 to 6.836).
- Kick a Stationary Ball (Table 3): printed t 3.052, recomputed 4.9 from the printed means and SDs (rounding range 4.862 to 4.939).
- Ball Skills Subtest (Table 3): printed t 4.372, recomputed 4.007 from the printed means and SDs (rounding range 3.993 to 4.022).
- Vestibular Function (Table 3): printed t 1.503, recomputed 1.303 from the printed means and SDs (rounding range 1.296 to 1.31).
- tactile defensiveness (Table 3): printed t 1.072, recomputed 0.61 from the printed means and SDs (rounding range 0.606 to 0.614).
- Proprioception (Table 3): printed t 1.185, recomputed 0.909 from the printed means and SDs (rounding range 0.902 to 0.915).
- Learning ability (Table 3): printed t 0.419, recomputed 0.38 from the printed means and SDs (rounding range 0.371 to 0.389).
- Run (Table 10): printed t 1.45, recomputed 1.897 from the printed means and SDs (rounding range 1.837 to 1.958).
- Locomotor Subtest (Table 10): printed t 2.978, recomputed 3.074 from the printed means and SDs (rounding range 3.044 to 3.105).
- Vestibular Function (Table 10): printed t 4.592, recomputed 0.958 from the printed means and SDs (rounding range 0.951 to 0.965).
- tactile defensiveness (Table 10): printed t 2.485, recomputed 1.083 from the printed means and SDs (rounding range 1.063 to 1.104).
- Proprioception (Table 10): printed t 2.085, recomputed 0.105 from the printed means and SDs (rounding range 0.098 to 0.111).
- Learning ability (Table 10): printed t 1.881, recomputed 1.3 from the printed means and SDs (rounding range 1.29 to 1.31).

The largest gap is the Table 10 vestibular function row: the printed t of 4.592 (the row the abstract's P < 0.0167 claim rests on) compares with a recomputed 0.958, which gives P = 0.342 at 58 degrees of freedom. The Table 3 two-hand strike shows a smaller but similar gap (printed 5.757, recomputed 6.787). This row bears on the abstract's vestibular claim and is the most consequential unsealed discrepancy in this bundle.

**Ball skills subtotals (no kernel).** Linear sums of printed item means do not match printed subtotals in three places: Table 3 control group, items sum to 37.46 against a printed subtotal of 36.23; Table 5 control pre-test, items sum to 36.25 against 36.33; and Table 5 control post-test, items sum to 39.3 against 77.73. The experimental post-test in Table 8 sums to 48.54 against 48.53, which is within rounding. No kernel mode tests linear sums of means, so these are unsealed.

**Other unsealed items.** The intervention dates in the Methods span 91 days, which does not match the 12-week intervention the same article describes. Cronbach's alpha coefficients in Table 2 were not tested, because no kernel mode applies to reliability coefficients from the printed item counts. The precheck screen flagged the distribution of 371 printed decimal tokens (last-digit counts 0:62, 1:15, 2:32, 3:83, 4:24, 5:12, 6:37, 7:65, 8:19, 9:22). Means of 30 integer totals rounded to two decimals can only end in 0, 3 or 7, which accounts for much of the skew, and the synthetic-data kernel requires individual-level values that are not printed. No single printed value was sealed on this basis.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each of the 20 sealed Table 3 P values, the counterfactual is the two-tailed P from the printed t at 58 degrees of freedom. Rounding the printed t by half a unit in its third decimal moves that P by at most 0.0008, so each recomputed interval is narrow. The largest gap between a printed P and its recomputed value is 0.0057 (Vestibular Function: printed 0.144, recomputed 0.1383). The printed-to-recomputed ratio runs from 1.001 to 1.459; the largest ratio is the kick row (printed 0.005, recomputed 0.0034). Because the ratio is not constant, a single multiplicity factor cannot reproduce the printed values. No sealed row changes its side of the 0.05 threshold (0 changes). The largest recomputed P among the sealed rows is 0.875 (underhand throw, printed 0.876).

Under 29 degrees of freedom, 20 of the 20 sealed rows reproduce their printed P values within rounding. The Methods name independent-sample tests for these comparisons, so 29 degrees of freedom is not the stated test. Under Welch degrees of freedom, 0 of the 20 sealed rows reproduce. The sealed discrepancies therefore do not depend on the choice between pooled and unequal-variance tests.

For the matched pairs, the reconciling value is the other printed value. The control post-test ball skills value of 77.73 in Table 5 is inconsistent with that table's own item means, which sum to 39.30 and agree with the 39.37 printed in Table 10. For the sealed GRIM values, none of the integer-total means at n = 30 lies within the rounding range of the printed value, as the check counterfactuals record. Twelve of the 15 would be reproduced if the means had been truncated instead of rounded, a practice the article does not state and that Tables 3 and 10 do not follow. Printed t values of Table 10 that rest on summary statistics (vestibular function, tactile defensiveness and proprioception) are unsealed, and their recomputed values are given above.

## Falsification Checks & Alternative Explanations

The following alternatives were tested before sealing. (1) Degrees of freedom: 29 reproduces every sealed Table 3 row, as stated above, and is the value a paired test on 30 pairs would use. The Methods name independent-sample tests for between-group comparisons, which rules out the paired degrees of freedom for these rows, so the sealed findings are kept. (2) Welch's correction: Welch degrees of freedom for the Table 3 rows lie between 44.5 and 58.0. None of the twenty sealed rows reproduces under them. Three Table 10 rows (skip, slide and overhand throw) and the Table 3 standing long jump do reproduce, and they are unsealed because the variance assumption is not stated. (3) Multiplicity: the threshold of P < 0.0167 equals 0.05 divided by three. A factor of three does not reproduce the sealed values, because the ratios range from 1.001 to 1.459.

(4) Rounding: the sealed P values lie outside the interval produced by rounding their printed t and P values, and each sealed GRIM mean lies outside the rounding range of every attainable mean at n = 30. (5) Half-point scores: the Methods say that each item was administered twice. If the two trials were averaged, half-point totals would be possible and 7.72 would be attainable (463/60 = 7.7167); the other ten TGMD-3 values would still fail. Averaging is ruled out by the printed data, because an averaged item score could not exceed the 3 to 5 criteria per item, while the printed item means reach 7.93. For the sensory scale, items are rated 1 to 5 and the domain means lie between 32 and 93, so the scores are totals over items. (6) Sample size: the printed tables give N = 30 per arm (Tables 4, 5 and 7 state "N = 30", and Table 3 states "n = 30" in its header). The Methods report a sample-size calculation of 28 per group and recruitment of 30 per group "to account for potential attrition". The cached text reports no post-test dropout, so the n = 30 values are used.

(7) Figures and supplements: the figure images and supplementary XLSX files were not read or downloaded. A different denominator in those files could change the GRIM results, but the printed tables give n = 30 directly.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on 54 sealed checks: 20 nhst checks, 19 claim_consistency checks (11 means and 8 standard deviations) and 15 grim checks. The verdict rests on printed values in the cached JATS text and tables. No raw data, supplementary workbook or figure image was examined. The headline impact is recorded as unclear. Nothing in this report establishes the cause of any discrepancy. The sealed checks show that printed values disagree with one another or with the stated tests, and the value each should have had cannot be determined from the printed material alone.

The unsealed items are: the 25 Table 3 and Table 10 rows whose printed t disagrees with the printed means and SDs, including the vestibular function row; the three Table 10 rows and one Table 3 row that reproduce only under Welch degrees of freedom; the three ball skills subtotals; the 91-day intervention span; Cronbach's alpha in Table 2; and the terminal-digit screen. Each is listed with its reason in the examination inventory.
