# Forensic Audit Report: ml-pmc12145319

## Target Work & Canonical Source Anchors

This audit evaluates R. Noah Padgett, Richard G. Cowden, Manas Chattopadhyay, Ying Han, and Tyler J. VanderWeele (2025), "Survey sampling design in wave 1 of the Global Flourishing Study," European Journal of Epidemiology (DOI: 10.1007/s10654-024-01167-9; PMCID: PMC12145319). The canonical JATS XML is anchored by SHA-256 hash 6275cd79ae45d70569e97d2aa89963c0aab722cb86ab7dba020a3804359868a0. OpenAlex canonical snapshots for DOIs 10.1073/pnas.1702996114 and 10.3390/ijerph192114544 are anchored by hashes 30ec82280da933a61f37270e60f4b8a033743794865c7bf3348d275cdc1c7b19 and 8329eddb1e10af1feb69eeffc33e9d66f411615786b4c5256d054977682d3cd8.

Cross-audit profiling recorded two entity links from prior audited works: shared author Tyler J. VanderWeele (appl-pmc8546498, regression confidence-interval finding) and shared journal European Journal of Epidemiology (appl-pmc8159796, contingency and regression findings). Those links guided audit priority only.

## Audited Claims & Verbatim Quotes

Table 1 reports probability and non-probability participant counts across 22 countries and one territory, Table 2 disaggregates those samples by Recruitment (Intake) and Wave 1 Annual data-collection mode, and Table 5 reports completion counts and response rates. Audited verbatim rows read:

- Table 2 row 1: "Argentina 1152 2788 2784 0 1451 5273"
- Table 2 row 3: "Brazil 859 2948 9397 0 1265 11,939"
- Table 5 row 1: "Argentina Probability 9398 10.5 3879 41.3"

References 1 and 2 cite VanderWeele (2017) and Lomas and VanderWeele (2022) with canonical DOIs.

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All five deterministic checks returned clean results, supported by a complete cross-table check across all five XML tables. In Table 1, every hybrid country sample (Argentina, Australia, Brazil, Germany, Mexico, Poland, Spain, and the United Kingdom) sums cleanly to its country total, producing a grand total of 202,898 participants consistent with the abstract claim of over 200,000 participants. In Table 2, all 44 country-by-wave mode sums match Table 1 country totals exactly: Argentina sums to 6,724 (1,152 + 2,788 + 2,784 and 0 + 1,451 + 5,273), and Brazil sums to 13,204 (859 + 2,948 + 9,397 and 0 + 1,265 + 11,939).

In Table 5, all 30 rows reproduce Wave 1 annual response rates within 0.1 percentage points, including Argentina Probability (3,879 / 9,398 = 41.27%, reported 41.3%). All 17 DOI references verified against OpenAlex cleanly (Jaccard 1.00).

## Counterfactual Mechanism & Sensitivity Analysis

Altering any single mode count in Table 2 by one participant breaks exact three-way agreement across intake sums, annual sums, and Table 1 totals. Audited Table 5 rates remain within standard one-decimal rounding tolerance (plus or minus 0.05 percentage points).

## Falsification Checks & Alternative Explanations

No table anomalies, statistical mismatches, or citation errors appeared. Table 4 footnotes explain why Kish design effects from the released Wave 1 dataset differ from earlier Gallup estimates that included intake-only respondents. Funding from the John Templeton Foundation and partner foundations and Tyler J. VanderWeele's partial ownership and licensing fees from Flourishing Metrics Inc. are disclosed in the back-matter declarations.

## Limitations & Scope of Verdict

This audit verified internal arithmetic across published sampling, mode, and response-rate tables, disclosure statements, and DOI citations from the JATS XML. Respondent-level weights, AAPOR intake-frame disposition counts, and raw Kish design-effect vectors were external to the XML and not recomputed.

Bundle text and diagrams are released under CC0-1.0, verification code under Apache-2.0, compiled with contributor model antigravity-batch50.
