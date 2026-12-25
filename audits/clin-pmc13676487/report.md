# Audit Report: Effects of web platform delivery of a physical activity program for breast cancer survivors: a randomized controlled trial.

- Work ID: `clin-pmc13676487`
- Trial registration: NCT05409664 (ClinicalTrials.gov, registered 6/8/2022, as stated in the paper)

## Target Work & Canonical Source Anchors

The target is a two-arm randomized controlled trial of a 3-month web-delivered physical activity program (webMFT) compared with MVPA Tracking, in 61 breast cancer survivors. The cached source is the PubMed Central JATS full text for PMC13676487 (`pmc_pmc13676487`, jats_xml). Its digest is recorded in `source_snapshot.json`. The analysed sample is 61 women, with 30 in the webMFT arm and 31 in the MVPA Tracking arm. The Results text states that 74 were enrolled, 6 were classified as ineligible after enrolment, and the final randomized sample was 61. The study reports Table 1 (baseline descriptives), Table 2 (coach sample, N = 10), Table 3 (accelerometer MVPA), and Table 4 (secondary outcomes).

## Audited Claims & Verbatim Quotes

Table 1 prints counts with percentages for each arm (N = 30 webMFT, N = 31 MVPA Tracking) and overall (N = 61), together with arm means and SDs. Table 2 prints counts with percentages for the 10 coaches. The verbatim quotes for each printed cell were taken from the cached XML with the routine desk quote tool. Examples are "White/Caucasian 24(80%)", "Chemotherapy 15(50%)", and "Radiation 22(95.7%)".

The abstract states "mean age = 58.10 years [SD = 8.55], 1.40 years post-diagnosis [SD = 0.50], 80% Stage 0–1 cancer" for the 61 survivors. The Results state "Participants were 57.57 years of age on average (SD = 11.73), predominantly White/Caucasian (92%)". They also state "92 (49%) screened eligible and 74 (80%) enrolled", "Six participants (8%) were classified as ineligible post-enrollment, yielding a final randomized sample of 61", and "61 (or 82% of those who screened eligible)".

## Deterministic Forensic Verification

Twenty-three checks were sealed. Eleven are contingency checks on Table 1 (eight passing blocks and three failing rows). Six are contingency checks on Table 2 (all passing). Two are subgroup mean and pooled-SD checks on the Table 1 arm means for age and time since diagnosis (both passing). Two are contingency checks on the participant flow in the Results (both failing), and two are matched claim-consistency checks comparing the abstract with Table 1 (both failing).

Each printed percentage was recomputed as count divided by the printed column N and rounded half-up to the printed decimals. Table 1 has 73 printed percentage cells across its three columns and seven blocks, and Table 2 has 14 cells at N = 10. Of the 73 Table 1 cells, 67 reproduce. The six that do not sit in three rows, and each row is sealed as its own CONTINGENCY_MARGIN_IMPOSSIBILITY check:

1. White/Caucasian, overall column, printed 50 (92%) (chk-3, tier 2). 50/61 = 82.0%. The Results text repeats 92%. The printed count is consistent with 24 + 26 = 50, so the percentage is the value that does not reproduce.
2. Chemotherapy, MVPA and overall columns, printed 14 (46.7%) and 29 (48.3%) (chk-10, tier 2). 14/31 = 45.2% and 29/61 = 47.5%. The printed values reproduce only with denominators 30 and 60, and the paper states no other denominator.
3. Radiation, all three columns, printed 22 (95.7%), 21 (100%) and 43 (97.7%) (chk-11, tier 2). 22/30 = 73.3%, 21/31 = 67.7%, and 43/61 = 70.5%. The printed values reproduce only with denominators 23, 21 and 44. None of those is a printed group size.

The passing Table 1 blocks are gender (chk-1), race excluding White/Caucasian (chk-2), ethnicity (chk-4), education (chk-5), employment (chk-6), cancer stage (chk-7), surgery (chk-8) and the hormone therapy row (chk-9). The Table 2 blocks are checked in chk-12 to chk-17.

The arm means and SDs for age (30 at 58.10 with SD 8.55 and 31 at 57.06 with SD 14.29) give a weighted mean of 57.57 and a pooled SD of 11.73. Both match the printed overall values (chk-18). The time-since-diagnosis arm means (1.40 and 1.35) give a weighted mean of 1.3746, which is inside the 2 x 0.005 allowance of the printed 1.38 (chk-19).

The Results sentence "Of those, 92 (49%) screened eligible" was checked against the stated 190 screened (chk-20). 92/190 = 48.4%, which rounds to 48%. The printed 49% reproduces only at denominator 189. It is sealed as tier 3.

The Results also describe "a final randomized sample of 61 (or 82% of those who screened eligible)". The number who screened eligible is printed as 92, and 61/92 = 66.3% (chk-23, tier 2). The printed 82% equals 61/74 = 82.4%, the share of those who enrolled.

The abstract states a mean age of 58.10 and time since diagnosis of 1.40 for the 61 survivors. The Table 1 overall column prints 57.57 and 1.38. The abstract values match the webMFT column. Both abstract values were checked with matched claim-consistency comparisons (chk-21 and chk-22). chk-21 has a gap of 0.53 years, and chk-22 has a gap of 0.02 years.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed Table 1 rows, the printed values are reproduced by these alternatives, which are stated in the report but not used to clear the rows:

- Chemotherapy MVPA: the printed 46.7% is 14/30, and the overall 48.3% is 29/60. A single participant fewer in the denominator for each of these two cells reproduces the printed values. The Table 1 footnote defines the cell format ("N (%) for categorical variables; mean(standard deviation) for continuous variables") and gives no missing-data denominator for these cells.
- Radiation: the three printed values require denominators of 23, 21 and 44 for the webMFT, MVPA and overall columns, against printed sizes of 30, 31 and 61. The printed 100% for the MVPA column is 21/21, and 21 is not a printed group size.
- White/Caucasian overall: no integer denominator rounds to 92% for a count of 50. The value would need a denominator of about 54.3, and 54 gives 92.6%.

For the Results sentence, the printed 49% of 190 is reproduced at 189 (92/189 = 48.7%). The text states 190 screened, so this alternative is not treated as benign. For the 82%, the enrolled denominator of 74 reproduces the value, but the sentence names those who screened eligible, and the text prints that number as 92.

For the abstract age, the printed 58.10 and the webMFT column are identical at two decimals, so the abstract value is the arm mean rather than an overall mean. The gap to the overall 57.57 is 0.53. For the abstract time, the printed 1.40 is the webMFT column value, and the overall 1.38 differs by 0.02.

The sensitivity of each sealed row to printed precision is bounded by half a unit of the last printed decimal. Every sealed Table 1 gap exceeds that bound. The gaps between printed and recomputed values are 10.0 percentage points for White/Caucasian, 0.8 to 1.5 points for the chemotherapy cells, and 22.4 to 32.3 points for the radiation cells.

## Falsification Checks & Alternative Explanations

The Table 1 footnote gives no missing-data denominator, so no stated denominator change explains the failing cells.

Passing-cell rows were tested for the same arithmetic. The rows of Table 2 reproduce at N = 10. The subgroup checks (age and time since diagnosis) use raw arm means with printed sizes, so they count as substantive checks.

Text and table statements that were checked but not sealed are these:

- "80% Stage 0–1 cancer" in the abstract. The overall stage 0 and 1 counts (7 and 40) give 47/61 = 77.0%. The 80% matches the webMFT column (24/30 = 80.0%). No printed overall percentage exists for matched comparison.
- "Six participants (8%) ... yielding a final randomized sample of 61" from 74 enrolled. 74 - 6 = 68, not 61. The paper does not name any other exclusion. "Six" is printed as a word, so it cannot be bound to a numeric input, and the flow check was not sealed.
- "90% had at least some college level education". Counting some college, associate, bachelor's and graduate degrees gives 55/61 = 90.2%. Adding the one vocational/trade school participant gives 56/61 = 91.8%. The reading is not fixed by the paper.
- Table 4 QOL, b = 1.56 (SE 0.77), p = 0.04. t = 2.03. The two-sided p is 0.0475 at df 57 and 0.0454 at df 100, which round to 0.05. The printed 0.04 reproduces only at df of roughly 110 or more. The model df is not stated, so the value is not deterministic. The computed p is near the 0.05 threshold, so the printed significance depends on the unstated df.
- Table 4 symptom index, b = 0.48 (SE 1.09), p = 0.65. t = 0.44. The two-sided p is 0.6606 to 0.6644 for df 20 to 100, which rounds to 0.66. The printed 0.65 needs t at the upper rounding edge of the printed b and SE with large df. The model df is not stated, so this is not sealed. The significance decision (p > 0.05) does not change.
- Table 3 MVPA, b = -22.84 (SE 16.99), p = .18. No CI or t statistic is printed. The printed p is consistent with t = -1.34 for df 50 to 60 (two-sided p 0.1839 to 0.1849). The unadjusted 12-week change difference from the printed arm values is 23.39 with the opposite sign, and the adjustment and sign convention are not stated, so the printed b is not reproduced.
- Table 4 mood, fatigue and physical functioning p values. These are consistent for a range of df. Beta and SE alone do not give a substantive check.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 values, the arm-mean recombination for age and time since diagnosis, the two participant-flow percentages, and the abstract's age and time values against Table 1. It does not verify the regression results in Tables 3 and 4, because the printed values do not include CIs or t statistics, and the model degrees of freedom are not stated. The supplement was not available. Figure values were not recomputed. The sealed discrepancies are descriptive, and none changes the paper's between-group conclusions. The sample is small (N = 61), and the descriptive percentages are sensitive to a single participant in the denominator.
