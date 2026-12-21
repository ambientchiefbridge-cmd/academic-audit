# Audit Report: Electrocardiographic criteria for silent myocardial infarction: Impact of different definitions on detection rates and prognostic significance in the atherosclerosis risk in communities (ARIC) study: A comparison with evolving bundle branch blocks.

- Work ID: `nutr-pmc13493133`
- Track: `nutrition-epi`
- DOI: `10.1016/j.jelectrocard.2025.154174`
- PMCID: `PMC13493133`
- Journal: Journal of electrocardiology

## Target Work & Canonical Source Anchors

- `pmc_pmc13493133` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13493133&retmode=xml` (SHA-256: `e542f08c11dac8809e482da64a5d4ace1a44402f1cd918c1be2557d3adc7d8c0`)

The paper is a community-cohort analysis from the ARIC study. After the exclusions listed in its Methods, 9,188 participants remain. Six Minnesota Code ECG criteria define a silent myocardial infarction (SMI) at visits 2 to 4, and Cox proportional hazards models relate SMI to later fatal or non-fatal MI after visit 4. The JATS source contains two tables: Table 1 gives baseline characteristics split by each criterion, and Table 2 gives SMI prevalence, incidence rates and hazard ratios (HRs) for three nested models. It also contains six figures. The figures were not read, and no value in this report comes from a figure. Precheck found no trial registration numbers, no supplement files, no linked code and no retraction or PubPeer notice. The reference-integrity lookup returned HTTP 429 and checked zero references, so citation integrity was not assessed.

Printed values are taken from the JATS text. Values marked "derived" were computed by me from printed values in Python.

Row accounting: Table 1 has six criterion splits, each with a Yes row group and a No row group. Table 2 has 18 HR cells (three models by six criteria). Four of those cells print an exact p-value: Crude evolving BBB (0.055), Model 1 evolving BBB (0.181), Model 2 serial Q-wave changes (0.002) and Model 2 evolving BBB (0.245). The other 14 print p as less than 0.001. I ran three kernel checks and sealed two: the HR interval-and-p checks on the Model 2 rows that print exact p-values. The third (the Table 1 African American row, expanded serial Q-wave column) fails arithmetically but reads as a two-cell transposition, so it was removed from the checks and is reported as an uncounted discrepancy. The Table 2 percentages were reproduced by hand and are summarized below. Two of the four exact-p cells were not counted (see the falsification section), and the 14 cells printed as less than 0.001 were limited to point-estimate and interval-midpoint checks and were not counted.

## Audited Claims & Verbatim Quotes

Table 1, African American row, which is the subject of the uncounted transposition discrepancy. Verbatim from the JATS table: "Afro-American 21.2 % 20.3 % 20.5 % 20.3 % 22.0 % 20.3 % 20.3 % 22.0 % 36.2 % 19.2 % * 23.2 % 20.3 % Female". The columns in order are the six criteria, each with Yes then No. The expanded serial Q-wave column (Yes n = 57, No n = 9131) therefore carries 20.3 % in the Yes row and 22.0 % in the No row. The header that gives these counts reads "Yes ( n = 57) No ( n = 9131)" in the same table.

Results, verbatim: "This analysis included 9188 participants (age at 4th ARIC visit was 62.6 (± 5.7) years, 56.9 % women, and 20.3 % African American)."

Methods flow, verbatim: "After all exclusions, 9188 remained and were included in the analysis." The exclusions listed just before it are 136, 3775, 429, 277, 1706 and 386.

Table 2, SMI prevalence row, verbatim: "SMI Present 3.9 %( n = 361) 3.2 % ( n = 295) 0.6 % ( n = 54) 0.6 % ( n = 57) 7.0 % ( n = 639) 0.8 %(n = 75)".

Table 2, Model 2 HR row, verbatim: "Model 2 1.70 (1.34-2.15) <0.001 1.65 (1.27-2.14) <0.001 2.20 (1.33-3.63) 0.002 2.53 (1.60-4.01) <0.001 1.63 (1.33-1.97) <0.001 1.39 (0.80-2.40) 0.245".

## Deterministic Forensic Verification

Check 1 (run, not sealed). Kind: subgroup weighted-mean conservation applied to the African American share, with the two rows of the expanded serial Q-wave column as subgroups (n = 57 at 20.3; n = 9131 at 22.0) and the cohort total (n = 9188, 20.3 %). Kernel result: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, implied weighted mean 21.989 against the printed 20.3. Swapping the two printed cells gives 20.31 % (derived), which reconciles. The adjacent standard serial Q-wave column (Yes n = 54, No n = 9134) prints Yes 22.0 % and No 20.3 %, the swapped pattern. A two-cell transposition that the other cells contradict is typo-level transcription, so this row is reported and not counted.

Check 2 (sealed). Model 2, serial Q-wave changes: HR 2.20 (1.33 to 3.63), p = 0.002, run through the log-ratio interval mode (`log_ratio_ci_midpoint`) on printed values only. Kernel result: REPRODUCED_CLEAN. The printed HR is the geometric midpoint of the interval to rounding, and the interval excludes 1, which agrees with p below 0.05. This mode tests the midpoint and the interval-to-p decision, not the size of p. By hand, from the printed interval, the normal-theory standard error is 0.2563 on the log scale (derived; beta = ln 2.20 = 0.7885), the Wald p is 0.0021 (derived), and the rounding-propagated range is 0.0019 to 0.0023, which contains the printed 0.002.

Check 3 (sealed). Model 2, evolving BBB: HR 1.39 (0.80 to 2.40), p = 0.245, run through the same mode on printed values. Kernel result: REPRODUCED_CLEAN. The geometric midpoint of the interval is 1.386 (derived), which rounds to the printed 1.39, and the interval includes 1, which agrees with p above 0.05. By hand, the normal-theory standard error is 0.2803 (derived), the Wald p is 0.240 (derived), and the rounding-propagated range is 0.231 to 0.249, which contains the printed 0.245.

Binding note. The validator cannot bind an upper bound that the source prints after a hyphen, because the hyphen blocks the token match. For both HR checks the upper bounds (3.63 and 2.40) are therefore unbound. They are verified only by reading the printed interval in the quoted table row. The lower bounds, HRs and p-values are bound to exact tokens.

Derived checks on the Table 2 prevalence row. Each SMI-present percentage equals its printed count divided by 9188, rounded to one decimal: 361 gives 3.9, 295 gives 3.2, 54 gives 0.6, 57 gives 0.6, 639 gives 7.0 and 75 gives 0.8. Each Table 1 criterion column has Yes plus No equal to 9188. These reproduce. They support 9188 as the analysis denominator. With 9083 as the denominator, 361 would give 4.0 %, which does not match the printed 3.9 %.

Derived rate check on Table 2. Each incidence rate, with its printed SMI-present count taken as the event count, implies a person-time between about 81,800 and 82,600 (for example 361 divided by 4.39 per 1000 gives about 82,200). The person-time is not printed, so this agreement is consistent with a shared denominator but does not verify it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Mechanism. Each criterion column in Table 1 splits the same 9,188 participants into Yes and No groups. For the African American share, five of the six columns reconcile with the printed 20.3 % when their two rows are weighted by printed n. Derived overall shares are 20.34, 20.31, 20.31, 20.38 and 20.32 %. The expanded serial Q-wave column gives 21.99 % (derived). Because the printed Yes-row share is 20.3 %, the overall figure can only reproduce 20.3 % if the No-row share is about 20.30 % (derived: (0.203 x 9188 - 0.203 x 57) / 9131). The No-row value that is printed, 22.0 %, is the only printed quantity that does not fit.

Sensitivity. The rounding allowance on each printed share is 0.05 points, which moves the implied overall only between 21.94 and 22.04 % (derived). No rounding allowance closes the gap, and no single-digit change to 22.0 does. A transposition of the two printed row values (Yes 22.0 %, No 20.3 %) gives an implied overall of 20.31 % (derived), and that is the pattern printed in the adjacent standard serial Q-wave column. The row is therefore treated as a likely transposition and not counted.

Counterfactual for Check 2 and Check 3. The printed HR for Model 2 serial Q-wave changes (2.20) and for Model 2 evolving BBB (1.39) are both consistent with their printed intervals and p-values. No counterfactual value is needed for either.

## Falsification Checks & Alternative Explanations

Benign alternatives for Check 1, rerun against the same kernel:

1. Denominator. The subgroup weights come from the printed row n values. Replacing the total with the flow-implied 9,083 would not change the weights, and the weighted mean stays at 21.99 %. The check still fails.
2. Averaging scheme. An unweighted mean of the two printed row shares gives 21.15 %, which still fails against 20.3 % with a 0.05 allowance.
3. Missing race data. The paper does not disclose missing race counts. Five of the six columns reconcile to 20.3 % on the same cohort total, which argues against column-specific missingness. Under any reweighting of the two rows, the overall must lie between the two row shares, so 20.3 % requires the No-row share to be close to 20.3 %.
4. Transposition of the two printed row values. This reading passes the kernel (20.31 %, derived) and matches the adjacent column's printed pattern. A two-cell transposition is typo-level transcription, which the routine does not count as a finding.

Because alternative 4 reconciles the row, Check 1 was removed from the sealed checks.

Discrepancies that were not counted toward the verdict. Each is listed with the numbers that support it.

a. Table 1, female share, expanded serial Q-wave column. The No row prints 57.6 % of 8549 in the serial Q-wave or ST/T column (the fifth criterion, with Yes n = 639 at 55.9 %). The implied overall share is 57.48 % (derived), against 56.9 % printed in the Results. Changing the 57.6 to 57.0 gives 56.93 % (derived), which reconciles. This single-digit change closes the gap, so it reads as a single-cell typo.

b. Table 1, female share, other columns. The five other columns imply overall shares of 56.94, 57.05, 56.78, 56.76 and 56.77 % (derived). The spread against 56.9 % is 0.15 points or less. These are inside the 0.2-point band and were not counted.

c. Table 1, mean age. The six columns imply overall means from 62.59 to 62.72 years (derived), against 62.6 years printed in the Results. The largest deviation is 0.12 years, inside the 0.2-point band.

d. Table 1, BMI and cholesterol. No overall values are printed. The implied overall means span 28.60 to 28.66 kg/m2 and 201.37 to 201.46 mg/dL (derived). The spreads are small and were not counted.

e. Table 1, Yes-row female percentages do not reproduce as integer counts for five of six columns (for example 40.8 % of 361, 37.4 % of 295, 35.7 % of 54, 33.9 % of 57 and 53.7 % of 75). GRIM-type checks at n of at least 10 with one decimal are not substantive under the runbook, so these rows are listed only.

f. Table 2, incidence rate for serial Q-wave changes (standard): printed as "0.66 (0.49-0.0.86)". The upper bound is malformed. I read it as 0.86 and did not count it.

g. Table 2, Crude and Model 1 evolving BBB. The printed p-values (0.055 and 0.181) do not reproduce from the printed intervals under a symmetric Wald interval, which gives 0.036 and 0.155 (derived). The printed intervals are asymmetric on the log scale: for the Crude row, the log-scale distance from the HR to the lower bound is 0.598 and to the upper bound 0.501. The Model 1 row shows 0.597 and 0.501. The same pattern, with the lower distance larger, appears in most Crude and Model 1 rows. The paper does not state the interval or test method. A profile-likelihood or score-based interval would be asymmetric and could give these p-values, so I did not count these two p-values. The same asymmetry explains why interval midpoints differ from the printed HRs in these rows (for example, the Crude evolving BBB geometric midpoint is 1.71 against a printed 1.80, derived).

h. Table 2, the 14 cells printed as less than 0.001 were checked only for point-estimate containment and interval midpoint. Model 2 values for standard MI (1.70) and only major Q-wave (1.65) reproduce their interval midpoints to within 0.01 (derived). These cells were not counted.

i. Methods flow, a count-only sum. The six listed exclusions total 6,709 (derived), and 15,792 minus 6,709 is 9,083, not the printed 9,188 (a gap of 105, derived). No single-digit change to any listed exclusion closes the gap. The Table 2 percentages reproduce only with 9,188, as shown above, which supports 9,188 as the analysed sample. The most likely explanation is that some exclusion categories overlap and that the Methods do not say they are mutually exclusive. This is a count-only sum, so it was not counted.

j. Table 2 footnote and Methods differ on Model 2 covariates. The footnote lists HDL and omits study field center. The Methods list study field center and omit HDL. Not counted, as this is a text-to-text inconsistency.

k. Abstract and Results differ. The abstract reports 9188 participants with 57.4 % women, 20 % black and age 62.6 +/- 6.0 years. The Results report 56.9 % women, 20.3 % African American and age 62.6 +/- 5.7 years. Not counted.

l. The Table 2 person-time consistency noted above is consistent but not verified, because person-time is not printed.

## Limitations & Scope of Verdict

The audit used the JATS text only. The six figures were not read, no supplement was available, and no raw data were available. All sealed checks depend only on printed values. Only two checks were sealed; they are the only substantive tests in the paper that the kernel could apply to printed exact p-values without assuming a test method. The Crude and Model 1 evolving BBB p-values do not reproduce under a symmetric Wald interval (item g) and are not counted. The 14 cells printed as less than 0.001 could not be tested beyond containment. The overall verdict is REPRODUCED_CLEAN on the two Model 2 HR checks. The Table 1 African American cell pair is reported as a likely transposition and not counted. Citation integrity was not assessed. No statement in this report concerns intent or the conduct of the authors. It describes printed numbers and their arithmetic only.
