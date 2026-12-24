# Forensic Audit Report: appl-pmc10031179 (PMC10031179)

Overall verdict: REPRODUCED_CLEAN (four deterministic kernel checks pass on the canonical JATS XML record, with secondary reporting discrepancies in the Springer electronic supplement documented below without raw-data resolution).

## Target Work & Canonical Source Anchors

- Work ID: appl-pmc10031179
- Track and stratum: applied-econ, stratified_random
- Title: The Local and Aggregated Impacts of Stay-at-Home Orders on State Level Unemployment Outcomes
- Authors: Allen S. Bellas (ORCID 0000-0003-2329-9706, Metropolitan State University, ROR 056rp9e47) and Lea-Rachel D. Kosnik (ORCID 0000-0001-7307-1756, University of Missouri-St. Louis, ROR 037cnag11)
- Journal: Eastern Economic Journal (ISSN 0094-5056), vol. 49, no. 2, pp. 142-155, published online 2023-03-22
- Identifiers: PMCID PMC10031179, PMID 37051463, DOI 10.1057/s41302-023-00243-4
- Handling editors in JATS XML: none listed (0 editor contrib entries; 2 author contrib entries verified)
- Review timeline in JATS XML: received date absent, accepted date absent, epub 2023-03-22, turnaround days unavailable
- Canonical JATS XML source URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10031179&retmode=xml
- Canonical JATS XML SHA-256: 2885884e499836869b5d838b79cae5d98f9aa91134387eb095ec4681b4465aa3
- Priority profile associations: zero confirmed links, zero clean links, and zero related catalog works (prior finding contagion score 0.0)

Supplementary files listed in the JATS XML were also fetched locally into the unversioned cache for inspection (never committed as PDF binaries):

- 41302_2023_243_MOESM1_ESM.pdf (142,863 bytes, 8 pages, SHA-256 f2a4ebb8411d47c1e36dcbf0decdf5db267557075dbdd48a067c9ca34bb17412) from https://static-content.springer.com/esm/art%3A10.1057%2Fs41302-023-00243-4/MediaObjects/41302_2023_243_MOESM1_ESM.pdf
- 41302_2023_243_MOESM2_ESM.pdf (1,879,999 bytes, 26 pages, SHA-256 a7cd8e3e1c2a6013bf36c152e465feddb57b84bfb43710add2b1714913c52db5), containing state-level unemployment rate and claims plots

No funding group, competing-interest statement, or ClinicalTrials.gov identifier appears in the JATS XML. Crossref metadata for DOI 10.1057/s41302-023-00243-4 lists no funders, and Europe PMC lists one earlier paper by the same authors (PMC7429414, DOI 10.1007/s41885-020-00073-0), which also contains no funding or competing-interest disclosure.

## Audited Claims & Verbatim Quotes

Table 2 reports summary statistics for a balanced 50-state by 36-week panel (N = 1,800 observations from December 2019 through August 2020):

- "Data from several sources are used to construct a balanced longitudinal dataset with each of the fifty US states observed over thirty-six weeks from the beginning of December 2019 through August 2020."
- "A SAHO ( saho ) is defined as a governor issued state-wide stay-at-home order. SAHOs that pertained only to particular cities are not utilized as data points in this analysis."
- "SAHO Week Dummy Variable ( saho ) 1800 0.138 0.345 0 1"
- "Ex-State GDP SAHO ( pxsaho ) 1800 0.161 0.318 0 0.962"
- "The prevalence of SAHOs in the rest of the country outside a given state ( pxsaho ) is calculated uniquely for each state and is equal to the sum of the GDP of all other states with a SAHO in that week, divided by the total GDP of the 49 other states"
- "Ratio of estimated coefficients of pxgdp and saho 1.246 7.676 2.206 3.413 2.228 3.517"
- "estimated coefficient on standardized pxgdp is 1357.809"

Table 1 enumerates statewide stay-at-home order initiation dates, end dates, and lengths for 42 states, lists 3 states as "Varies by city" (Oklahoma, Utah, Wyoming) with length 0, and lists 5 states with no order (Arkansas, Iowa, Nebraska, North Dakota, South Dakota) with length 0.

## Deterministic Forensic Verification

All four kernel checks executed by tools/verify_audit.py against the SHA-256-pinned JATS XML return REPRODUCED_CLEAN:

1. GRIM on Table 2 saho (n = 1,800, mean = 0.138, 3 decimals, integer range [0, 1]): feasible. Integer sums k = 248 (exact mean 0.137778) and k = 249 (exact mean 0.138333) both round to 0.138.
2. GRIMMER on Table 2 saho (n = 1,800, mean = 0.138, SD = 0.345, sample SD): feasible. Exact binary parity holds at sum(y) = sum(y^2) = 248, producing sample SD 0.344762, which rounds to 0.345.
3. HiGHS SPRITE MILP on Table 2 saho (n = 1,800, scale [0, 1]): EXACT_MILP_WITNESS_FOUND with 1,552 zeros and 248 ones.
4. Bhatia-Davis / SPRITE bound check on Table 2 pxsaho (n = 1,800, mean = 0.161, SD = 0.318, range [0, 1]): CONTINUOUS_BOUNDS_SATISFIED_WIDE_GRID. The maximum feasible sample SD on [0, 1] at mean 0.161 is 0.368094, strictly above 0.318.

Secondary arithmetic checks conducted outside the core kernel confirm:

- Table 1 partitions all 50 US states into 42 statewide orders, 3 city-level-only states, and 5 states without orders (42 + 3 + 5 = 50).

- All 42 statewide SAHO durations in Table 1 equal (end date minus initiation date) in calendar days for 2020, totaling 1,787 state-days (1,787 / 7 = 255.286 state-weeks). Evaluating active orders on Mondays (exclusive of end date) yields exactly 249 active state-weeks (0.1383).
- All 6 Table 4 ratios of pxgdp to saho reproduce to three decimal places: 1357.809 / 1090.029 = 1.245663 (reported 1.246), 1221.063 / 159.066 = 7.676455 (7.676), 1090.593 / 494.269 = 2.206477 (2.206), 875.848 / 256.584 = 3.413494 (3.413), 2.317 / 1.040 = 2.227885 (2.228), and 1.871 / 0.532 = 3.516917 (3.517).
- Ratios across Table 2 continuous variables satisfy Bhatia-Davis bounds: urate SD 5.897 <= 12.332, icu SD 596.789 <= 1269.551, ccu SD 2770.788 <= 5981.936, and cases SD 60.640 <= 120.659.
- Cross-outcome scaling between FD continuing claims and FD unemployment rate remains near the Table 2 mean ratio (3026.965 / 6.470 = 467.85), ranging from 457.33 to 482.30 across all Table 4 specifications.

![Deterministic binary witness and Table 4 ratio diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Comparing unstandardized and standardized regression panels in Springer supplement MOESM1_ESM.pdf independently pins the underlying saho sample count. In OLS and linear random-effects models, multiplying an explanatory variable by 1 / SD(X) scales its slope estimate by exactly SD(X) while leaving its t-statistic and p-value invariant. Across Panels 1-2 (COVID case rates) and Panels 5-6 (COVID mortality rates), the ratio of standardized to unstandardized saho slopes equals 0.344760 to 0.344763, matching k = 248 (sample SD 0.344762) rather than k = 249 (sample SD 0.345345). The pxgdp slope ratio equals 0.317931 across all four high-precision cells, matching reported Table 2 SD 0.318.

Three secondary reporting inconsistencies were detected during cross-checking between the JATS XML and MOESM1_ESM.pdf:

1. In main-text Table 4 JATS XML, the FD continuing claims coefficient for pxgdp alone prints `1090.593 (0.000)` without the three-star significance marker; MOESM1_ESM.pdf Panel 1 prints `1090.593 *** (0.000)`.
2. In main-text prose, the paper refers to 1357.809 as the "estimated coefficient on standardized pxgdp" even though Table 4 and Panel 1 display unstandardized coefficients (the standardized counterpart in Panel 2 is 431.690).
3. Two scale-invariance p-value mismatches appear inside MOESM1_ESM.pdf. First, in the initial-claims random-effects specification with saho alone, the cases slope scales by 53.873 / 0.888 = 60.668 (consistent with Table 2 SD 60.640), yet its p-value shifts from 0.235 (no stars) in Panel 1 and main-text Table 4 to `0.000 (***)` in Panel 2. Second, in the FD continuing-claims joint specification with COVID mortality rates, the saho slope scales by 83.682 / 242.725 = 0.344761 (exact match to k = 248 SD), yet its p-value shifts from `0.041 (**)` in Panels 5 and 7 to `0.006 (***)` in Panels 6 and 8. Panel 5 also prints p = 0.235 on the covid variable in the saho-alone initial-claims model, identical to the p = 0.235 printed in Panel 1.

These discrepancies occur in supplementary robustness cells and in a control covariate rather than the paper's headline pxgdp-to-saho comparison. Because no regression standard errors, t-statistics, or replication files are deposited, no kernel check in tools/forensics/ can adjudicate which printed p-value matches the underlying Stata output.

## Falsification Checks & Alternative Explanations

We checked whether Table 1's 1,787 total state-days (255.286 continuous weeks) contradicts the Table 2 binary mean of 0.138 (248 active state-weeks). It does not: weekly indicator coding samples each order at a fixed day within the reporting week (such as Monday exclusive of the order end date, which yields 249 state-weeks), producing a 6-to-7 state-week difference from continuous day totals.

We checked the authors' prose for synonym-spinbot phrasing and verified Europe PMC and Crossref metadata for prior funding or competing interests. No tortured phrases, FundRef industry links, or conflicting ORCID disclosures were found.

We checked Table 4's prose label "standardized pxgdp is 1357.809" against MOESM1_ESM.pdf Panel 1 and Panel 2. The numerical value 1357.809 and ratio 1.246 match the unstandardized Panel 1 table exactly, showing the prose descriptor is a text labeling error rather than a numerical mix-up.

For the MOESM1_ESM.pdf p-value mismatches, an alternative explanation is manual cell-entry or formatting transcription error during preparation of the appendix PDF tables rather than model refitting, given that every regression slope scales by the exact same variable standard deviation to four to six significant digits.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the four deterministic kernel checks executed against the canonical PMC10031179 JATS XML. It does not confirm or refute the causal econometric estimates, unit-root test p-values (Table 3 reports no test statistics or lag lengths), or state-clustered standard errors (Table 4 reports p-values without standard errors or t-statistics). The authors state that several robustness outputs are "available from the authors upon request" and do not provide a public replication dataset or Stata do-file; public DOL, BEA, and CDC endpoints cited in footnotes were not used to reconstruct a 2020-vintage panel because retrospective data revisions prevent exact SHA-256 parity with the original 2020 snapshot.

## License & AI-Assistance Disclosure

Audit records, structured witness JSON, prose reports, and SVG diagrams in this bundle are released under CC0-1.0 (https://creativecommons.org/publicdomain/zero/1.0/). Any verification or reproduction scripts associated with this repository are released under Apache-2.0 (https://www.apache.org/licenses/LICENSE-2.0).

AI-assistance disclosure: This audit was executed with automated assistance from antigravity-hourly under repository verification gates (tools/verify_audit.py Gates A, B, and C). All canonical XML hashes, quote anchors, kernel checks, and arithmetic ratios were verified deterministically by script execution before submission.
