# Audit Report: Randomized Controlled Trial to Compare AmnioExcel Human Amniotic Allograft in Weekly Versus Biweekly Treatment of Diabetic Foot Ulcers.

- Work ID: `clin-pmc13438003`
- Track: `clinical-trials`
- DOI: `10.1177/15347346241276697`
- PMCID: `PMC13438003`
- Journal: The International Journal of Lower Extremity Wounds

## Target Work & Canonical Source Anchors

The target is a randomised pilot trial of 40 adults with diabetic foot ulcers (UT 1A and 1C) who received weekly (AMX1) or bi-weekly (AMX2) applications of an amniotic allograft for 12 weeks. The article reports 20 patients per arm (Table 1) and, in a second table, 15 patients who healed and 25 who did not heal (Table 2). The canonical source is the PubMed Central JATS XML for the article (`pmc_pmc13438003`, SHA-256 `05f167e316e4b7fe9cec6b7cb668dc46cfd7c071e60ae5616e563f5fe92dae32`). The article cites ClinicalTrials.gov registration NCT 04233580; that record was not retrieved for this audit, so no registry comparison is made. The supplementary material was not retrieved.

Each printed value is labelled in the sections below as printed (taken from the article), derived (computed by hand or by the kernel from printed values), or read off a figure. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Results and abstract state the weekly and bi-weekly healing incidence as "AMX1 30.0% vs AMX2 50.0%, p = 0.20", the infection incidence as "AMX1 35.0% vs AMX2 25.0%, p = 0.49", and the 50% wound-area reduction at four weeks as "AMX1 50%, AMX2 60%, p = 1.00" (all printed). The baseline wound area is printed as "4.0 ± 4.9 cm 2 for the AMX1 group and 3.3 ± 4.1 cm 2 for the AMX2 group (p = 0.57)" (printed).

Table 1 (weekly N = 20, bi-weekly N = 20) prints counts with percentages for 21 categorical rows, including "Healed (%) 5(25) 10(50) 0.19", "Infection 6(30) 5(25) 0.72", "50% Wound area reduction 4 week 12 (60) 12 (60) 1.0" and "Baseline Wound Area (cm2) 4.0 ± 4.9 3.1 ± 4.0 0.57". Table 2 (healed N = 15, not healed N = 25) prints the same kind of rows, for example "Removable Cast Boot 9 (0.6) 14 (56.0) 0.80" and "Charcot History 6 (40.0) 7(56.0) 0.58". The Results text states that 11 people had infections (printed), which matches both tables' totals.

## Deterministic Forensic Verification

Forty-seven checks were sealed. Thirty passed and seventeen were discrepancies (12 contingency p or percentage checks, 5 text-to-table comparisons).

Percentages. All 42 Table 1 cells reproduce from their counts over 20 at the printed decimals (one passing check). Of the 34 Table 2 cells, 32 reproduce over 15 or 25 (one passing check). Two cells do not: "Removable Cast Boot 9 (0.6)", where 9 of 15 is 60.0% (derived), and "Charcot History 7(56.0)" among the 25 non-healed patients, where 7 of 25 is 28.0% (derived). Each is sealed as its own check.

Printed p values. Each row with its own p was tested against the 2x2 counts under the uncorrected chi-square test, the Yates-corrected chi-square test and the two-sided Fisher exact test. Table 1: 20 of 21 p values reproduce under at least one of these tests; "Charcot History 4 (20) 9 (45) 0.06" does not (derived p = 0.091, 0.177 and 0.176). Table 2: 8 of 17 reproduce; nine do not under any of the three tests (Male 0.67, Previous Amputation 0.28, Charcot History 0.58, Diabetes Type 2 0.31, Retinopathy 0.28, CAD 0.28, Abnormal monofilament 0.31, Infection 0.01 and Weekly AM/XL application 0.20). For Table 2 infection, the uncorrected p is 0.022, the Fisher p 0.030 and the Yates p 0.055; the significance decision therefore depends on the test, and the headline impact of that check is recorded as unclear. A likelihood-ratio chi-square gives 0.014, which would round to 0.01, but the Methods do not name that test.

Cross-table counts. Table 2 splits the same 40 patients into healed and not healed, and Table 1 splits them into weekly and bi-weekly arms. For Removable Cast Boot, Table 2 sums to 9 + 14 = 23 and Table 1 to 10 + 12 = 22. For Healing Sandal, Table 2 sums to 6 + 11 = 17 and Table 1 to 10 + 8 = 18 (derived). The two devices together total 40 in both tables, so one patient appears to be assigned to a different device between the two tables. The paper prints neither total, so these are comparisons of derived sums and are reported here without a sealed check.

Text against tables. The Results text's baseline bi-weekly mean (3.3) differs from Table 1 (3.1); the difference is 0.2 against a tolerance of 0.1. The text's weekly 50% wound-area reduction (50%) differs from Table 1 (12 of 20 = 60%). The text's weekly healing incidence (30.0%) and infection incidence (35.0%) differ from Table 1 (25% and 30%). The infection p value is 0.49 in the text and 0.72 in Table 1, a gap of 0.23 against a tolerance of 0.01. The healing p values, 0.20 and 0.19, differ by no more than the rounding tolerance and are not a finding. Each text p value follows from the text's own percentages: 6 of 20 healed gives p = 0.1967 under the uncorrected test, and 7 of 20 infected gives p = 0.4902. Those counts would conflict with Table 2 and with the text's own total of 11 infections.

Checks run and sealed. Thirty-eight table p values were run and sealed (28 pass and 10 discrepancies, 1 in Table 1 and 9 in Table 2), and the infection p value in the text was sealed as a discrepancy against Table 1. Seventy-six percentage cells were run; 74 are in the two consolidated checks and two are separate discrepancy checks. Four text-to-table value comparisons were also sealed as discrepancies. The two cross-table device sums were run by hand and not sealed. The power statement in the Discussion (93 per arm for 30.0% vs 50.0%, power 0.80, alpha 0.05) was recomputed as 92.99 (derived) and is consistent with 93; it was not sealed as a check.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the two kinds of discrepancy. The first kind is an internal arithmetic conflict inside the article: a printed percentage or count that does not match its own denominator, or a printed p value that does not follow from its counts. The second kind is a text value that differs from the table value for the same quantity.

Percentage sensitivity. The Removable Cast Boot cell prints 0.6% for 9 of 15, where the count gives 60.0% (derived); the paper does not say which of the two is wrong, and the printed 0.6 is not a rounding of 60.0. The Charcot History cell prints 56.0% for 7 of 25, where the count gives 28.0% (derived). The printed 56.0% would correspond to 14 of 25, but the count of 7 agrees with Table 1 (4 + 9 = 13 = 6 + 7), so the percentage is the more likely misprint.

Count sensitivity. Each device row would reconcile with a one-patient change in one Table 2 count: cast boot 8 + 14 = 22 or 9 + 13 = 22; sandal 7 + 11 = 18 or 6 + 12 = 18. The printed percentages in those rows do not identify which count is wrong, since 8 of 15 (53.3%) and 13 of 25 (52.0%) are not printed anywhere. The text's weekly healing count of 6 (instead of 5) would reconcile the healing text values but would make the Table 2 healed total 16, not 15.

P-value sensitivity. For the Table 2 infection row, the significance decision depends on the correction (uncorrected 0.022 and Fisher 0.030 are significant at 0.05; Yates 0.055 is not). The printed 0.01 matches none of the three readings at two decimals.

## Falsification Checks & Alternative Explanations

For each sealed p value, the three standard tests named or implied by the Methods (Pearson chi-square, Yates-corrected chi-square and Fisher exact) were rerun, and a printed p was counted as reproduced only if one of them rounds to it at the printed decimals. The Methods state that categorical variables were analysed with "Pearson χ2 test or Fisher exact test", which does not specify when each applies. The discrepancies listed above fail under all three, so the choice of test does not explain them.

For the text-to-table comparisons, the alternatives considered were a different endpoint definition, a different denominator and a different time point. Each side of each matched check prints the same endpoint, arm and population, so these alternatives were not supported by the text. The Results describe the weekly arm as "AMX1" and the bi-weekly arm as "AMX2", which matches the Table 1 column order.

The cross-table count sums depend on the assumption that each patient is in one device group and one outcome group. The Methods do not state a missing-data rule for the device rows, and no footnote explains a difference. A different device assignment between tables is the only reading that keeps the totals at 40.

The time-to-infection result was not sealed. The Results report a mean comparison with p at or below 0.01 and a Kaplan-Meier comparison with p = 0.14 for the same outcome; the paper does not say which analysis Table 1's p belongs to, so the pairing is not deterministic. The Weekly AM/XL application row sums to 16 patients, not 20, but the paper does not define the row, so it is listed as inconclusive and its percentages and p value were sealed on the Table 2 denominators only.

Continuous rows were not sealed. Only means and standard deviations are printed. A t statistic and its degrees of freedom are not printed, and no kernel mode tests a p value from summary statistics alone.

## Limitations & Scope of Verdict

The verdict covers the printed text, tables and abstract of the cached article. The supplementary material was not retrieved, and figure values were not read at image level. No trial registry record was compared with the article. The per-person data behind the continuous rows and the Kaplan-Meier analysis are not printed, so those values are outside the scope of this audit.

The sealed findings concern a small number of printed numbers: two percentages, ten table p values that are not reproduced under the standard tests, and five text-to-table conflicts (four values and one p value). Most printed percentages, counts and totals reproduce exactly. The headline (no difference between weekly and bi-weekly application in healing or infection) is not changed by any sealed check, since no sealed check moves a comparison across the 0.05 threshold under every standard test. The one exception, the Table 2 infection p-value, depends on the correction, and its headline impact is recorded as unclear. Items that were not sealed are listed in the examination inventory, with reasons.
