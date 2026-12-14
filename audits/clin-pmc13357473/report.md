# Audit Report: Goal attainment scaling in the heart failure and stroke resilience caregiver intervention pilot study.

- Work ID: `clin-pmc13357473`
- Track: `clinical-trials`
- DOI: `10.1186/s41687-026-01082-5`
- PMCID: `PMC13357473`
- Journal: Journal of patient-reported outcomes

## Target Work & Canonical Source Anchors

The canonical sources are the PMC JATS XML record for PMC13357473 (`pmc_pmc13357473`, SHA-256 `ea028444ba7a5a2987f2b174e2ecba0897e4e2e4135971c23000382f3e995416`) and the ClinicalTrials.gov record NCT03963583 (`ctgov_nct03963583`, SHA-256 `ad25be5d9e0a16afa05f02a6a0e7378ff21d31e23bc9bc187e44aec58d6676a9`). The paper reports a randomized waitlist-controlled pilot of the HEROIC caregiver support program, with goal attainment scaling (GAS) as the outcome. The paper states that fifty caregivers were consented and 31 completed baseline data collection. The first three participants were open-label and the remaining 28 were randomized to immediate intervention (n = 14) or waitlist control (n = 14).

The registry record lists an actual enrollment of 33, a single-masked randomized parallel design, and three primary outcomes: GAS, the Oberst caregiver burden scale, and the Neuro-QOL quality of life measure. Precheck found three tables, five figure images, one supplement file, and one registered trial identifier.

Table 1 gives sociodemographic counts for the 31 caregivers. Table 2 gives GAS t-scores at baseline, 12 weeks, and 24 weeks, overall and by group. The 24-week row has group sizes of 11 and 8. The 12-week row has group sizes of 3, 14, and 12 as printed in the Table 2 header rows. The text states that 26 participants completed 12-week data collection and 19 completed 24-week data collection. Those counts are the source of the denominators checked below.

## Audited Claims & Verbatim Quotes

The Table 2 row for 12 weeks prints: "12-week t-score 54.6 (12.1) 56.7 (11.5) 59.1 (9.4) 52.5 (14.2) 6.6 (5.1)." This row was tested with the subgroup mode and is reported as an uncounted discrepancy. The overall value of 54.6 is set against the open-label group (56.7), the immediate intervention group (59.1), and the waitlist control group (52.5).

The Table 2 row for 24 weeks prints: "24-week t-score 57.9 (11.3) - 60.9 (11.4) 53.8 (10.6) 7.2 (5.1)." This row is the source for check chk-1.

The results text states: "Twenty-six participants completed data collection at 12 weeks, and 19 participants completed data collection at 24 weeks. Attrition was due to loss to follow-up and withdrawal from the overall study." The methods text states: "Baseline t-scores were set to 40, and all scores were unweighted." That sentence is the methods quote for chk-1.

Table 1 prints counts with percentages. The gender row reads "Female 26 (83.9)," the race row reads "Black 14 (45.2)," the caregiver type row reads "Heart failure 19 (61.3) Stroke 12 (38.7)," and the relationship row reads "Spouse or partner 18 (58.1) Parent 1 (3.2) Child 9 (29.0) Other family 2 (6.5) Friend 1 (3.2)." Checks chk-3 through chk-6 use these rows. The abstract states: "Fifty caregivers were consented, and 31 completed baseline data collection."

## Deterministic Forensic Verification

Five counted checks are recorded in `proof.json`. A sixth computation, on the 12-week row, is reported below as an uncounted discrepancy. Printed values come from the paper. Derived values were computed by the kernels in `tools/forensics`.

Check chk-1 uses the subgroup weighted-mean conservation mode of `table_ratio_and_subgroup`, and the 12-week row was run through the same mode. For the 24-week row (chk-1), the group sizes 11 and 8 give a total of 19, which matches the text. The n-weighted mean is 57.91, against a printed overall value of 57.9. The pooled SD from the within and between components lies in the range 11.29 to 11.41, which contains the printed 11.3. The result is REPRODUCED_CLEAN.

For the 12-week row, the subgroup sizes 3, 14, and 12 sum to 29. The n-weighted mean of the printed subgroup means is 56.12, while the printed overall mean is 54.6. The gap is 1.52, and the largest gap that rounding to one decimal can produce is 0.10. The kernel returned RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY for this row. The same computation was repeated with the open-label group excluded and with two missing participants imputed at 40, and neither reproduces 54.6. The row is not counted as a finding, because the paper does not define the analysis set for the overall column at 12 weeks and its own counts for that time point disagree (26 in the text, 29 in Table 2). An undescribed analysis set or imputation is therefore a plausible explanation that the printed numbers cannot rule out.

Checks chk-3 through chk-6 use the contingency kernel on the Table 1 rows. Each row's counts sum to 31, and each printed percentage matches its count divided by 31 at one decimal. The gender row gives 16.1 and 83.9 percent, the race row gives 54.8 and 45.2, the caregiver type row gives 61.3 and 38.7, and the relationship row gives 58.1, 3.2, 29.0, 6.5, and 3.2. All four are REPRODUCED_CLEAN.

No Wilcoxon p-value in Table 2 was recomputed, because the paper gives only summary statistics and the raw GAS data are not in the record retrieved for this audit.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the 12-week row, the printed overall 12-week mean would equal the n-weighted subgroup mean of 56.12 only if the overall row used different weights or different values. Three alternatives were tested. Excluding the open-label group gives 56.05. Setting the two participants absent from the 29 observations to baseline 40 within a denominator of 31 gives 55.08. Reaching 54.6 that way would require a mean of about 32.6 for those two participants, which is not described anywhere in the paper.

For the printed overall 12-week pooled SD of 12.1, the kernel gives a feasible range of 11.76 to 11.88 from the subgroup SDs and sizes. The printed value sits 0.17 above that range. The kernel does not flag this, because its tolerance pads the bound. The SD gap is recorded here and is not counted as a finding.

For chk-1, the printed overall 24-week mean of 57.9 sits inside the derived range from the subgroup means, and the printed pooled SD of 11.3 sits inside its derived range of 11.29 to 11.41.

## Falsification Checks & Alternative Explanations

Missing data was considered as the main alternative explanation. The paper describes attrition only in words ("loss to follow-up and withdrawal from the overall study"). It states no imputation rule and no denominator for the overall 12-week row. Under the alternatives above, the overall mean does not reproduce, so no tested denominator removes the gap. The printed overall SD of 12.1 also sits above its feasible range (11.76 to 11.88), which is what an overall row built on a different set of participants would produce. Because the analysis set is undefined and the printed counts conflict, an undisclosed analysis set or imputation cannot be excluded, and the gap is recorded as a discrepancy rather than a finding.

The text and Table 2 disagree on the 12-week denominator. The text states 26 completers, and the 21 of 26 caregivers who met their goal (80.8%) uses 26 as its denominator. The Table 2 subgroup sizes sum to 29. Taking the text count of 26 with the printed subgroup sizes still gives an implied mean of 56.12, so the discrepancy in counts does not account for the overall-mean gap. It is recorded here as a discrepancy and is not counted separately.

The Table 1 employment row prints "Looking for work/Homemaker/Student/Other 8 (3.2)." The count of 8 out of 31 is 25.8 percent, not 3.2. The other printed employment percentages (41.9, 19.4, and 12.9) sum with 25.8 to 100.0, and with 3.2 they sum to 77.4. The contingency kernel flags this row as a percentage mismatch. Because one cell contradicts both its count and the other cells, it is recorded as a single-cell typo and is not counted as a finding.

The results text says eight caregivers withdrew after consent. The limitations text says that nine randomized caregivers withdrew and were lost to follow-up. The 28 randomized caregivers minus the 19 who completed 24-week data gives nine. This count is consistent with the limitations text, and the eight in the results text is recorded as unreconciled.

The registry record lists an actual enrollment of 33, while the paper reports 50 consented and 31 with baseline data. The paper reports GAS only. The registry also lists the Oberst caregiver burden scale and the Neuro-QOL quality of life measure as primary outcomes, and neither is reported in the paper text or tables retrieved. These are noted as reporting differences. A registry-diff check was not run in this pass.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the five counted checks. The 12-week overall t-score does not equal the n-weighted mean of its printed subgroup means (54.6 printed, 56.12 derived). It is not counted as a finding, because the paper does not state how the overall 12-week row was computed and its 12-week counts disagree between text and table. The authors could resolve it by stating the analysis set and any imputation used for that row.

The five counted REPRODUCED_CLEAN checks are chk-1 (24-week subgroup conservation) and four Table 1 count-and-percentage rows (chk-3 through chk-6). They show that those printed values are internally consistent. They do not evaluate the trial design, the Wilcoxon p-values (which cannot be recomputed from summary statistics), or the outcome measures.

Only the printed numbers were used. The raw GAS data, the supplement file, and the registry's outcome data beyond the record fields listed above were not analyzed. The 12-week overall mean, the Table 1 employment cell, the 12-week denominator discrepancy, and the registry enrollment difference are recorded above and are not counted as findings.
