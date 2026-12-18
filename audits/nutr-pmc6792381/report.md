# Audit Report: Constituents of Household Air Pollution and Risk of Lung Cancer among Never-Smoking Women in Xuanwei and Fuyuan, China.

- Work ID: `nutr-pmc6792381`
- Track: `nutrition-epi`
- DOI: `10.1289/ehp4913`
- PMCID: `PMC6792381`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

- `pmc_pmc6792381` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6792381&retmode=xml` (SHA-256: `cff36b2ed61168a8da233c1f260927a733368666c4e1a0eb59e1229b41065028`)

The target is a case-control study of lung cancer among never-smoking women in Xuanwei and Fuyuan, China, published in Environmental Health Perspectives (received 2018-12-18, accepted 2019-08-13, published 2019-09-05). The study population in the printed Table 1 is 1,015 cases and 485 controls. The canonical source is the PMC JATS XML cited above. Its Table 1 is the only table this audit recomputed. Table 2 lists pollutant cluster assignments rather than counts, so it was not recomputed. Supplementary Table S4 (commune-specific populations) is referenced in the text but is not part of the cached JATS text, so it was not used.

The Table 1 footnote states that minor discrepancies in some counts are due to missing data. In every categorical block the printed counts sum exactly to the printed group sizes, so no missing-data gap is visible in the printed counts.

## Audited Claims & Verbatim Quotes

Table 1 (`t1`) reports case and control counts with percentages and p-values for five categorical exposure blocks: county, environmental tobacco smoke, food sufficiency before marriage, ever used smoky coal, and smokeless coal or wood use. Each block was extracted with `desk.py quote` and its verbatim source locator is recorded in `proof.json`.

The results text states: "A notable difference was that 96% of cases vs. 79% of controls had ever used smoky coal." The printed table gives 975 of 1,015 cases (96.1%) and 385 of 485 controls (79.4%) as ever users, and the quoted rounded figures agree with those counts.

The table note states: "Categorical variables were compared using chi-square or Fisher's exact tests." The paper does not say which of the two was used for each block, so this audit tested the printed p-values against uncorrected chi-square, Yates-corrected chi-square, and two-sided Fisher exact tests where each is computable.

## Deterministic Forensic Verification

Rows run: 5 contingency checks, one per Table 1 categorical block. Rows sealed: 5. Each check recomputed the column totals against the printed group sizes (1,015 cases and 485 controls), recomputed every printed percentage (24 cells in total), and recomputed the chi-square p-value with the desk kernel (`tools/forensics/stat_consistency.py`, `verify_contingency`). The printed counts, percentages and p-values are printed values. The column totals, percentages and p-values are derived by the kernel from those printed counts.

Results per block:

- County (2 x 2, printed p = 0.35): uncorrected chi-square gives 0.318, Yates-corrected gives 0.346, and Fisher exact gives 0.336. The printed value reproduces only under the Yates-corrected test. Check passed with `test_method` set to `chi2_yates`.
- Environmental tobacco smoke (2 x 2, printed p = 0.12): uncorrected gives 0.087, Yates-corrected gives 0.122, and Fisher exact gives 0.102. The printed value reproduces only under the Yates-corrected test. Check passed with `test_method` set to `chi2_yates`.
- Food sufficiency (3 x 2, printed p = 0.02): chi-square 7.766 with 2 degrees of freedom gives p = 0.0206. Check passed.
- Ever used smoky coal (2 x 2, printed p < 0.0001): uncorrected chi-square p is about 3 x 10^-25, Yates-corrected about 8 x 10^-25. Check passed.
- Smokeless coal or wood (3 x 2, printed p < 0.0001): chi-square 431.07 with 2 degrees of freedom gives p of about 2 x 10^-94. Check passed.

All 24 printed percentages reproduced at one decimal place, and all five column totals reproduced exactly. No count mismatch was found.

Two rows were not counted. The age row (printed means 54.9 (SD 10.4) and 54.8 (SD 11.4), printed p = 0.92) and the smoky coal use row (182 (SD 100) and 149 (SD 122) tons per year, printed p < 0.0001) are compared with Wilcoxon rank-sum tests according to the table note. Those tests need the raw observations, which are not printed, so neither row can be recomputed from the printed summaries. For context only, a Welch t-test from the printed age means and SDs gives p of about 0.87, which differs from the printed 0.92, but the paper names a Wilcoxon test, so this is not a check and is not counted.

Rows near a rounding threshold (each is reproduced, and none is a discrepancy):

- Controls, food "Just enough": 154 / 485 = 31.7526%, printed 31.8, which is 0.0026 points above the 31.75 edge.
- Smokeless coal, cases "Never": 846 / 1,015 = 83.3498%, printed 83.3, which is 0.0002 points below the 83.35 edge.
- Smokeless coal, controls "up to 2 years": 40 / 485 = 8.2474%, printed 8.2, which is 0.0026 points below the 8.25 edge.
- Cases, environmental tobacco smoke "No": 35 / 1,015 = 3.4483%, printed 3.4, which is 0.0017 points below the 3.45 edge.
- County p-value: the Yates-corrected value (0.3459) differs from the printed 0.35 by 0.0041, inside one half-unit at two decimals (0.005).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the five blocks and the three test variants. Only the county and environmental tobacco smoke p-values depend on the choice of test. For those two rows, the kernel's tolerance decides the outcome. Under the tolerance stated for this audit, a p-value is flagged only when the derived and printed values differ by more than two half-units. At two decimals that is 0.01. Under that tolerance, the uncorrected county value (0.318, a difference of 0.032) would be flagged, and the Yates-corrected value (0.346, a difference of 0.004) would not. The same holds for the environmental tobacco smoke row, where the uncorrected value (0.087, a difference of 0.033) would be flagged and the Yates-corrected value (0.122, a difference of 0.002) would not.

No count change was needed to reproduce any printed figure, so no counterfactual count is stated. Sensitivity to a single count is large for the rounding-edge rows listed above: one count changes the 1,015-denominator percentages by about 0.1 point, which is enough to move several printed values to a different rounding. The printed percentages are printed values. The derived percentages are computed from the printed counts. No value in this report was read off a figure image.

## Falsification Checks & Alternative Explanations

Falsification for each contingency row consisted of recomputing the p-value under every benign alternative the kernel supports for that table: uncorrected chi-square, Yates-corrected chi-square (2 x 2 only), and Fisher exact (2 x 2 only). The printed county and environmental tobacco smoke p-values match only the Yates-corrected variant. The paper does not name the test used for each block, so this audit records the Yates variant as the matching assumption and does not treat the mismatch under the other variants as a finding. The food and smokeless blocks are 3 x 2 tables, where only the uncorrected chi-square is computable, and it reproduces.

Discrepancies seen but not counted:

- Results text, food sufficiency. The text states: "controls were more likely to have experienced food sufficiency than cases (62% vs. 57%, respectively)." The table's printed figures 62.1% (controls) and 57.4% (cases) belong to the row labelled "Not enough," not to a sufficiency row. The percentages reproduce; the category label in the sentence is inverted relative to the table. This is a wording discrepancy, and it is not counted as a check.
- Age and smoky coal tons, Wilcoxon rows. Described above. Not recomputable from printed summaries.
- Missing-data note. The footnote attributes minor count discrepancies to missing data. None was visible in the printed counts, which sum exactly.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the five Table 1 contingency checks sealed here. Each check uses printed counts, printed percentages and printed p-values. No raw data, regression output, odds ratios, or confidence intervals were available, so no regression or effect-size claim was checked. Table 2 and the supplementary tables were not recomputed. Commune-level populations (Table S4) were not in the cached source. The age and smoky coal tons rows could not be recomputed because the paper names Wilcoxon rank-sum tests and the raw data are not printed. The county and environmental tobacco smoke p-values reproduce only under the Yates-corrected variant, a choice the paper does not state. Nothing in this report is an assertion about the intent of the authors. All statements concern the printed numbers and the deterministic recomputations described above.
