# Audit Report: Immunological maladaptation preceding spontaneous preterm birth in human pregnancies.

- Work ID: `ml-pmc13408597`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-026-75605-5`
- PMCID: `PMC13408597`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is the 2026 Nature Communications article on immunological maladaptation preceding spontaneous preterm birth (sPTB). The canonical source is the PMC JATS XML for PMC13408597, pinned in `source_snapshot.json` by SHA-256 `0aaf3b095294613488ba891b0f68f5d604b4415c6be14539de467e3e73c4002b`. The Table 1 header reads PRINCE (N = 761), with term-birth (TB, N = 46) and sPTB (N = 24) comparison columns. Table 2 describes a single-cell RNA sequencing subset in which each group has N = 5 in each of two pregnancies. Figures and the model results (ROC curves, AUC, stacked-model weights, GSEA) were not used as sources of values in this audit.

## Audited Claims & Verbatim Quotes

Three contingency checks are sealed, each anchored to the full text of one printed table (`table-wrap` Tab1 for Table 1, Tab2 for Table 2). Each printed count, denominator and percentage is bound to its cell in `input_bindings` of `proof.json`. The Table 1 header supplies the denominators 761, 46 and 24. The Table 2 header supplies the denominator 5. The methods quotation recorded for each check is the printed column label "N (Percentage) or Median [Interquartile Range]", which states the format of the percentages being checked. The Table 1 footnote states the test used for the TB versus sPTB comparison: "TB and sPTB groups were compared using a t -test. Two-sided p-values are provided." The JATS source spaces the hyphen as "t -test".

## Deterministic Forensic Verification

Rows run: 31 printed percentages in the three tables, plus the seven printed p-values in Table 1. Rows sealed: 31 percentages in three contingency checks (chk-1: 11 cells; chk-2: 4 cells; chk-3: 16 cells). All three are REPRODUCED_CLEAN. Each percentage was recomputed as count divided by denominator and rounded to the printed decimals. The kernel compared each recomputed value with the printed value.

Table 1, TB and sPTB columns (chk-1, denominators 46 and 24): nulliparous 20 of 46 gives 43.5% and 12 of 24 gives 50%; vaginal birth sPTB 12 of 24 gives 50%; infant female 31 of 46 gives 67.4% and 12 of 24 gives 50%; gestational diabetes 3 of 46 gives 6.5% and 0 of 24 gives 0%; hyper-/hypothyroidism 3 of 46 gives 6.5% and 1 of 24 gives 4.2%; pre-existing hypertension 1 of 46 gives 2.2% and 0 of 24 gives 0%. The TB vaginal birth cell (34 of 46, printed as 73.1%) is excluded from the sealed items because it does not reproduce.

Table 1, PRINCE column (chk-2, denominator 761): nulliparous 338 gives 44.4%, gestational diabetes 34 gives 4.5%, hyper-/hypothyroidism 77 gives 10.1%, pre-existing hypertension 6 gives 0.8%. The overall vaginal birth, infant sex and history cells do not reproduce over 761 and are excluded (see Falsification Checks).

Table 2 (chk-3, denominator 5 per group): all 16 printed percentages reproduce, for example 4 of 5 gives 80.0% and 1 of 5 gives 20.0%, and 0 of 5 gives 0.0%.

The seven p-values in Table 1 were also checked in prose, not sealed. Each printed p reproduces to four decimals under a two-sided Student t-test on 0/1 indicators from the printed counts (for example vaginal birth, 34 of 46 versus 12 of 24, derived t = 2.0308 with df 68, recomputed p = 0.0462). The statistic is derived, not printed, so the nhst kernel cannot bind it to a source cell; the row is therefore recorded as inconclusive in `examination_inventory`. Welch's test, a pooled z-test and Fisher's exact test give different p-values for the same counts (Welch gives 0.0589 for vaginal birth), so the printed p-values match the equal-variance procedure named in the footnote.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentages in the sealed checks reproduce at the printed precision, so no counterfactual value is needed to explain them. The excluded TB vaginal birth cell is 34 of 46, which is 73.91%. No integer count out of 46 gives 73.1%: 33 of 46 gives 71.74% and 34 of 46 gives 73.91%. The printed value would therefore require a denominator other than 46 with a count other than 34, and the printed p-value of 0.0462 is reproduced with 34 of 46, so the count is taken as corroborated.

The three overall-column cells that do not reproduce over N = 761 are: vaginal birth 563 of 761 gives 73.98% against a printed 75.8% (563 of 743 gives 75.77%); infant female 372 of 761 gives 48.88% against a printed 49.5% (372 of 751 gives 49.53%); and history 18 of 761 gives 2.37% against a printed 4.3% (18 of 423 gives 4.26%). The denominators 743, 751 and 423 are inferred from the printed percentages, not printed by the paper. The 423 figure equals 761 minus the 338 nulliparous women. The rounding interval for each printed value is half a unit in its last printed decimal, and none of the three intervals contains the value over 761.

Values in this section are printed where the paper prints them and derived where I computed them from printed counts. No figure image was read for a value.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted. None of these is treated as a finding, and none is included in `checks`.

1. Table 1, TB vaginal birth, printed 73.1%, computed 73.9% from 34 of 46. A single-cell percentage contradicted by its own count, which the printed p-value corroborates. Not counted.
2. Table 1, overall vaginal birth, printed 75.8%, computed 74.0% from 563 of 761. The printed value reproduces over 743, a denominator the table does not disclose. Not counted.
3. Table 1, overall infant sex, printed 49.5%, computed 48.9% from 372 of 761. The printed value reproduces over 751, undisclosed. Not counted.
4. Table 1, overall history of preterm birth, printed 4.3%, computed 2.4% from 18 of 761. The printed value reproduces over 423 multiparous women, a subgroup the table does not state. The subgroup-based TB (4 of 26 = 15.4%) and sPTB (2 of 12 = 16.7%) history cells reproduce under the same inferred denominators. Not counted.
5. Table 2 and the Figure 4 legend. Table 2 lists four groups of five pregnancies, which is 20 entries. The Figure 4 legend describes the single-cell data as "18 total samples". The text says two pregnancies from the same woman are included in a unified cohort, and the legend does not reconcile the two numbers. Not counted.
6. Typesetting. Several decimal points appear as commas in the JATS text (for example "32,74", "39,9", "563 (75,8%)"). These are formatting artefacts. Not counted.

Alternative explanations considered. Undisclosed missing data is the most likely explanation for discrepancies 2 and 3, because both are overall-column cells that reproduce under slightly smaller denominators. A typesetting or transcription slip is the most likely explanation for discrepancy 1. For discrepancy 4, the history percentages match a multiparous subgroup, which is a reasonable reading but not one the table states.

The test itself is a further point. The footnote names a t-test. The printed p-values reproduce only under the equal-variance t-test applied to 0/1 indicators. That procedure is commonly regarded as an approximation for binary outcomes, and the paper does not state why it was preferred to a chi-square or Fisher test. This audit confirms that the printed p-values come from that procedure. It does not judge whether that procedure is the most appropriate test for these outcomes.

## Limitations & Scope of Verdict

The verdict covers 31 printed percentages in Tables 1 and 2, sealed as three checks, and the seven Table 1 p-values checked in prose. It does not cover the machine-learning results, including the ROC curves, AUC values, stacked-model weights, feature counts and GSEA outputs, because these cannot be recomputed from printed numbers alone. It does not cover any figure-derived value. The raw data, the analysis code and the supplementary files were not examined. Precheck reports one linked GitHub repository, and the paper-code drift check was not run against it. The verdict does not state that the model results are correct or incorrect. It states that the printed percentages in the sealed checks reproduce from the printed counts and denominators at the printed precision, and it lists the discrepancies above that were not counted.
