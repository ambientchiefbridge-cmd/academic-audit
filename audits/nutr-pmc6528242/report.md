# Audit Report: Acute kidney injury is associated with impaired cognition and chronic kidney disease in a prospective cohort of children with severe malaria.

- Work ID: `nutr-pmc6528242`
- Track: `nutrition-epi`
- DOI: `10.1186/s12916-019-1332-7`
- PMCID: `PMC6528242`
- Journal: BMC medicine

## Target Work & Canonical Source Anchors

The audited article is a prospective cohort report on acute kidney injury (AKI) in Ugandan children admitted with cerebral malaria (CM) or severe malarial anemia (SMA), with age-matched community children (CC) used to estimate baseline creatinine. The group sizes printed in the table headers are CC 173 (Table 1), SMA 219, and CM 260 (Table 2 and Table 3 headers). The canonical source is the PMC JATS XML recorded as `pmc_pmc6528242`, with SHA-256 `874fce84a24eef97a9b18d14d7e1f83c3e4f47685abe4403091f49e47fff4b03`. Tables 1 to 3 and the Results and Methods text were read from that XML. The supplementary Additional file 1 is not in the cached source, so no statement in this report relies on it. No figure was read, and no value here was taken from a figure image.

Labels used below: "printed" means a value that appears in the paper. "Derived" means a value this audit computed from printed counts or printed statistics, using Python with SciPy for the chi-square and Fisher tests.

## Audited Claims & Verbatim Quotes

The audit examined the denominators of the Table 1 rows and the printed test statistics attached to several count comparisons. The anchoring passages are:

- Table 1 footnote 1: "Assessed on survivors ( n = 218 in SMA, n = 228 in CM)".
- Table 1 maternal education row: "Maternal education level, no. (%) 1 Primary 6 or lower 47 (27.2) 88 (38.6) 80 (36.7) 0.348".
- Table 1 female sex row: "Female sex, (%) no. 94 (54.3) 86 (39.3) 107 (41.2) 0.006".
- Results paragraph: "In-hospital mortality was 11.9% ( n = 20/168) for children with AKI compared to 4.2% ( n = 13/311) in children without AKI ( p = 0.001)".
- Results paragraph on chronic kidney disease: "odds ratio for CKD 2.81 [95% CI 1.02, 7.73]".

The paternal education row was used as a comparison row. Its printed counts are CC 24, 33, 90, 26; SMA 50, 31, 98, 39; CM 38, 40, 98, 52, with printed p 0.076.

## Deterministic Forensic Verification

Three kernel checks were entered in the bundle, and all three reproduced. A fourth computation (the CKD odds ratio) is reported below but is not a kernel check.

1. Paternal education row, Table 1 (REPRODUCED_CLEAN). The printed counts sum to 173 (CC), 218 (SMA), and 228 (CM), matching the header n for CC and the footnote 1 survivor totals for SMA and CM. All twelve printed percentages reproduce at one decimal with those denominators (for example 50/218 = 22.9 percent and 52/228 = 22.8 percent). The printed p of 0.076 is reproduced by a three-group uncorrected chi-square on the printed counts (derived 0.0757).
2. Female sex, Table 1 (REPRODUCED_CLEAN). Counts of 94 of 173, 86 of 219, and 107 of 260 give a derived uncorrected chi-square p of 0.0057, which matches the printed 0.006 at three decimals.
3. In-hospital mortality, Results (REPRODUCED_CLEAN). Counts of 20 of 168 and 13 of 311 give a derived uncorrected Pearson chi-square p of 0.0014, which matches the printed 0.001. The two-sided Fisher exact p of 0.0022 is not the printed value. The significance decision is the same under either test.
4. Not a kernel check. Derived from the printed counts 9 of 119 (AKI) and 7 of 247 (no AKI) for chronic kidney disease: odds ratio 2.805 (printed 2.81) and Woolf 95 percent interval 1.018 to 7.727 (printed 1.02 to 7.73). The printed interval is consistent with the derived one.

Other printed p-values were recomputed for the categorical rows of Tables 2 and 3 and for the three-group maternal education row of Table 1. Each either reproduced at the printed precision under the uncorrected chi-square or the Fisher test, or differed without changing the decision at alpha 0.05. The maternal education row p (derived 0.3483, printed 0.348) reproduced.

Printed values that were seen but not counted:

- Table 1, maternal education row. The printed counts sum to 173 (CC), 228 (SMA), and 218 (CM), while footnote 1 gives survivor totals of 218 (SMA) and 228 (CM), and the SMA header n is 219. The printed SMA percentages reproduce with denominator 228 (88/228 = 38.6 percent) and the CM percentages with 218 (80/218 = 36.7 percent). If the SMA and CM columns of this one row are exchanged, both totals match the footnote and the paternal row. A column exchange within one row is a transcription-level explanation, and the chi-square p of 0.348 is unchanged by it, so this row is not counted.
- Table 2, SMA oxygen, No AKI cell printed as 22 (6.7 percent). Derived 22/164 is 13.4 percent. This is a single printed value. Its printed p of 0.160 compares with a derived 0.897 (chi-square) and 1.000 (Fisher); both are non-significant.
- Results, quinine arm: "34.7% (n = 133)". Derived 133/326 is 40.8 percent, while 113/326 is 34.7 percent. The total of 168 AKI cases minus the 55 artemisinin cases gives 113, which is also the denominator under which the same paragraph's 14 deaths are 12.4 percent. Single printed value.
- Results, transfusion details: "107 children, with 104 (96.3%)". Derived 104/107 is 97.2 percent; 96.3 percent corresponds to 104/108. Single printed value.
- Table 3, CM AKI, HIV-infected "4 (4.0)". Derived 4/113 is 3.5 percent. The printed p of 0.165 compares with a derived 0.170 (Fisher); the decision is unchanged.
- Table 1, child any education: printed percentages reproduce only with denominators 172, 213, and 223, not with the header or footnote group sizes. Printed p 0.008 compares with a derived 0.003 to 0.004; both are significant. The implied missing-data pattern is not disclosed, so the row is not counted.
- Results, severe AKI (stage 2 or 3) in CM versus SMA: printed OR 2.37 (1.38, 4.08), p 0.010. Unadjusted derived from 52/260 versus 20/219 is OR 2.49 (1.43, 4.32), p 0.0009. The model covariates are not printed in the text, so the comparison cannot be recomputed deterministically.
- Results, neurologic deficit in CM survivors: 82 cases at 36.4 percent implies a denominator of 225 (82/225 = 36.4 percent). The footnote survivor total is 228, and 82/228 is 36.0 percent. The three-child difference is not explained in the text.
- Typographic items not counted: Table 1 LDH in SMA has median 162 printed outside its interquartile range (232, 311); Table 3 CM AKI glucose IQR is printed as (4.6, 4.6); Table 1 bilirubin CM is printed as "1.6 (0.9. 2.7)"; Table 3 CM hemoglobinuria 10 (6.9 percent) derives to 6.8 percent on 147, a difference below the 0.2-point tolerance.

Sensitivity thresholds. For one-decimal percentages, the kernel tolerance is 2 times the half-unit, or 0.1 percentage points. In the paternal row, every printed percentage lies within that tolerance of the derived value under the footnote denominators. These thresholds are derived.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram for the Table 1 education-row denominators](diagrams/mechanism.svg)

The diagram compares the totals of the two Table 1 education rows with the footnote survivor totals. The paternal row, which is counted, sums to 218 (SMA) and 228 (CM), matching footnote 1. The maternal row, which is not counted, sums to the same two values in the opposite columns. If the footnote totals were applied to the maternal row as printed, the SMA percentages would be 40.4, 21.6, 36.7, and 6.0, and the CM percentages 35.1, 19.7, 36.4, and 4.4 (derived). If instead the SMA and CM columns of the maternal row are exchanged, its totals and printed percentages agree with the footnote. The printed p of 0.348 is identical under both readings, because a chi-square statistic does not depend on the order of the groups.

For the counted checks, the sensitivity is small. The sex row p of 0.0057 and the mortality p of 0.0014 are well inside the rounding intervals of the printed 0.006 and 0.001 under the uncorrected chi-square; the Fisher p of 0.0022 for mortality would print as 0.002 but gives the same decision. Printed values are used throughout except where labelled as derived.

## Falsification Checks & Alternative Explanations

Each counted check carries the methods quote from the Table 1 footnote, which names Pearson's chi-square or Fisher's exact test for count measures. The test choice was varied for every counted row, and the significance decision did not change under either test.

The maternal education row was considered as a candidate finding and was not counted. Its row totals are impossible against the SMA header n of 219 as printed, but an exchange of the SMA and CM columns in that single row reproduces the footnote totals, the paternal-row totals, and all printed percentages, and it leaves the printed p unchanged. That is a transcription-level explanation that the audit rules exclude from findings. Missing data do not explain the row, because both education rows contain a "Not known" category. Whole-row duplication was checked and is absent: the maternal and paternal rows are not copies of one another. The cached JATS XML is the canonical source; the publisher PDF was not checked, so the statements apply to the XML.

## Limitations & Scope of Verdict

The overall verdict, REPRODUCED_CLEAN, covers the three counted checks: the paternal education row, the sex row, and the in-hospital mortality comparison. The maternal education row discrepancy and the other items listed as not counted are reported for the reader and are outside the verdict. The verdict does not address the clinical conclusions of the paper.

Not checked: the adjusted logistic and Cox models (aOR and aHR values for AKI and neurocognition, retinopathy, and cerebrospinal fluid albumin), the Additional file 1 tables S1 to S13, the three figures, and the rank-based comparisons of continuous variables, which cannot be recomputed from medians and interquartile ranges alone. The Results statements on prerenal azotemia percentages were not checked because their counts are not printed.

The verdict does not rest on any intent or character judgement. It describes only printed counts, printed denominators, and deterministic recomputation.
