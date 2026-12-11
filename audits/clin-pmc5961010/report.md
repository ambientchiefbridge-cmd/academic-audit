# Audit Report: Phase IIa study of the CD19 antibody MOR208 in patients with relapsed or refractory B-cell non-Hodgkin's lymphoma.

- Work ID: `clin-pmc5961010`
- Track: `clinical-trials`
- DOI: `10.1093/annonc/mdy056`
- PMCID: `PMC5961010`
- Journal: Annals of Oncology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC5961010 (`pmc_pmc5961010`, `jats_xml`, SHA-256 `c9b02d79e98283726a3ac311b233f4e33a7b5f27acde320b78ed6025d5f34cf4`). The snapshot also lists three ClinicalTrials.gov records (NCT01685008, NCT02399085, NCT02763319), which were cached but not used as an input to any check in this audit.

The study reports four lymphoma subtype cohorts in its Table 1 header: DLBCL with N = 35, FL with N = 34, other indolent NHL with N = 11, and MCL with N = 12, for a total of N = 92. These N values are printed in the table headers and were used as denominators. Footnote b of Table 1 states that the other indolent NHL cohort includes nine patients with marginal zone lymphoma and two with chronic lymphocytic leukemia, which is consistent with the printed N = 11.

The paper contains three tables and one figure. The figure was not analysed. All values below were read from the three tables in the JATS XML.

## Audited Claims & Verbatim Quotes

The central audited claims are the printed count-and-percentage cells in the three tables. Three rows were quoted verbatim: the two Table 2 rows that form the checks, and the Table 3 row that holds the two uncounted discrepancies.

The grade 3 or higher adverse event row of Table 3 reads, in the source locator, "Any grade ≥3 b 19 (54) 9 (27) 5 (46) 4 (33) 37 (40)" under the header "N = 35 N = 34 N = 11 N = 12 N = 92" (xpath `.//table-wrap[@id='mdy056-T3']`).

The objective response row of Table 2 reads "ORR (all patients) 9 (26) 10 (29) 3 (27) 0 22 (24)" (xpath `.//table-wrap[@id='mdy056-T2']`). The disease control row reads "DCR (all patients) 14 (40) 26 (76) 7 (64) 6 (50) 53 (58)" in the same table.

The ORR definition is printed as "ORR, objective response rate (complete + partial responses)." and the DCR definition as "DCR, disease control rate (complete + partial responses + stable disease)." Both are footnote text in Table 2.

## Deterministic Forensic Verification

The first pass recomputed every printed count-and-percentage cell in Tables 1 to 3 against the column denominator from the table header. This covered 230 cells. Each printed integer was compared with the exact count divided by denominator multiplied by 100, rounded half-up to an integer. 228 cells reproduced. The four ORR cells in the assessable-patients row use denominators that differ from the header N and were checked separately: 9/25, 10/30, 3/10 and 22/76 give 36, 33, 30 and 29 percent (derived), which match the printed values.

Check chk-2 (contingency kernel, reproduced clean) used the ORR table with responders and non-responders per subtype. The row totals (35, 34, 11, 12) and column totals (22 and 70) matched. The four printed ORR percentages reproduced: 26, 29, 27 and 24 percent.

Check chk-3 (contingency kernel, reproduced clean) used the DCR table with DCR responders and non-responders. The row and column totals matched (53 and 39). The five printed DCR percentages reproduced: 40, 76, 64, 50 and 58 percent. The exact values are 40.00, 76.47, 63.64, 50.00 and 57.61 percent (derived).

Two cells did not reproduce, both in the Table 3 any-grade row. The FL cell is printed as 27 percent for 9 of 34, exact 26.47 percent (derived). The other iNHL cell is printed as 46 percent for 5 of 11, exact 45.45 percent (derived). The other cells in that row (19 of 35 giving 54, 4 of 12 giving 33, and 37 of 92 giving 40) reproduce. These two cells are not counted as checks; the reasons are given below.

No p-value is printed alongside any of these tables.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow from the printed tables to the two clean checks and the two noted cells. Printed values are the numbers in the tables. Derived values are computed from the printed counts and denominators. No value was read from a figure image.

Both non-reproducing cells have exact values with a fractional part between 0.45 and 0.50 (26.47 and 45.45). If a percentage is first rounded to one decimal (26.5 and 45.5) and then rounded half-up to an integer, it prints as 27 and 46, which are the printed values. No other Table 3 cell has a fractional part in that range, so this two-step rounding reading is consistent with every printed cell in Table 3. Table 1 contains two cells of 5 of 11 that print 45, so Table 1 was not rounded the same way; the tables may have been prepared separately.

Under single-step rounding, no integer denominator gives 46 percent from a count of 5 (the window 45.5 to 46.5 percent needs a denominator between about 10.75 and 10.99, derived). That result depends on the rounding convention and does not hold under two-step rounding.

## Falsification Checks & Alternative Explanations

The clean checks carry the required `methods_quote` field, which quotes the ORR and DCR definitions printed in the Table 2 footnotes.

The two Table 3 cells were first recorded as a margin impossibility and were then reviewed against benign explanations. Each differs from its exact value by about half a percentage point (0.53 and 0.55 points, derived), and both are explained by rounding in two steps, as shown above. A denominator of 33 rather than 34 would also explain the FL cell, and a typographical slip would explain either cell. None of these changes any count in the tables. Because a rounding or typo-level explanation cannot be excluded, the cells do not support a defect verdict and are reported only as noted discrepancies.

The 228 reproducing cells show that the table layout and header denominators are otherwise consistent, so the two cells are not the result of a systematic denominator error.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two kernel checks of Table 2, supported by a full pass over 230 table cells. It covers the printed numbers in three tables of the JATS XML record. It does not cover the trial's source data, which the audit did not access, and it does not assess whether the printed percentages are correct in the underlying patient records.

Two Table 3 cells print one point above their single-step rounded values and are disclosed above as uncounted discrepancies. The figure in the paper was not analysed. The ClinicalTrials.gov records were cached but not used. The assessable-patients ORR row was checked by hand rather than by the kernel. The audit does not evaluate the clinical conclusions, the efficacy claims, or the safety interpretation of the study.
