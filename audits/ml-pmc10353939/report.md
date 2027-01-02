## Target Work & Canonical Source Anchors

This audit covers the article "Astrocyte reactivity influences amyloid-β effects on tau pathology in preclinical Alzheimer's disease" (Nature Medicine, 2023, DOI 10.1038/s41591-023-02380-x, PMC10353939). The canonical source is the cached JATS full-text XML for PMC10353939. Table 1 (demographics and key characteristics of participants) is the only table whose cells are present in the retrieved source. The five Extended Data tables (Extended Data Tables 1 to 5) have captions in the retrieved XML but no cell content, so their values were not retrieved. The supplementary tables and figures were not retrieved.

The article reports 1,016 cognitively unimpaired participants from three cohorts, grouped into four classes by amyloid-β status and astrocyte reactivity status: Aβ-/Ast- (n = 557), Aβ-/Ast+ (n = 165), Aβ+/Ast- (n = 186) and Aβ+/Ast+ (n = 108). The four column sizes add to 1,016, which matches the text.

## Audited Claims & Verbatim Quotes

The text states: "We investigated 1,016 CU individuals (mean age = 69.6 ± 8.9, clinical dementia rating (CDR) = 0)". Table 1 prints, for each of the four columns, the age mean and standard deviation ("68.2 (8.6)", "72.1 (8.2)", "68.6 (7.6)", "74.7 (10.6)"), the female count and percentage ("367 (65.9)", "137 (83.0)", "122 (65.6)", "79 (73.1)"), and the APOE ε4 count and percentage ("89 (16.0)", "25 (15.2)", "33 (17.7)", "25 (23.1)"). The methods state that group differences in continuous variables were assessed with analysis of variance with Tukey correction, and that "Kruskal–Wallis with post hoc Mann–Whitney U tests were used for categorical or ordinal variables (sex and APOE ε4 status)."

The overall mean age of 69.6 and standard deviation of 8.9 appear in the text only, not in Table 1. The Table 1 column values are the inputs for the recomputation below.

## Deterministic Forensic Verification

Three substantive checks were run on Table 1, each with printed values as input.

Check chk-1 (contingency, sex row). The printed female counts 367, 137, 122 and 79 were divided by the column sizes 557, 165, 186 and 108. The results are 65.89%, 83.03%, 65.59% and 73.15%. Each rounds to the printed value at one decimal (65.9, 83.0, 65.6, 73.1), so all four percentages reproduce within the half-unit tolerance. The printed counts do not test a partition on their own, because the male counts are not printed, so only the percentages were tested.

Check chk-2 (contingency, APOE ε4 row). The printed counts 89, 25, 33 and 25 were divided by the same column sizes. The results are 15.98%, 15.15%, 17.74% and 23.15%. These round to 16.0, 15.2, 17.7 and 23.1 at one decimal, so all four percentages reproduce. The row label reads "% of carriers", but the printed values reproduce only when the denominator is the full column size. This wording difference is noted here and is not a kernel finding.

Check chk-3 (subgroup weighted-mean conservation, age). The four column means were weighted by their sizes. The weighted mean is (68.2 × 557 + 72.1 × 165 + 68.6 × 186 + 74.7 × 108) / 1016 = 69.598, which rounds to the printed overall mean of 69.6 at one decimal. The same four columns give a pooled standard deviation of 8.877 under the analysis-of-variance decomposition (within-group and between-group sums of squares over N − 1), which rounds to the printed 8.9. The two values are derived from the same printed age row, so they count as one substantive check.

Row counts, taken from the script run: the sex row had 4 cells, the APOE row had 4 cells, and the age row had 4 subgroup means with one weighted-mean check and one pooled-SD check. Across the three checks, 12 percentage or mean cells were run and all 12 passed. Three substantive checks were run and sealed.

## Counterfactual Mechanism & Sensitivity Analysis

No counterfactual or sensitivity value is stated in this report. The central analyses of the article (robust linear regressions of plasma p-tau181, p-tau231 and p-tau217 on amyloid-β burden, with interaction terms, and voxel-wise tau-PET analyses) report β, t and P values. Their degrees of freedom are not printed in the retrieved text, and the corresponding table cells are not in the retrieved source. Those values were therefore not recomputed and are listed as unsealed below. The mechanism diagram in diagrams/mechanism.svg shows only the study design as described in the text.

## Falsification Checks & Alternative Explanations

The cohort sizes stated in the text are consistent with Table 1. The Aβ-/Ast- and Aβ+/Ast- columns sum to 743 (text: n = 743 Ast-), and the Aβ-/Ast+ and Aβ+/Ast+ columns sum to 273 (text: n = 273 Ast+). The total of 1,016 matches the sum of the four columns.

Items noted but not sealed, with the reason for each:

1. Regression statistics in the text (for example, plasma p-tau181 in Ast+, β = 0.34, t = 5.37, P < 0.0001). The degrees of freedom of these models are not printed in the retrieved text, so the P value cannot be tested deterministically. The unstated-df rule applies, so these items are listed as unsealed.

2. Cohort-level results in the text. For Pittsburgh the text prints β = −0.35 and describes the p-tau181 association as an increase. The sign of the printed coefficient and the verbal description do not match as written. Without the model specification and the degrees of freedom, no kernel check can decide whether this reflects a sign convention, a reversed coding or a typographical error, so it is listed as unsealed.

3. Subset sample sizes stated in the text for p-tau231 (n = 502), p-tau217 (n = 136), tau-PET (n = 147) and longitudinal tau-PET (n = 71), and for the Aβ-PET subsets (MYHAT n = 86, Pittsburgh n = 64). No table in the retrieved source prints these counts, so they could not be compared with any table. Listed as unsealed.

4. The methods state that sex and APOE ε4 were compared with Kruskal–Wallis tests. Table 1 prints no p values for these rows, so no nhst or contingency-based p check was possible.

5. The overall standard deviation of age is stated in the text but not in Table 1. Table 1 prints no overall value for education, MMSE/MoCA or the biomarker z scores. The weighted-mean conservation rule therefore applies only to age, and no sibling variable has a printed overall value to test.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the demographic percentages and the age summary in Table 1, and it covers those values only. It does not cover the regression results, the tau-PET results, the Extended Data tables or the supplementary tables, none of which were tested. Table 1 was recomputed from printed counts and means, so the percentages and pooled values are verified only at the printed precision of each value. The source article's figures were not examined. Where a value is printed only in the text, it was compared with Table 1 and not recomputed from the underlying data. The supplementary material was not retrieved.

![Study design and group classes](diagrams/mechanism.svg)
