# Audit Report: Nutritional status with tirzepatide in obesity: A post hoc analysis of the SURMOUNT-1-4 randomized clinical trials.

- Work ID: `clin-pmc12865613`
- Track: `clinical-trials`
- DOI: `10.1016/j.obpill.2026.100248`
- PMCID: `PMC12865613`
- Journal: Obesity pillars

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12865613 (SHA-256 recorded in `source_snapshot.json`). The article reports a post hoc analysis of four phase 3 trials of tirzepatide (SURMOUNT-1, -2, -3 and -4; NCT04184622, NCT04657003, NCT04657016 and NCT04660643). The analyzed population is N = 4726: 1585 placebo-treated and 3141 tirzepatide-treated participants. The trials are split into 11 printed arms (SURMOUNT-1: placebo 643, tirzepatide 5 mg 630, 10 mg 636, 15 mg 630; SURMOUNT-2: placebo 315, 10 mg 312, 15 mg 311; SURMOUNT-3: placebo 292, maximum tolerated dose 287; SURMOUNT-4: placebo 335, maximum tolerated dose 335). The tirzepatide arms sum to 1896 + 623 + 287 + 335 = 3141 and the placebo arms to 1585, so the printed totals are internally consistent.

The article contains four data tables (Table 1, treatment-emergent adverse events for 14 malnutrition-related terms; Table 2, vitamin deficiency terms; Table 3, albumin and total lymphocyte count; Table 4, discontinuation reasons and BMI categories) and a graphical abstract without statistics. The ClinicalTrials.gov JSON records are in the snapshot, but their enrollment and outcome text were not compared with the analyzed arms. Supplementary Tables S1 to S4 were not retrieved.

## Audited Claims & Verbatim Quotes

The Results state: "Overall, TEAEs potentially related to macronutrient malnutrition were reported in 4/3141 (0.12 %) tirzepatide-treated participants." This is the only printed percentage that does not reproduce. The same paragraph reports 1/3141 and 2/3141 for abnormal weight loss and underweight, and 1/3141 and 1/1585 for hypoalbuminemia.

The Results also state: "Vitamin deficiency-related TEAEs (namely vitamin D, vitamin B 12 , and folate) were reported for 31/3141 (0.99 %" and "17/1585 (1.07 %" for placebo. Laboratory results state "TLC <910/μL occurred in 91/3141 (2.90 %" and "28/1585 (1.77 %". Discontinuations are stated as "Overall, 25/4726 (0.53 %". The BMI results state "was reached in 12/3141 (0.38 %" and "was reached in 228/3141 (7.26 %", with placebo values 1/1585 (0.06 %) and 16/1585 (1.01 %).

Table 4 prints the row "All nutrient-related discontinuation reasons" with arm counts, a PBO total of 1 (0.1), a TZP total of 24 (0.8) and an overall total of 25 (0.5). The Table 4 arm counts sum to these totals in every parent row, and the BMI-category sub-rows add to their parent rows in every arm (checked by script).

## Deterministic Forensic Verification

The audit sealed 6 contingency checks covering 19 printed rows and 49 printed percentage entries, with 196 bindings to printed text. Each percentage was recomputed as count over the printed arm or group n and compared with the printed value at its printed decimals, with half-up rounding; every printed value matched it except the one listed below.

1. chk-f1-tzp-teae-4-of-3141 (CONTINGENCY_MARGIN_IMPOSSIBILITY, FINDING_CONFIRMED, tier3_minor_rounding): 4/3141 printed as 0.12 %. Recomputed 0.1273 %, which rounds to 0.13 %. Fails.
2. chk-c2-table2-vitamin-composite-vitd (REPRODUCED_CLEAN): Table 2, vitamin deficiency composite row and vitamin D deficiency row over 11 arms, 22 percentages. All reproduce.
3. chk-c3-table3-tlc (REPRODUCED_CLEAN): Table 3, TLC below 910/uL row over 11 arms, 11 percentages. All reproduce.
4. chk-c6-text-tzp-n3141 (REPRODUCED_CLEAN): eight count and percentage pairs on n = 3141 from the Results. All reproduce.
5. chk-c7-text-pbo-n1585 (REPRODUCED_CLEAN): six pairs on n = 1585 from the Results. All reproduce.
6. chk-c8-text-total-n4726 (REPRODUCED_CLEAN): 25/4726 (0.53 %). Reproduces.

Across the sealed checks, 19 rows were run, 18 rows passed and 1 row failed; 49 percentage entries were run and 48 passed.

Rows not sealed. Seventeen printed rows were recomputed by script but not sealed. Each contains blank arm cells, which the contingency gate cannot bind, because a blank cell has no printed value to bind it to. The rows are: Table 1 (abnormal loss of weight, hypoalbuminemia, underweight; 5 percentages); Table 2 (folate deficiency and vitamin B12 deficiency; 9 percentages); Table 3 (albumin <3.3 g/dL; 3 percentages); Table 4 parent rows (BMI <18.5 kg/m2, decreased appetite, achieved desired weight, perceived excessive weight loss, all nutrient-related reasons; 35 percentages including the PBO, TZP and overall totals); and Table 4 BMI-category sub-rows (six rows; 19 percentages). All 71 of these percentages reproduce at their printed decimals. In Table 4 the arm counts in each parent row sum to the printed totals, and the BMI sub-rows add to their parent rows in every arm; these sums were checked by script and are not sealed.

The Wald 95 % intervals printed for 15 proportions were recomputed by hand and match after rounding. The paper does not name an interval method, so they were not sealed as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed count of 4 and the printed denominator of 3141 are both correct. Recomputed, 4/3141 = 0.12732 %, which rounds to 0.13 % at two decimals. The printed value 0.12 % is therefore low by 0.0073 percentage points, which is larger than the half unit of the second decimal (0.005).

Values are labeled by source. Printed: the counts (4, 1, 2, 1), the denominator (3141) and the printed percentage (0.12). Derived: the recomputed percentage (0.1273), the rounding bounds and the implied values below. Read from a figure image: none.

Rounding bounds: a printed 0.12 % means a true value in [0.115 %, 0.125 %). On n = 3141 that interval corresponds to a count k with 3.61 <= k < 3.93, so no integer count reproduces the printed percentage. On the printed count of 4, the interval corresponds to a denominator between 3201 and 3478. None of the paper's printed denominators (1585, 1896, 623, 287, 335, 636, 630, 3141 and 4726) falls in that range.

Truncation instead of rounding would also give 0.12 %. The paper's other printed values rule that out: 91/3141 = 2.8972 % is printed as 2.90 % (truncation would give 2.89 %), and 31/3141 = 0.9869 % is printed as 0.99 % (truncation would give 0.98 %). No alternative count or denominator changes this conclusion: the count of 4 and the printed denominator support each other, and the only difference is the second decimal of the printed percentage.

## Falsification Checks & Alternative Explanations

Alternative denominators. The paper prints "Empty table cells indicate that no events were reported" and "No imputation was performed for missing data." No missing-data denominator is printed for the TEAE rows. The tirzepatide arm denominators that the paper prints are 630, 636, 630, 312, 311, 287 and 335, which sum to 3141. A denominator restricted to a subset of arms would not reach the range above.

Sum of rounded parts. The three component percentages printed in the same paragraph, 0.03 %, 0.06 % and 0.03 %, add to 0.12 %. This may be how the printed value arose. It is a sum of rounded numbers, and the printed pair 4/3141 still rounds to 0.13 %.

Alternative counts. The TEAE overall count (4) is the sum of the three printed tirzepatide event counts in Table 1. Vitamin terms and laboratory terms are separate outcomes and do not enter the TEAE sentence.

Rounding-sensitive values. Several printed values lie close to a rounding boundary and still reproduce: 91/3141 = 2.8972 % printed as 2.90 % (sealed, chk-c6); 31/3141 = 0.9869 % printed as 0.99 % (sealed, chk-c6); 2/1585 = 0.1262 % printed as 0.13 % (sealed, chk-c7); and 11/3141 = 0.3502 % printed as 0.4 % (Table 4, achieved desired weight, overall total; recomputed by script, not sealed). None of these fails.

Methods and exclusions. The text states that 24 participants had a TLC below 910/uL at randomization and were not counted among post-randomization laboratory abnormalities. The printed percentages use the full arm n, so the printed denominators include these participants. The paper states that descriptive statistics were used and that no statistical comparisons were made. No significance claim is present, so no decision-flip test applies.

Other items not sealed. Table 3 mean values have no overall mean or standard deviation printed, so no weighted-mean conservation check applies. The BMI descriptors (mean baseline BMI 31.5 kg/m2, SD 3.02; mean weight reduction -31.9 %, SD 8.91, among 244 participants) are descriptive and have no printed distribution to test. The text reports 12/3141 participants reaching BMI below 18.5 kg/m2 and 2/3141 discontinuing for a BMI reason; these are different quantities (reaching a threshold versus discontinuing treatment), so they are not compared.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Results text and the Abstract numbers that are counts, denominators and percentages. Seventeen table rows that contain blank cells were recomputed by script and reproduce, but they are not sealed because the contingency gate cannot bind blank cells. The verdict does not cover the supplementary tables, which were not retrieved, and it does not cover the ClinicalTrials.gov records, whose enrollment and outcome text were not compared with the analyzed arms. The printed 95 % intervals were recomputed by hand but not sealed, because the paper does not state the interval method. Descriptive means and standard deviations are not testable from the printed values. Nothing in the audit addresses the trials' efficacy or safety conclusions.

The single finding is a rounding discrepancy in one printed percentage. Its headline impact is assessed as not affecting the headline: the count of 4 and the denominator of 3141 are consistent with every other printed value, and the abstract figures reproduce.
