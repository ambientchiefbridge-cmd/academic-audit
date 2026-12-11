# Audit Report: The Hartung-Knapp-Sidik-Jonkman method for random effects meta-analysis is straightforward and considerably outperforms the standard DerSimonian-Laird method

- Work ID: `clin-pmc4015721`
- Track: `clinical-trials`
- DOI: `10.1186/1471-2288-14-25`
- PMCID: `PMC4015721`
- Journal: BMC Medical Research Methodology

## Target Work & Canonical Source Anchors

- `pmc_pmc4015721` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4015721&retmode=xml` (SHA-256: `56e233c268198d523a02a7ffa6b660e5340a387a3d865de2b10c51af1e329eeb`)

This methodological study by Joanna IntHout, John P. A. Ioannidis, and George F. Borm compares the DerSimonian-Laird (DL) and Hartung-Knapp-Sidik-Jonkman (HKSJ) random-effects meta-analysis methods across Monte Carlo simulations (2 to 20 trials, 10,000 iterations per scenario) and an empirical sample of 689 meta-analyses (255 continuous and 434 dichotomous outcomes, each with at least three studies) drawn from the 2012 issues of the Cochrane Database of Systematic Reviews (CDSR). The paper also presents two worked DL-to-HKSJ conversion examples using published Cochrane reviews: zinc for the common cold (5 studies, 513 participants, continuous standardized mean difference) and allogeneic hematopoietic cell transplantation for acute lymphoblastic leukemia (10 studies, hazard ratios). Canonical JATS XML metadata record receipt on 2013-11-04, acceptance on 2014-01-06 (63-day turnaround), and publication on 2014-02-18, with no clinical trial NCT identifiers or deposited raw microdata.

## Audited Claims & Verbatim Quotes

All quotes below were extracted verbatim from `pmc_pmc4015721` via `python tools/desk.py quote`:

1. **Table 2, Continuous Subgroup (`Ratio > 5, <= 5 studies`, `N = 46`)**:
   > "test not significant, positive DL test Continuous All 255 130 (51.0) 102 (40.0) 31/130 (23.8) Ratio > 5, < = 5 studies 46 22 (47.8) 13 (28.3) 13/22 (59.1) Dichotomous All 434 185 (42.6) 147 (33.9) 48/185 (25.9)"
2. **Results prose for Continuous Subgroup (`Ratio > 5, <= 5 studies`)**:
   > "meta-analyses based on at most five studies and with large ratios between the study sizes (ratio > 5) 13 (59.1%) of the 22 meta-analyses significant with the DL method were not significant with the HKSJ method and none of the meta-analyses was only significant with the HKSJ method."
3. **Results prose for Continuous `All` (`N = 255`)**:
   > "Of the 130 meta-analyses that were significant with the DL method, 31 (23.8%) were not significant with the HKSJ method, while three meta-analyses were significant with the HKSJ method but not with the DL method."
4. **Results summary prose (`N = 689`)**:
   > "Summarizing, the DL method resulted in statistically significant results in 315/689 (45.7%) of the meta-analyses; 79 of these 315 “positive” DL results (25.1%) were not significant with the HKSJ method, while the opposite scenario (significant only by HKSJ) was rarely seen (14 meta-analyses)."
5. **Worked R `metafor` Examples (Tables 5 and 6)**:
   > "example (Hartung-Knapp-Sidik-Jonkman method) Estimate SE t-value p-value CI.LB CI.UB R output -0.3938 0.2254 -1.7473 0.1555 -1.0195 0.2319"
   > "R output -0.1458 0.0470 -3.1031 0.0127 -0.2521 -0.0395 After back-transformation 0.8643 0.7772 0.9613"

## Deterministic Forensic Verification

Ten deterministic kernel checks in `proof.json` verified both the empirical CDSR 2012 contingency tables and the worked R examples:

- **`table2_continuous_subgroup_margin` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: For Continuous meta-analyses with `Ratio > 5` and `<= 5` studies (`N = 46`), `DL+ = 22`, `DL+ & HKSJ- = 13`, and `DL- & HKSJ+ = 0` uniquely determine the 2x2 table `[[9, 13], [0, 24]]`. Column totals are `[9, 37]`, meaning `HKSJ test significant` must be `9` (`19.6%` of `46`), whereas Table 2 prints `13 (28.3)` (a 4-count, +8.7 percentage-point discrepancy).
- **`cochrane_overall_summary_margin` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Pooling Table 2's `Continuous All` (`N = 255`) and `Dichotomous All` (`N = 434`) gives `N = 689`, `DL+ = 315`, `DL+ & HKSJ- = 79`, `DL+ & HKSJ+ = 236`, and `HKSJ+ = 102 + 147 = 249`. Thus `DL- & HKSJ+` must equal `249 - 236 = 13` (`3` continuous + `10` dichotomous), contradicting the prose value of `14` (which implies `250` total HKSJ-significant meta-analyses).
- **Verified clean checks (`REPRODUCED_CLEAN`)**: Table 2 Row 1 (`N = 255`, `[[99, 31], [3, 122]]`), Row 3 (`N = 434`, `[[137, 48], [10, 239]]`), and Row 4 (`N = 76`, `[[14, 14], [1, 47]]`) satisfy exact 2x2 margin and percentage conservation. For Example 1 (Table 5), `t = -1.7473` (`df = 4`) reproduces `p = 0.155506` (reported `0.1555`), and `beta = -0.3938`, `SE = 0.2254` reproduce the 95% CI `[-1.0196, 0.2320]` (reported `[-1.0195, 0.2319]`). For Example 2 (Table 6), `t = -3.1031` (`df = 9`) reproduces `p = 0.012659` (reported `0.0127`), and `HR = 0.8643` matches the geometric midpoint `sqrt(0.7772 * 0.9613) = 0.86436` (asymmetry `z = 0.0013`). The JATS review chronology (63-day turnaround) is also clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 2 Row 2 (`N = 46`), `13` appears identically in both the `HKSJ test significant` column (`13 (28.3)`) and the `HKSJ test not significant, positive DL test` column (`13/22 (59.1)`). Under exact conservation, `22 - 13 = 9` (`19.6%`) meta-analyses remained significant under both DL and HKSJ. Copying `13` from the `DL+ & HKSJ-` count (`13/22`) into the `HKSJ test significant` cell (`13/46 = 28.3%`) instead of `9` (`9/46 = 19.6%`) accounts for the exact numeric discrepancy without requiring any hidden data exclusions. Notably, the corrected continuous subgroup rate (`19.6%`) aligns closely with the neighboring dichotomous subgroup rate (`15/76 = 19.7%`). In the overall summary across 689 meta-analyses, `3 + 10 = 13` HKSJ-only cases match Table 2 (`249 - 236 = 13`); adding the `1` HKSJ-only case from the `N = 76` dichotomous subgroup (`3 + 10 + 1 = 14`) accounts for the 1-count excess in the summary prose.

## Falsification Checks & Alternative Explanations

We tested benign explanations for both margin inconsistencies against the Table 2 footnotes and Results text:

1. **Disjoint subgroup or external sample**: The Table 2 footnote explicitly defines `Ratio >5, <= 5 studies` as `"a selection of these meta-analyses based on at most five studies, where the ratio of the largest vs. the smallest trial size was > 5"`, establishing that the `N = 46` group is a strict subset of the `N = 255` `Continuous All` group. No missingness, exclusions, or alternative alpha levels are disclosed.
2. **Error in the `"none"` HKSJ-only statement**: Even if the prose statement `"none of the meta-analyses was only significant with the HKSJ method"` were discounted, achieving `13` HKSJ-significant cases out of `N = 46` when `DL+ & HKSJ+ = 9` would require `13 - 9 = 4` HKSJ-only significant meta-analyses in the subset. However, the entire `N = 255` `Continuous All` parent set contains only `3` HKSJ-only significant meta-analyses (`102 - (130 - 31) = 3`), making `4` HKSJ-only cases in a strict subset mathematically impossible.
3. **Different denominator in the summary sentence**: The `"Summarizing"` sentence explicitly specifies `315/689` (`130 + 185 = 315`, `255 + 434 = 689`) and `79/315` (`31 + 48 = 79`), proving the summary aggregates the exact two `All` rows of Table 2 (`102 + 147 = 249` HKSJ-significant, leaving `13` HKSJ-only cases).

## Limitations & Scope of Verdict

This audit verified all arithmetic, contingency margins, test statistics, confidence intervals, and review metadata available in the canonical JATS XML (`PMC4015721`). The underlying 689 Cochrane 2012 meta-analysis dataset and the SAS 9.2 Monte Carlo simulation code (Table 1 and Figure 1) are not deposited in the canonical record and were not re-executed; Table 1 cell ranges and Tables 3–4 step-by-step rounded calculations were checked for internal consistency and matched within stated rounding precision. The confirmed findings establish arithmetic and transcription conservation errors in Table 2 Row 2 (`13` vs `9` HKSJ-significant continuous subgroup studies) and the empirical summary text (`14` vs `13` HKSJ-only studies) without altering the paper's methodological conclusion that HKSJ reduces false-positive rates relative to DL.
