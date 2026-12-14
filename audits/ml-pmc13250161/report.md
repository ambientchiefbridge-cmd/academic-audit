# Audit Report: Host-microbiome archetypes differentiate infection from pathogen carriage in the human lower airway.

- Work ID: `ml-pmc13250161`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-026-71863-5`
- PMCID: `PMC13250161`
- Journal: Nature Communications

## Target Work & Canonical Source Anchors

- `pmc_pmc13250161` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13250161&retmode=xml` (SHA-256: `09a54deebc05afa359c30b8a27d11441947150a081d3b6daa9129870f6fdf39d`)

The target is "Host-microbiome archetypes differentiate infection from pathogen carriage in the human lower airway" (Nature Communications, 2026). The abstract states that the authors profiled tracheal aspirates from 326 mechanically ventilated children with clinically adjudicated lower respiratory tract infection (LRTI, n = 207), incidental pathogen carriage (IPC, n = 70), or non-infectious respiratory failure (control, n = 49). The Methods state the same three group sizes. These numbers reconcile: 207 + 70 + 49 = 326.

The paper contains one table, Table 1, which compares demographic and clinical characteristics of the three groups. Its P values compare the LRTI and IPC groups only. The precheck also recorded five figures and thirteen supplements. This audit covers Table 1 and the printed group sizes. The figures, supplements and omics analyses were not recomputed.

## Audited Claims & Verbatim Quotes

Four blocks of Table 1 were audited: mortality, any antibiotic use, admission category and race. The verbatim passages used are these.

- Table 1 footnote: "P values compare LRTI and IPC groups. Fisher’s exact test used for categorical variables, and Wilcoxon rank-sum test used for continuous variables."
- Abstract: "326 mechanically ventilated children with clinically adjudicated LRTI ( n = 207), IPC ( n = 70), or non-infectious respiratory"
- Methods: "Sample sizes were LRTI n = 207, IPC n = 70, and CTRL n = 49."
- Mortality row: "Mortality, n (%) 6 (2.9) 10 (14.3) 0.001*"
- Antibiotic row: "Any antibiotic use, n (%) 205 (99.0) 64 (91.4) 0.004*"
- Admission category rows: "Admission category, n (%) 4.4e-11 Medical 206 (99.5) 52 (74.3) 29 (59.2)" and "Trauma 0 (0.0) 8 (11.4) 10 (20.4)"
- Race row: "Race, n (%) 0.53 White 122 (58.9) 39 (55.7) 27 (55.1)"

The audited claims are that the printed counts and percentages reproduce from the printed group sizes, and that the printed p-values for mortality, antibiotic use and admission category agree with the stated Fisher exact test. Printed values are the counts, percentages, group sizes and p-values in these quotes. All other values below are derived.

## Deterministic Forensic Verification

Four `contingency` checks were run. Each uses the printed LRTI and IPC counts as printed; the cell counts are printed integers, so no count was derived. The checks are:

- chk-1, mortality (6 of 207 LRTI and 10 of 70 IPC). The two-sided Fisher exact p is 0.00129 (derived). The printed value is 0.001. The rounding interval for a printed 0.001 is [0.0005, 0.0015), and 0.00129 lies inside it.
- chk-2, any antibiotic use (205 of 207 and 64 of 70). The two-sided Fisher exact p is 0.00393 (derived). The printed value is 0.004, with rounding interval [0.0035, 0.0045). The derived value lies inside it.
- chk-3, admission category (2 x 3 table with column totals 258, 11 and 8, which are derived from the rows). The exact Freeman-Halton p was computed by enumerating the 108 tables that share these margins and summing the probabilities no greater than the observed table. The result is 4.36e-11 (derived). The printed value is 4.4e-11, with rounding interval [4.35e-11, 4.45e-11). The derived value lies inside it. The Pearson chi-square p for the same table is 4.3e-12. That value does not match the printed value, and the paper states an exact test, so it was not used.
- chk-4, race (seven categories by two groups). The seven category counts sum to 207 for LRTI and 70 for IPC, matching the printed group sizes. The printed percentages for White (58.9 and 55.7) reproduce. No p-value was checked for this row, because the printed 0.53 matches a Pearson chi-square p of 0.527 (derived), while the paper states a Fisher exact test and the exact test was not computed.

Substantive checks counted toward the verdict are chk-1, chk-2, chk-3 and chk-4. The verdict needs two.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow from the printed inputs, through the exact test, to the comparison with the printed p-values.

Sensitivity threshold: a one-decimal percentage has a half-unit of 0.05 points, so a cell would be flagged only when the derived and printed values differ by more than 0.10 points. Across the 20 printed percentage cells recomputed for this audit, including the uncounted rows, the largest difference is 0.046 points (comorbidities in LRTI, 41.546 derived against 41.5 printed). No cell comes near the threshold.

Counterfactual bounds for the p-values: for the mortality row, the printed 0.001 would fail its rounding interval only if the exact p were at or above 0.0015. The derived 0.00129 is 0.00021 below that limit. For the antibiotic row, the derived 0.00393 is 0.00057 below the upper limit of 0.0045.

## Falsification Checks & Alternative Explanations

Every check carries the `methods_quote` field, which is the Table 1 footnote phrase naming Fisher's exact test.

Alternative explanations were tested. First, a Pearson chi-square test in place of the stated Fisher test. For mortality this gives p = 0.00042 uncorrected and 0.00122 with Yates correction, and for antibiotic use 0.00102 uncorrected and 0.00408 with Yates. Both corrected values also round to the printed figures, so these rows do not separate the tests. For admission category the Pearson value (4.3e-12) does not match the printed value, which supports the exact test over the chi-square approximation for that row.

Second, uncounted discrepancies. Three printed p-values differ from their Fisher values but are not counted. The sex row prints 0.49, while the Fisher p is 0.483 (derived) and the Yates chi-square p is 0.494 (derived). The Hispanic/Latino row prints 0.38, while the Fisher p is 0.313 (derived) and the Yates p is 0.382 (derived). The race row prints 0.53 against a Pearson p of 0.527 (derived) and an exact p that was not computed. The sex and Hispanic rows are both above 0.05 under both the printed and the Fisher values, so the significance decision does not change, and they are recorded here only as discrepancies. The printed values for comorbidities (0.13 against Fisher 0.126) and prior antibiotics (0.14 against Fisher 0.138) match and were not counted as checks.

Third, whole-row duplication. No two Table 1 rows repeat each other's values, so no cloned tuple was found.

Fourth, continuous rows. The median and IQR rows (age, ventilator days, ICU and hospital length of stay) report Wilcoxon p-values that cannot be recomputed from medians and IQRs alone. They were not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, limited to four contingency checks on Table 1 rows and the group sizes stated in the abstract and Methods. Three of the four checks test a printed p-value, and all three reproduce under the stated exact test. The fourth tests count sums and percentages only.

Not examined: the five figures; the thirteen supplements recorded by the precheck; the single GitHub repository recorded by the precheck, for which no paper-code drift check was run; the differential expression and classifier results, including the AUC values and their confidence intervals, which were not recomputed; and the continuous Wilcoxon p-values. The audit does not assess the biological interpretation. The conclusions in this report concern only the printed values in Table 1 and the group sizes stated in the text.
