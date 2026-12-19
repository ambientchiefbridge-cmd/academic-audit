# Audit Report: Mental health impact of the COVID-19 pandemic in U.S. military veterans: a population-based, prospective cohort study.

- Work ID: `nutr-pmc8245339`
- Track: `nutrition-epi`
- DOI: `10.1017/s0033291721002361`
- PMCID: `PMC8245339`
- Journal: Psychological medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8245339` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8245339&retmode=xml` (SHA-256: `c709cfd4c0f0e65e61978b1069cf8293c72b76a3dda60d2efc4caf1681f293db`)

The target paper reports prevalence of positive screens for major depressive disorder (MDD), generalized anxiety disorder (GAD), and posttraumatic stress disorder (PTSD) among U.S. military veterans, before and during the COVID-19 pandemic, drawn from a probability survey panel. The methods section says the sample was post-stratified to the veteran population, and that prevalence and inferential statistics used those weights. The same section says that raw unweighted frequencies are reported and that missing data (under 3 percent) were multiply imputed. The canonical source is the JATS XML record listed above. No supplement was available in the cached source, and no figure image was used for any number in this report.

Printed values in this audit are the counts and weighted percentages in Table 2 and the regression and descriptive values in Tables 3 and 4. Derived values are sums, differences, and recomputed p values computed by this audit, and each is labelled where it appears.

## Audited Claims & Verbatim Quotes

Table 2 reports, for each condition, a total count of positive screens before the pandemic and one year into the pandemic, followed by three age-group rows. The table header reads "Pre-pandemic N (weighted %)" and "1-Year peri-pandemic N (weighted %)". The MDD block of the table, as extracted from the JATS source with `desk.py quote`, reads: "MDD 198 (7.6) 225 (8.6) 3.31 0.07 Age 18-44 31 (18.8) 33 (21.6) 1.41 0.24 Age 45-64 97 (9.7) 102 (10.5) 0.57 0.45 Age 65+ 197 (3.4) 219 (4.0)". The GAD and PTSD blocks use the same layout and are quoted in the checks in `proof.json`.

The methods statement that governs how the counts should be read is: "Raw unweighted frequencies are reported. Missing data (<3%) were multiply imputed using chained equations." The paper therefore states that the N columns are unweighted counts, which means the three age-group counts within each block should sum to the block total. The audited claim is the arithmetic consistency of those printed counts, not the prevalence estimates.

## Deterministic Forensic Verification

Rows run: six. Rows sealed: two (the MDD blocks, `chk-1` and `chk-2`). Each row is one Table 2 block (three conditions, each before and one year into the pandemic). Every row was run through the supplement conservation kernel in denominator conservation mode, with the printed total as the main-text N, the three printed age-group counts as the subgroup counts, and zero declared missing or excluded.

| Block | Printed total | Sum of age-group counts | Gap (sum minus total) |
|---|---|---|---|
| MDD, pre-pandemic | 198 | 325 (31 + 97 + 197) | +127 |
| MDD, 1-year | 225 | 354 (33 + 102 + 219) | +129 |
| GAD, pre-pandemic | 161 | 160 (35 + 76 + 49) | -1 |
| GAD, 1-year | 241 | 236 (39 + 123 + 74) | -5 |
| PTSD, pre-pandemic | 140 | 102 (12 + 59 + 31) | -38 |
| PTSD, 1-year | 113 | 110 (16 + 64 + 30) | -3 |

All six rows fail, but only the two MDD rows are sealed. In the MDD blocks the age-group counts exceed the printed total by 127 and 129. Subgroups of a partition cannot exceed their total under any exclusion or missing-data rule, so no benign denominator closes these two gaps. In the other four blocks (GAD pre-pandemic -1, GAD 1-year -5, PTSD pre-pandemic -38, PTSD 1-year -3) the subgroup sum falls short of the total. The Methods report under 3 percent missing data, which is about 92 of 3078 veterans (derived). If the age-group rows were tabulated without cases that had missing values while the totals used imputed data, which the paper does not describe, gaps of this size and sign could arise. Under the audit rule on undisclosed exclusions, these four rows are recorded here and not counted. Because the printed counts are integers and the paper declares no exclusions, the kernel tolerance for these rows is zero. The printed percentages are weighted and cannot be used to recover a single unweighted denominator, so they were not used to test the counts.

Near-threshold and secondary items that were not counted as kernel checks: the twelve test-of-difference p values in Table 2 were recomputed by hand from the printed chi-square statistics with one degree of freedom and match the printed values to two decimals (for example, MDD 3.31 gives p = 0.069, printed 0.07). The Table 4 Wald statistics were recomputed as p values with one degree of freedom for all 18 rows; all match to two decimals. Four rows reproduce only at the edge of the rounding interval of the printed Wald value: Age (Wald 0.10, printed p 0.76, recomputed 0.752 at 0.10); Lifetime MDD and/or PTSD (Wald 0.02, printed p 0.87, recomputed 0.888 at 0.02 and 0.875 at 0.025); Know someone infected (Wald 0.07, printed p 0.80, recomputed 0.791 at 0.07). The Table 3 t statistics were not recomputed as checks, because the paper states that inferential statistics used post-stratification weights and imputed data, so the printed t values cannot be reproduced from the printed unweighted summaries. The Table 3 header percentages (86.8 percent and 13.2 percent) differ from the unweighted shares of 2672 and 389 out of 3061 (87.3 and 12.7 percent), which is consistent with the weighted percentages the paper describes; this difference was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is additive. If the printed totals are correct and the age-group counts are unweighted counts of positive screens, the three age-group counts must add to the total. For each block, the one age-group count that would reproduce the printed total with the other two printed counts held fixed is derived as follows. MDD before the pandemic would require 198 - 31 - 97 = 70 in the 65 and older group, against a printed 197. MDD one year in would require 225 - 33 - 102 = 90, against a printed 219. GAD before the pandemic would require 161 - 35 - 76 = 50, against a printed 49. GAD one year in would require 241 - 39 - 123 = 79, against a printed 74. PTSD before the pandemic would require 140 - 12 - 59 = 69, against a printed 31. PTSD one year in would require 113 - 16 - 64 = 33, against a printed 30. These values are derived by this audit and are not printed in the paper.

No rounding bound applies to these counts, so no half-unit sensitivity is stated. The sensitivity question that the paper leaves open is which printed cell is wrong, and the printed data alone do not decide it. A change in a single cell would resolve the gap for MDD and PTSD only if that cell were the one listed here, and the GAD gaps of one and five counts could arise from a single cell in either direction. The verdict therefore concerns the printed totals and subgroup counts jointly.

## Falsification Checks & Alternative Explanations

Alternative explanations were checked against the printed text. First, the age categories could overlap, which would allow the subgroup counts to exceed the total. The paper defines the categories as 18 to 44, 45 to 64, and 65 and older, which together cover the adult sample, and it does not describe overlapping membership. Second, the counts could refer to a different denominator. The header labels the columns as N with weighted percentages, and the methods state that the N values are raw unweighted frequencies. No alternative denominator named in the paper reproduces the printed totals for all six blocks. Third, the imputation of missing data could explain a mismatch if totals and age-group rows were tabulated with different missing-data handling. The missing share is under 3 percent (about 92 veterans, derived), so this could account for the shortfalls of 1, 3, 5 and 38 in the GAD and PTSD blocks, but it cannot make the MDD subgroups exceed their totals by 127 and 129. Setting an excluded count equal to the gap was not done, because that would test nothing.

The six gaps do not share one pattern. Two are positive and large, one is negative and large, and three are small. A single-cell typo would not produce gaps in six blocks that differ in sign and size, and no printed text value contradicts the totals or the subgroup counts in a way that would identify a typo. The MDD blocks were therefore counted separately. For the MDD rows, no exclusion of any size can make three subgroup counts sum to less than their printed values, so the rule on undisclosed exclusions does not close those two gaps. On review, the four rows where the subgroup sum falls short of the total (gaps of 1, 3, 5 and 38) were removed from the checks: each is no larger than the roughly 92 cases with missing data, and a tabulation difference between imputed totals and complete-case subgroups is not ruled out by the text. The two MDD rows, where the subgroups exceed the total, are not open to that explanation and remain sealed. The verdict is provisional in the sense that the audit can confirm the arithmetic inconsistency but cannot identify its source. The supplement was not available, so a supplementary table that explains the difference was not checked.

The Table 3 group sizes sum to 3061, while the Methods and Abstract describe a peri-pandemic sample of 3078. The 17-person difference is not described in the text, and it may reflect analysis-specific missingness for the change composite, so it was recorded in the examination inventory and not counted. The headline finding of the paper rests on Table 3 and Table 4, which use weighted inferential statistics. The Table 2 MDD count gaps therefore do not change the regression results directly, but they do change the descriptive counts that a reader would use to compare the pre-pandemic and one-year prevalence. The impact is recorded as unclear.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic of the Table 2 MDD counts as printed in the JATS XML; the GAD and PTSD gaps are recorded and not counted. It does not evaluate the prevalence estimates, the weighting method, the imputation, the validity of the screening instruments, or the regression models, which were not recomputed from raw data. The Table 3 t statistics and the Table 4 coefficients were checked only for internal arithmetic as described above. No supplement or raw data set was available. The verdict does not state which printed cell is incorrect or why the gaps arose, and it makes no claim about the reasons for the gaps. The sum of age-group counts is compared with the printed totals as the paper prints them; if the printed totals or subgroup counts were revised in a later version, this bundle would not reflect that revision.
