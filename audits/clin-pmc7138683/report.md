# Audit Report: Walnuts and Vegetable Oils Containing Oleic Acid Differentially Affect the Gut Microbiota and Associations with Cardiovascular Risk Factors: Follow-up of a Randomized, Controlled, Feeding Trial in Adults at Risk for Cardiovascular Disease.

- Work ID: `clin-pmc7138683`
- Track: `clinical-trials`
- DOI: `10.1093/jn/nxz289`
- PMCID: `PMC7138683`
- Journal: The Journal of nutrition

## Target Work & Canonical Source Anchors

The audited article is a secondary analysis of a randomized, crossover, controlled-feeding trial in adults at increased cardiovascular risk, comparing a walnut diet (WD), a walnut fatty-acid-matched diet (WFMD), an oleic-acid-replaces-ALA diet (ORAD) and a run-in standard Western diet (SWD). The trial is registered as NCT02210767. The canonical source is the JATS full text of PMC7138683 (anchor `pmc_pmc7138683`, SHA-256 as listed above). The cached text contains five printed tables: Table 1 (nutrient profiles of the diets), Table 2 (baseline characteristics of participants with and without fecal samples), Table 3 (LEfSe comparisons of enriched bacteria), Table 4 (Spearman correlations between enriched taxa and change in cardiovascular risk factors, stated as n = 35) and Table 5 (predicted pathway comparisons). The ClinicalTrials.gov record is present in the cache but was not used for any check. Supplemental tables and figures were not retrieved.

The printed sample is 45 randomized participants, of whom 42 have fecal samples and 3 do not (Table 2; Results). Thirty-four of the 42 completed all diet periods with fecal samples. The correlation analysis in Table 4 is stated to use n = 35.

## Audited Claims & Verbatim Quotes

Five claims were sealed as failing kernel checks. Each correlation is quoted from the cached text: Eubacterium eligens with brachial mean arterial pressure, "(ρ = -0.50; P = 0.0009)"; Lachnospiraceae UCG_001 with central diastolic blood pressure, "(ρ = -0.32; P = 0.04)" with one star in Table 4; Lachnospiraceae UCG_004 with total cholesterol, "TC (ρ = -0.35; P = 0.03)"; and Leuconostocaceae with brachial and central mean arterial pressure, each "(ρ = 0.34; P = 0.03)". The Table 4 row values are quoted from the table body. The stated sample size is quoted from the Table 4 caption ("n = 35").

Further claims were checked by hand and are listed in the Falsification section. They were not sealed because the test statistic is not printed, or because the result depends on a tail convention that the paper does not state.

## Deterministic Forensic Verification

Rows run and sealed: 10 printed Spearman rho and P pairs in the Results text were run through the nhst correlation kernel at the stated n = 35 (df 33), using rounding bounds of 0.005 on rho. Five were sealed as MINOR_NHST_DRIFT. Five were not sealed because their verdict depends on the tail convention (see below). Of the five sealed checks, one (Lachnospiraceae UCG_001 with central diastolic BP) was run under a one-tailed test, because under a two-tailed test that cell would become a decision change; the one-tailed drift is sealed and the two-tailed decision change is reported but not sealed.

Table 4 star cells: there are 10 starred cells, the same 10 correlations whose P values appear in the Results text. At n = 35, the kernel's two-tailed p values agree with the star for 9 cells and disagree for Lachnospiraceae UCG_001 with central diastolic BP (two-tailed P 0.0568 to 0.0653 against one star). The 60 non-starred cells have |rho| of 0.31 or less; at n = 35 their two-tailed P values are 0.07 or larger, so none would carry a star. They were not sealed because no P value is printed for them.

Table 2 (11 rows): one categorical row (Men, 23 of 42 against 2 of 3, P 0.76) and ten continuous rows reported as mean plus or minus SEM with a Student t test. The categorical row was not sealed because the named test does not apply to counts and no named form reproduces 0.76. For the continuous rows no t statistic is printed, so the kernel cannot bind a statistic; recomputation from the printed means, SEMs and group sizes is reported below.

Table 1 (diet composition) and Table 5 (pathway comparisons) values that appear in the text were compared to the table entries. Table 5 values reproduce within rounding (for example butirosin LDA 1.8 and P 0.04 against printed 1.77 and 0.041). The run-in protein and fat values in the Methods text (17% and 33%) differ from Table 1 (16% and 34%) by one point each, which is the sum of two half-units for integer percentages and is inside tolerance. No text-to-table comparison was sealed.

Derived values in this report are computed from printed values. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks use the stated n = 35 (df 33) and the printed rho values. The recomputed P values were compared with the printed P under rounding bounds of 0.005 on rho and half a unit in the last printed decimal of P. The recomputed P values are:

- Eubacterium eligens with brachial MAP, rho -0.50: two-tailed 0.0020 to 0.0025; printed 0.0009.
- Lachnospiraceae UCG_001 with central diastolic BP, rho -0.32: one-tailed 0.0284 to 0.0327; printed 0.04. Two-tailed 0.0568 to 0.0653; printed star and P 0.04.
- Lachnospiraceae UCG_004 with TC, rho -0.35: two-tailed 0.0364 to 0.0424; printed 0.03.
- Leuconostocaceae with brachial MAP, rho 0.34: two-tailed 0.0424 to 0.0492; printed 0.03.
- Leuconostocaceae with central MAP, rho 0.34: two-tailed 0.0424 to 0.0492; printed 0.03.

These are the values a reader would recompute from the stated n. No single tail convention makes all ten printed P values fit n = 35: the two-tailed form misses all ten and the one-tailed form misses five. All ten fit a two-tailed test at n = 40 or n = 41 within rounding, and nine of ten fit n = 42, the fecal-sample count printed in Table 2. This was not treated as an alternative that clears the checks, because the caption states n = 35 and the Results state that 35 participants completed the walnut diet.

Tail-dependent values, reported but not sealed (two-tailed and one-tailed rounding bounds at n = 35, each against the printed P): Eubacterium with central diastolic BP, rho -0.52, printed 0.0006, two-tailed 0.0012 to 0.0015, one-tailed 0.0006 to 0.0008; Eubacterium with central MAP, rho -0.47, printed 0.002, two-tailed 0.0039 to 0.0049, one-tailed 0.0020 to 0.0024; Lachnospiraceae UCG_001 with brachial MAP, rho -0.37, printed 0.02, two-tailed 0.0264 to 0.0311, one-tailed 0.0132 to 0.0155; Lachnospiraceae UCG_001 with central MAP, rho -0.35, printed 0.02, two-tailed 0.0364 to 0.0424, one-tailed 0.0182 to 0.0212; Lachnospiraceae UCG_004 with non-HDL cholesterol, rho -0.37, printed 0.02, two-tailed 0.0264 to 0.0311, one-tailed 0.0132 to 0.0155. Each printed P agrees with one tail convention and not the other, so the verdict is not deterministic from the printed text.

Continuous rows of Table 2, recomputed by hand with pooled Student t from the printed means, SEMs (converted to SDs by multiplying by the square root of n) and group sizes of 42 and 3, with rounding bounds applied: triglycerides point value 0.66 against printed 0.44; total cholesterol 0.29 against 0.39; glucose 0.66 against 0.84; brachial SBP 0.17 against 0.07; brachial DBP 0.14 against 0.57. Age (0.70 against 0.72), BMI, LDL, HDL and insulin are consistent with their printed P within rounding bounds. These five rows are not sealed because no t statistic is printed for them.

Derived proportions for the categorical row, Table 2 Men: Pearson 0.689, Yates 1.0, Fisher 1.0, likelihood-ratio 0.685, Student t on 0/1 indicators 0.697, Welch on 0/1 indicators 0.758. The printed 0.76 matches only the Welch form, which the paper does not name.

## Falsification Checks & Alternative Explanations

Tail convention. The paper does not state one- or two-tailed tests. Each sealed two-tailed check was also recomputed one-tailed and the printed P lies outside both intervals, so those drifts do not depend on the convention. The Lachnospiraceae UCG_001 cell with central diastolic BP was sealed as a one-tailed drift; its two-tailed value would also produce a decision change against the printed star, which is reported above but not sealed.

Sample size. The stated n = 35 is printed in the Table 4 caption. A two-tailed test at n = 40 or 41 reproduces all ten printed P values, and n = 42 reproduces nine. The caption is an explicit statement of the sample used, so the sealed checks use n = 35. A reader who concludes that about 40 participants were analysed would find the printed P values consistent, and the sealed checks would then be explained by a reporting error in the caption rather than by the P values.

Test. The Methods state the Spearman coefficient from PROC CORR. The kernel uses the t approximation with n - 2 degrees of freedom. For this sample size the exact permutation distribution of Spearman rho gives two-tailed values that agree with the approximation (for example rho 0.50: 0.0024 exact against 0.0020 to 0.0025 approximate), so the choice of approximation does not explain the drift.

Multiple comparisons. The Methods describe a Bonferroni-type correction for the MaAsLin analysis and Tukey-Kramer for the Table 3 comparisons. The Table 4 correlations are described with a predetermined alpha of 0.05 and no correction is named. A correction would raise the P values and would not explain printed values smaller than the uncorrected ones.

Table 3 counts in the text. The Results text states 9 taxa enriched after the WD against the run-in, 3 after the ORAD and 8 ORAD versus WD. Table 3 lists 7, 2 and 2 rows respectively. The difference may come from the supplemental tables, which were not retrieved, so these counts are reported as inconclusive and not sealed.

Identical columns in Table 4. The columns for Defluviitaleaceae UCG_011 and Defluviitaleaceae are identical in all seven rows. This may reflect one ASV assigned two labels or a transcription error. It is reported and not sealed, because no kernel check applies to identical columns.

Participant counts. The Results state 36 completers, while the diet-level completers are 35, 36 and 38. The diet-level counts are not stated to be limited to fecal-sample participants, and the paper prints no partition, so no flow check was run.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of five sealed correlation checks. Each is a mismatch between a printed P value and the P value obtained from the printed correlation and the stated sample size. The sealed checks do not address whether walnut diets change the gut microbiota, whether any correlation is causal or whether the correlations are adequately controlled; the paper describes the analysis as exploratory. The headline impact of each finding is recorded as unclear because the abstract's statement that Lachnospiraceae were inversely correlated with blood pressure and lipids depends on cells that are tail-dependent or sealed.

The scope is the cached JATS text and its five tables. Supplemental tables and figures, Figures 1 to 4 and the ClinicalTrials.gov record were not used. Table 2 continuous rows and the Men row were recomputed by hand and not sealed. Table 3 counts and the Table 4 identical columns were reported and not sealed. The verdict is provisional because each mismatch could have a reporting explanation that the authors would need to supply, such as an alternative sample size, a different correlation procedure or a typographical error in the caption or the P values.
