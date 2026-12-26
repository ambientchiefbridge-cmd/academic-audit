# Audit Report: Cannabidiol in Anorexia Nervosa: A Double-Blind Randomized Placebo Controlled Pilot Study to Test Safety, Pharmacokinetics, and Symptom Change.

- Work ID: `clin-pmc13326766`
- Track: `clinical-trials`
- DOI: `10.1002/eat.70034`
- PMCID: `PMC13326766`
- Journal: The International journal of eating disorders

## Target Work & Canonical Source Anchors

The canonical sources are the PMC JATS XML for PMC13326766 (`pmc_pmc13326766`, SHA-256 `d06a069826aea179929893e51c1333ddfef07d37a4fc5ed336bb06d1c9264794`) and the ClinicalTrials.gov record NCT04878627 (`ctgov_nct04878627`, SHA-256 `d2a0812a8c6a73e3d6717d7f7c17e5e10361136e67bace2f65a1238c7185ac9a`). The article reports a double-blind, randomised pilot trial of cannabidiol (CBD) against placebo in women with anorexia nervosa or atypical anorexia nervosa. Sixteen participants were allocated to each arm (Table 1 header n = 16 and 16). The Results text states that "a total of 32 participants completed the study" and then that one participant in each arm was discontinued at visit 2. The registry record lists an estimated enrollment of 40 and status active, not recruiting.

## Audited Claims & Verbatim Quotes

Table 1 prints, for five continuous baseline variables, a mean with standard deviation for each arm, a T value and a P-value. The Methods quote the test used: "Chi‐square tests were used for categorical variables, and independent t‐tests for continuous behavioral variables at baseline between groups." The abstract states baseline age of 22.9 ± 2.8 and 22.5 ± 3.5 years and BMI of 20.1 ± 2.5 and 19.4 ± 1.8 kg/m2. Table 2 reports repeated-measures MANCOVA F values with P-values and partial eta-squared. The abstract highlights the BMI group-by-time result, "F = 3.039, p = 0.046, partial η 2 = 0.252". The Methods list the MANCOVA outcomes as STAI, BDI-II, VAS, FCQS, EDE-Q global score and meal consumption, and state that "All other physiological, behavioral, and psychological outcomes were considered secondary or exploratory."

## Deterministic Forensic Verification

Precheck reported two tables, no supplements and one registry record. Leads from the count/percentage and estimate/CI scanners: none. Nine checks were run and sealed: five nhst checks that reproduce and four grim checks that fail.

Four categorical percentages in Table 1 cannot be produced by a whole number of people out of the 16 printed in the column header. They are sealed as ARITHMETIC_IMPOSSIBILITY (tier 2, does_not_affect_headline).

| Row | Arm | Printed | Nearest values with n = 16 (derived) | Fits n = 15 (derived) |
| --- | --- | ---: | --- | --- |
| GAD | CBD | 60% | 56.25% and 62.5% | yes, 9 of 15 |
| PTSD | CBD | 33% | 31.25% and 37.5% | yes, 5 of 15 |
| PTSD | Placebo | 20% | 18.75% and 25% | yes, 3 of 15 |
| Antidepressant | Placebo | 35% | 31.25% and 37.5% | no |

The other categorical percentages in Table 1 fit a whole count out of 16.

Five nhst checks were run, one for each continuous row of Table 1, using the printed T value, the printed P-value, and a derived degrees of freedom of 30 (total N 32 minus 2, derived). The constant 2 in the degrees-of-freedom binding is taken from the study-duration passage ("conducted over 2 years"), as the cell states. All five checks reproduce at three decimals as REPRODUCED_CLEAN: age t = -0.389, P = 0.700 (recomputed two-sided 0.7000); BMI t = -0.928, P = 0.361 (0.3608); education t = -0.189, P = 0.851 (0.8514); EDI-3 drive for thinness t = 1.158, P = 0.256 (0.2560); EDI-3 body dissatisfaction t = 0.921, P = 0.365 (recomputed 0.3644). The last value sits at the boundary of the printed statistic's own rounding: with t in [0.9205, 0.9215], P lies in [0.36414, 0.36465], and 0.36465 rounds to 0.365. The printed P is therefore inside the rounding of the printed t, and the row is not recorded as a discrepancy.

The printed sign of each T value is negative for the age, BMI and education rows where the CBD mean is higher. The sign convention is not stated, so only magnitudes were tested, and the kernel uses the absolute statistic.

Rows run: 5 nhst checks and 4 grim checks. Rows sealed: 9 (5 REPRODUCED_CLEAN, 4 ARITHMETIC_IMPOSSIBILITY). Rows near a threshold: EDI-3 body dissatisfaction (P rounding boundary, described above).

Hand recomputation from the printed means and standard deviations, pooled Student t with 16 and 16 per arm (derived): age 0.357 (range 0.264 to 0.453 at the half-unit bounds of the means and SDs), BMI 1.039 (0.889 to 1.196), education 0.297 (0.145 to 0.458), EDI-3 drive for thinness 1.158 (1.112 to 1.205), EDI-3 body dissatisfaction 0.899 (0.862 to 0.937). Each printed T value lies inside its range. These values were not sealed because no kernel mode converts summary means and standard deviations to a t statistic.

Not sealed, with the reason for each. The chi-square statistics and P-values of the categorical block of Table 1 (referral, diagnosis, medication and race) cannot be tested as printed. The denominators of the tests are not stated, and the test variant is not named beyond "chi-square". Computing the uncorrected and Yates 2 x 2 statistics from 16 and 16 counts reproduces most printed chi-square values only in part; for example the atypical anorexia row prints chi-square 0.713 and P 0.398, while 5 of 16 against 8 of 16 gives uncorrected 1.166 and Yates 0.518 (derived).

The Table 2 MANCOVA F-tests print no degrees of freedom. The BMI row reproduces jointly: F(3, 27) gives P = 0.0461 and partial eta-squared 0.2524 (derived), and no other integer second degree of freedom from 25 to 30 gives both printed values. Degrees of freedom of 27 are not printed, so no kernel check binds the F value and the row is listed as unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The only sensitivity that the text itself raises is the number of participants entering the baseline comparisons. If the two discontinued participants were excluded from Table 1, the degrees of freedom would be 28 rather than 30 (derived). The recomputed two-sided P-values at 28 degrees of freedom are age 0.7002, BMI 0.3613, education 0.8515, EDI-3 drive for thinness 0.2566 and EDI-3 body dissatisfaction 0.3649. Every printed P-value would then move by at most 0.01, and none would cross 0.05, so the significance decisions are the same under either denominator. The Table 1 n of 16 per arm, however, is printed, so the 30-degree calculation is the one reported as sealed.

The abstract prints placebo BMI as 19.4 ± 1.8, while Table 1 prints 19.3 ± 1.8. The gap of 0.1 equals two half-units at one decimal, so the gap is within the stated tolerance and is not recorded as a discrepancy.

## Falsification Checks & Alternative Explanations

For the four percentages, the main alternative is a denominator other than 16. The text states that one person in each arm was discontinued at visit 2 and that these participants "were not included in the analysis", so 15 per arm is a plausible denominator. It fits three of the four values. It does not fit the table as a whole: the table header prints n = 16 for both arms, the footnote lists abbreviations only, and other rows of the same columns need 16 (for example MDD 38% in the CBD arm and GAD 56% in the placebo arm). It also does not fit the 35% for placebo antidepressant use, which no denominator from 1 to 16 produces. A mix of 16 and 15 across rows would be an unstated change of denominator. The likely cause for three rows is therefore missing or excluded participants that the table does not disclose; the audit does not establish it.

Benign alternatives considered for the t-tests. (1) A one-sided test: the Methods name independent t-tests without a tail statement. The printed P-values equal the two-sided values at 30 degrees of freedom, and the one-sided values (0.350 for age, 0.180 for BMI, 0.426 for education, 0.128 for EDI-3 drive for thinness, 0.182 for EDI-3 body dissatisfaction, derived) match none of the printed values, so the two-sided test is the reading that reproduces the table. (2) A different degrees of freedom: the 28-degree alternative is reported above and does not change any decision. (3) A Welch correction: the Methods name independent t-tests, which are Student tests, so the Welch variant is not used as the reference. (4) Multiple testing: the printed P-values are unadjusted, and none is labelled as adjusted.

The registry record lists three groups of primary outcomes: UKU side-effect scale ratings at weeks 1, 2 and 3; CBD metabolite blood tests at weeks 1, 2 and 3; and change in EDE-Q over treatment. No secondary outcomes are listed. The Methods instead designate six MANCOVA outcomes as the analysed set, of which only EDE-Q appears in the registry, and the abstract headlines a BMI result that appears in neither list. The paper does not use the word "primary" for any outcome, so a registry divergence check would depend on an unstated designation. This is recorded as an unsealed observation, not as a finding. The registry also estimates enrollment at 40, while 32 were analysed, which the registry's estimated status explains.

The Results text states that 32 participants completed the study and also that one participant in each arm was discontinued at visit 2. Table 1 uses 16 per arm. Whether the two discontinued participants are inside the Table 1 counts is not stated, which is the reason for the 28-degree sensitivity reported above.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED. Four baseline percentages do not fit the printed arm size of 16. They describe the sample and do not change the headline BMI result, which was not tested. Five substantive t-tests reproduce their printed P-values at the printed precision, and the Methods name the test. The audit tests the Table 1 continuous rows and the Table 1 percentages only. The categorical chi-square statistics, the Table 2 MANCOVA F-tests, the BMI headline result, the registry outcome designations and the baseline values described in the text were not sealed, for the reasons given above, and statements that depend on them are not tested. The supplement is absent from the cached source. No intent is inferred, and the findings are limited to what the printed values show.
