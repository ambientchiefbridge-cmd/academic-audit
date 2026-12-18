# Audit Report: Real-world study of overall survival with palbociclib plus aromatase inhibitor in HR+/HER2- metastatic breast cancer.

- Work ID: `appl-pmc9553912`
- Track: `applied-econ`
- DOI and journal: as recorded in `proof.json` (npj Breast Cancer)
- PMCID: `PMC9553912`

## Target Work & Canonical Source Anchors

This is a retrospective real-world comparison of first-line palbociclib plus an aromatase inhibitor (AI) against an AI alone in women with hormone-receptor-positive, HER2-negative metastatic breast cancer. The unadjusted full cohort includes 1324 palbociclib patients and 1564 AI-alone patients. After stabilized inverse probability of treatment weighting (sIPTW) the arms contain 1572 and 1137 patients, and after propensity score matching (PSM) each arm contains 939 patients. The article prints three tables with counts and percentages, seven figures, and a ClinicalTrials.gov identifier (NCT05361655).

The canonical sources are the PubMed Central JATS XML for PMC9553912 (cached as `PMC9553912_fullText.xml`) and the ClinicalTrials.gov record for NCT05361655 (cached as `NCT05361655.json`). The article contains no middle-dot decimal notation, so the JATS decimals bind to the kernel without special handling.

## Audited Claims & Verbatim Quotes

The checks test printed counts, printed percentages, and printed hazard ratio intervals. Each locator below is a verbatim JATS passage returned by `desk.py quote`.

- Table 3, sIPTW cohort, palbociclib arm: "768 (48.9) 741 (65.1)" with the first-line row of 804 patients (checks chk-1 and chk-2 use the same locator).
- Table 1, age group block, unadjusted cohort: "48 (3.6) 41 (2.6)" and "468 (35.4) 375 (24.0)" (chk-3 and chk-4).
- Table 2, disease stage block, PSM cohort: "114 (12.1) 121 (12.9)" (chk-5).
- Table 2, ECOG block, PSM cohort: "273 (29.1) 304 (32.4)" (chk-6).
- Table 2, interval from diagnosis block, unadjusted palbociclib arm: "541 (40.9) 464 (29.7)" (chk-7).
- Table 1, sex block, sIPTW palbociclib arm: "17 (1.1) 12 (1.0)" (chk-8).
- Results, full cohort: "0.67 [0.60–0.76]" with P < 0.0001 for median overall survival (chk-9).
- Results, sIPTW cohort: "0.76 [0.65–0.87]" with P < 0.0001 (chk-10).

## Deterministic Forensic Verification

Ten substantive checks were sealed, and all ten returned REPRODUCED_CLEAN.

- Partition checks (chk-1 to chk-8): the mutually exclusive categories in each block were summed and compared with the printed arm total. chk-1 and chk-2 cover the second-line split in Table 3 (804 + 768 = 1572; 396 + 741 = 1137). chk-3 to chk-8 cover age group, disease stage, ECOG, interval from diagnosis, and sex blocks in Tables 1 and 2 across the unadjusted, sIPTW and PSM cohorts.
- Hazard ratio checks (chk-9 and chk-10): the log-scale midpoint of each printed interval was compared with the printed ratio, and the printed P < 0.0001 was compared with the decision implied by the interval. Neither check produced a contradiction.

Run counts. Forty-eight block-by-column partitions were run in Tables 1 and 2, covering eight blocks and six arm-cohort columns. Forty-six conserved to the printed column total and two did not, as described in the falsification section. Six of the forty-eight were sealed (chk-3 to chk-8). The two Table 3 splits (chk-1 and chk-2) were run separately, so eight partition checks are sealed in total. The insurance block was excluded because its rows overlap, and the binary clinical rows were excluded because they are not partitions.

Percentage recomputation. Each printed count in Tables 1 and 2 was divided by its column total, giving 234 printed cells. Twenty-three of those differ from the recomputed value by more than half a unit in the last printed place. The largest excess beyond the half-unit bound is 0.029 percentage points (age 75 or older, sIPTW AI-alone arm), which is below the 0.2-point tolerance. The six Table 3 percentages for each arm were also recomputed, and all twelve reproduce except the AI-alone any second-line cell (741, printed 65.1, recomputed 65.17), which misses by 0.02 points. Sealed checks are counted separately from these recomputations.

Derived values. Column totals were taken from the printed table headers. Partition sums and recomputed percentages are derived by the audit arithmetic. Counts, percentages, confidence intervals and P values are printed in the paper. No value was read from a figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts and printed intervals to the kernel checks. A printed count is treated as an exact integer and a printed percentage as a value with a half-unit bound in its last printed place.

For the second-line split in Table 3, the sums 804 + 768 and 396 + 741 are exact integers, so no rounding bound is needed. For the AI-alone any second-line percentage, the bound on 741/1137 is 65.05 to 65.15 percent under the half-unit rule. The recomputed value, 65.17, lies 0.02 points above that bound. Changing the denominator to the first-line-plus-second-line total of 1137 does not alter this value, so no alternative denominator removes the miss.

For the hazard ratio checks, the printed ratios and interval limits were each perturbed by their own half-unit bounds (0.005 at two decimals). The log-scale midpoint of the unadjusted interval is 0.6753, about 0.005 above the printed ratio of 0.67. The check passes at the edge of the rounding bound, with little slack, and the sealed result depends on the printed endpoints being exact to the last digit. For the sIPTW interval, the implied Wald P at the printed values is 0.00022, against a printed bound of P < 0.0001. Across the rounding grid the implied P runs from 0.00008 to 0.00058, so the printed bound is reachable only at the low corner of the grid. The significance decision is unchanged in every case. These are recorded as near-threshold items, not as discrepancies.

## Falsification Checks & Alternative Explanations

The two partition failures in the baseline tables are recorded here with their derived implications. Neither was sealed as a passing check, and both are listed for reviewer attention.

- Race/ethnicity, sIPTW AI-alone arm. The printed counts 766, 96 and 274 sum to 1136, against a printed column total of 1137. The printed percentage for the Black row, 8.5, is consistent with a count of 97 (97/1137 = 8.53) but not with the printed 96 (96/1137 = 8.44). A single cell therefore appears inconsistent with its own percentage and with the column total. The cell cannot be fixed from the printed values alone, so the paper's own count is retained here.
- Number of metastatic sites, sIPTW palbociclib arm. The printed counts 793, 352, 158, 51, 33 and 186 sum to 1573, one above the printed column total of 1572. The printed percentage for the 4-site row, 3.3, is consistent with a count of 52 (52/1572 = 3.31) but not with the printed 51 (51/1572 = 3.24). The cell that carries the extra patient cannot be identified from the printed values, because a count of 185 in the not-documented row would also reconcile the total while keeping the 4-site count at 51.

The AI-alone second-line percentage (65.1 against 65.17) is within the 0.2-point tolerance and is listed for completeness.

Alternative explanations. For the unadjusted hazard ratio, the paper does not describe the model used for the unweighted estimate. The sealed check therefore tests only the interval symmetry and the printed P decision, and it does not assume a particular model. For the partition checks, the sIPTW and PSM denominators are the printed arm totals; no missing-data rule is stated in the table footnotes, and none was inferred.

Other recorded items. The NCI comorbidity mean rows and the binary clinical rows were not tested for conservation because they are means or overlapping indicators. The insurance block was not tested because its categories overlap. Kaplan-Meier figures were not read, and no value was taken from them.

## Limitations & Scope of Verdict

The verdict covers only the sealed checks: ten recomputations of printed counts and printed intervals. It does not evaluate confounding control, the choice of comparison group, the weighting or matching models, or whether the real-world data source supports the causal reading. The study is retrospective and observational, and the paper describes its sensitivity analyses as such.

Two baseline partitions did not conserve to the printed column totals, and both are described above. Because they were not sealed as passing checks, the verdict is limited to the ten sealed checks and does not extend to those two blocks. The supplement and the abstract were not analysed, and no supplement file was found in the cached source.

The analysis treats printed percentages as rounded to the last printed place. Where a printed percentage was not reproduced within that bound, the difference is described in the percentage-recomputation paragraph rather than sealed.
