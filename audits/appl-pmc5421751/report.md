# Audit Report: Vitamin D supplementation and growth in urban Mongol school children: Results from two randomized clinical trials.

- Work ID: `appl-pmc5421751`
- Track: `applied-econ`
- PMCID: `PMC5421751`

## Target Work & Canonical Source Anchors

- `pmc_pmc5421751` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5421751&retmode=xml` (cached JATS full text; the PDF was not downloaded)

The source reports two randomized, placebo-controlled trials in school children in Ulaanbaatar. The Supplementation Study randomized 120 children and analysed 113 (57 placebo, 56 vitamin D3). The Fortification Study randomized classrooms and analysed 235 children (97 unfortified milk, 138 vitamin D3-fortified milk). The primary outcome is serum 25(OH)D; the secondary outcomes are height, weight and BMI change. Table 1 gives baseline characteristics, Table 2 gives compliance and changes, Table 3 gives adjusted mean differences in growth change, and Table 4 gives height change by vitamin D quartile. Supplementary files are listed in the source but were not retrieved.

## Audited Claims & Verbatim Quotes

The primary claim checked is that vitamin D3 supplementation increased height change by 0.9 cm compared with placebo (Table 3, Supplementation Study, All, Model 1: "0.9 (0.3) | 0.003"). The Results text gives the same value (p = 0.003).

The second group of claims concerns the Table 1 percentages. Verbatim cell text for the Supplementation Study and Fortification Study rows is quoted in the sealed checks, for example "Apartment 1.7 0 20.5 22.3" and "Male (%) 52.6 48.2 0.3 48.4 53.6 0.4". The arm sizes are quoted from "Total subjects (N) 57 56 97 138".

The third group concerns serum 25(OH)D. The abstract reads "The serum levels increased in both vitamin D groups—by 19.8 (±5.1) ng/ml in the Supplementation Study, and 19.7 (±6.1) ng/ml in the Fortification Study." Table 2 and the Results text give mean increases of 12.7 and 12.0 ng/ml in the same arms, and 2.1 and 0.2 ng/ml with placebo. Compliance (95.6% and 84.6%) was also checked.

## Deterministic Forensic Verification

Thirteen checks are sealed. Two compare the abstract with Table 2. The abstract states increases of 19.8 and 19.7 ng/ml in 25(OH)D, while Table 2 prints mean changes of 12.7 and 12.0. The abstract figures and their SDs (5.1 and 6.1) are the Table 2 follow-up levels.

The other eleven are percentage cells in Table 1, which were tested as whole-number proportions at the printed arm N, using GRIM at three decimals with the constant 100 bound from the School row. These 11 cells fail and are sealed as ARITHMETIC_IMPOSSIBILITY checks. Other rows checked by hand: the Table 1 arm sizes (57 + 56 = 113; 97 + 138 = 235), the Table 3 footnote counts (54 + 59 = 113 boys and girls; 121 + 114 = 235), the Table 2 compliance means in the text (weighted means 95.6 and 84.6, both reproduced), the Table 2 change means against the differences of the Table 1 baseline and follow-up means (every change reproduces within rounding), and the Table 3 height row (0.9 / 0.3 gives p = 0.0027, printed 0.003).

Sealed percentage checks, with the printed value, the nearest whole count and the resulting percentage:
- Supplementation placebo, Apartment: printed 1.7% of N = 57; nearest count 1 gives 1.8%.
- Supplementation vitamin D3, Ger (tent): printed 51.7% of N = 56; count 29 gives 51.8%.
- Fortification placebo (N = 97): Male 48.4% (count 47 gives 48.5%); Grade 4 36.0% (count 35 gives 36.1%); School 65 65.9% (count 64 gives 66.0%); Ger (tent) 78.3% (count 76 gives 78.4%); Apartment 20.5% (count 20 gives 20.6%).
- Fortification vitamin D3 (N = 138): School 65 48.5% (count 67 gives 48.6%); Ger (tent) 75.3% (count 104 gives 75.4%); Apartment 22.3% (count 31 gives 22.5%); House 2.1% (count 3 gives 2.2%).

Rows checked and not sealed (reasons in the examination inventory): Table 2 fortification compliance (SD 0.1 with p = 0.001; the pooled Student's t from the printed means and SDs is about 330, so the printed p cannot hold); the cross-table boys and girls count (Table 1 implies 57 boys and 56 girls in the Supplementation Study; Table 3 footnote prints 54 and 59); Table 3 and Table 4 regression rows, which were checked by hand against their printed p values and are inside rounding for the rows examined.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed cell, the printed value is one tenth of a percentage point, or 0.2 at most, away from the nearest whole count at the stated arm N. The differences are not the result of rounding half a unit, because the exact value falls outside the printed rounding interval. The effect of the largest gap (Apartment 22.3% at N = 138, where count 31 gives 22.46% and rounds to 22.5%) on the reported conclusions is nil, since Table 1 is descriptive.

The Fortification placebo and vitamin D3 percentages could be reproduced by other denominators, but none is stated. For example, 48.4% of 95 is 46 out of 95 (48.42%), and 75.3% of 146 is 110 out of 146. The Table 1 footnote attributes missing data only to Tanner stage (2 of 97 placebo participants), so the arm N of 97 and 138 is used. Under a denominator of 95 for the placebo arm, only the Male cell (48.4%) reproduces; the School 65 cell reproduces only at 91, the Ger cell only at 92, and the Apartment and Grade 4 cells at no denominator near 97. The alternative denominators therefore do not resolve the eleven cells at once.

For the Supplementation placebo arm, the printed Male 52.6% (30 of 57) is internally consistent. A placebo male share of 47.4% (27 of 57) would give 54 boys and 59 girls across the two arms, matching the Table 3 footnote exactly. This suggests a possible transposition in Table 1, but the difference is between two tables and the kernel cannot bind it, so it is reported without a sealed check.

## Falsification Checks & Alternative Explanations

Truncation. Nine of the eleven cells equal the whole-count percentage cut off at one decimal instead of rounded: 1.75 as 1.7, 51.79 as 51.7, 48.45 as 48.4, 36.08 as 36.0, 65.98 as 65.9, 78.35 as 78.3, 48.55 as 48.5, 75.36 as 75.3 and 2.17 as 2.1. The other printed cells for sex, grade, school and residence also fit truncation. The paper states no such convention, so the cells remain sealed at tier 3. Truncation does not explain the two Apartment cells of the Fortification Study (20.62 printed as 20.5, and 22.46 printed as 22.3). The arm sizes themselves are supported: 47 of 97 and 74 of 138 boys sum to the 121 boys printed under Table 3.

Abstract increases. The abstract may have been meant to give the follow-up level, but it says that levels increased "by" these amounts. Baseline levels of 7.0 and 7.7 ng/ml make the two readings different.

Alternative explanation 1: missing data for the sex, grade, school or residence rows. The Table 1 footnote discloses missing data only for Tanner stage. The Methods describe exclusions for lost follow-up and missing 25(OH)D values, which are not reflected in the arm counts (113 and 235 match the flow). If a small number of children lacked covariate data, some cells would reproduce at a smaller n (for example, 48.4% at n = 95). The paper does not state such a subset, so this alternative is recorded and not used to clear the checks.

Alternative explanation 2: a different denominator, such as the children present at a later visit. The Table 1 values are baseline characteristics, and no follow-up count is printed for them, so this alternative is not stated.

Alternative explanation 3: the GRIM test assumes whole counts. The Fortification placebo arm contains 97 children and the vitamin D3 arm 138. Cluster randomization by classroom does not change the count of children, so whole-number counts apply.

For the cross-table boys and girls issue, the Table 3 footnote population is not stated as the baseline population, so the discrepancy is reported without a sealed check. The Table 2 SD of 0.1 may be a transcription error for another value, and the printed p cannot be tested by a kernel mode because the test is applied to means and SDs.

The Methods describe the descriptive comparisons as Student's t-tests and chi-square tests. The chi-square p-values for sex and residence were not recomputed because the counts per arm are not printed.

## Limitations & Scope of Verdict

This audit covers the cached JATS full text. Table layouts were read from the XML, and some cells in Table 4 are garbled in the source, so Table 4 was checked only for the printed beta and p values. Supplementary material was not retrieved. The verdict covers the arithmetic of Table 1 percentages and the reconciliation of counts with the Methods. It does not evaluate the randomization, the blinding, the outcome measurement, or the choice of adjustment models. The Table 1 findings are rounding-scale differences of at most 0.2 percentage points. The abstract finding changes the stated size of the 25(OH)D increase but not its direction or significance. Neither changes the growth results, which rest on Table 3. The cross-table count discrepancy is the main item for a reviewer to confirm against the source data, which were not available.
