# Forensic Audit of clin-pmc12715698

## Target Work & Canonical Source Anchors

This audit examines "Phase 2 study of zervimesine (CT1812) in participants with mild-to-moderate dementia with Lewy bodies (DLB)." by James E. Galvin, Magdalena I. Tolea, Douglas W. Scharre, Mary E. Hamby, Jennifer F. Iaci, Michael Grundman, and Anthony O. Caggiano, published in Alzheimer's & Dementia (2025, DOI 10.1002/alz.71004, PMCID PMC12715698, PMID 41416579). The study is a multicenter, randomized, double-blind, placebo-controlled Phase 2a trial (SHIMMER / COG1201, NCT05225415) evaluating oral zervimesine 100 mg and 300 mg once daily versus placebo over 26 weeks (182 days treatment plus follow-up to Day 210) in 130 participants with probable mild-to-moderate DLB.

Two primary canonical sources are pinned by SHA-256 hash in source_snapshot.json (retrieved 2026-12-23T00:27:59Z UTC, 2026-12-22 18:27:59 Central Time): the Europe PMC full-text JATS XML (`pmc_pmc12715698`, 136,452 bytes, SHA-256 `7c4d0cbb2c824f24002fae53d6d42d85e162f5f62ebe9373e0fcba435233f824`) and the ClinicalTrials.gov API v2 record for NCT05225415 (`ctgov_nct05225415`, 161,852 bytes, SHA-256 `85f00ff0785aa4abb498b8cf694e7f89f14e94bb5bb5e73725c202cc8bb58639`). Results were first posted on ClinicalTrials.gov on 2026-03-12.

Editorial timeline metadata extracted from the JATS XML records receipt on 2025-08-13, acceptance on 2025-11-16, and publication on 2025-12-19 (95-day turnaround). All seven `<contrib>` elements carry `contrib-type="author"`, with Anthony O. Caggiano flagged as corresponding author; no handling editor entries appear in the JATS XML.

Cross-audit context from `priority_profile.json` links `clin-pmc12715698` by `same_funder` (`NIA NIH HHS`) to three prior confirmed audits (`clin-pmc13157340`, `clin-pmc7808620`, `ml-pmc9249733`) and by `same_institution` (`University of California San Diego`) to one prior confirmed audit (`nutr-pmc13653217`). Three of those linked records (`clin-pmc13157340`, `clin-pmc7808620`, and `nutr-pmc13653217`) carry `CONTINGENCY_MARGIN_IMPOSSIBILITY`, matching the discrepancy class confirmed here. This shared metadata relationship is recorded strictly as catalog context without implying causal linkage.

## Audited Claims & Verbatim Quotes

Primary claims tested come from Table 2 (`//table-wrap[@id='alz71004-tbl-0002']`, safety population headers `Zervimesine 100 mg ( N = 44) Zervimesine 300 mg ( N = 43) Placebo ( N = 42)`), Table 3 (`//table-wrap[@id='alz71004-tbl-0003']`), Results prose, Table 1 (`//table-wrap[@id='alz71004-tbl-0001']`), and ClinicalTrials.gov NCT05225415.

Table 2 reports:
- `Diarrhea 4 (9.1)/4 5 (11.6)/5 2 (4.9)/2`
- `Somnolence 3 (6.0)/3 2 (4.7)/3 0`
- `Any deaths from TEAE 0 2 (4.7) 0`

In contrast, Results prose under Safety endpoints states: `Three (2.3%) deaths occurred, all unrelated to treatment.` ClinicalTrials.gov NCT05225415 `adverseEventsModule.eventGroups` lists `deathsNumAffected: 0` for CT1812 100 mg (`EG000`), `deathsNumAffected: 2` for CT1812 300 mg (`EG001`), and `deathsNumAffected: 1` for Placebo (`EG002`, attributed in `seriousEvents` to `Klebsiella sepsis.`).

Table 3 lists two rows for CDR Quality of Memory. The first row (`CDR Composite Score Quality of Memory`) reports: `LS mean difference from placebo, 95% CI 22.6 (–12.2, 57.3) 25.9 (–9.8, 18.0) 24.3 (–6.4, 54.9)`. Two rows lower, a duplicate `Quality of Memory` row reports: `LS mean difference from placebo, 95% CI 22.6 (–12.2, 57.3) 25.9 (–9.8, 61.6) 24.3 (–6.4, 54.9)`.

For `Quality of Working Memory`, Table 3 reports: `LS mean change from baseline, 95% CI −0.07 (–0.25, 0.11) −0.07 (–0.26, 0.12) −0.07 (–0.20, 0.06) −0.07 (–0.36, 0.02)`, followed by `LS mean difference from placebo, 95% CI 0.10 (–0.17, 0.36) 0.10 (–0.17, 0.37) 0.10 (–0.13, 0.33)`.

Table 1 reports `Male, n (%) 35 (79.5) 38 (86.4) 33 (78.6)` and `Mini‐Mental State Examination 24.6 ± 2.6 23.6 ± 2.6 23.8 ± 2.7`. Under Outcomes, Methods states: `The primary outcome was safety and tolerability, assessed from adverse events, clinical laboratory testing, ECG, vital signs, and the C‐SSRS obtained at regular intervals.`

## Deterministic Forensic Verification

![Comparison of published Table 2 percentages, TEAE deaths, and Table 3 95% confidence intervals against recomputed values and ClinicalTrials.gov NCT05225415](diagrams/mechanism.svg)

All four kernel checks confirming objective discrepancies execute deterministically against the pinned sources in `proof.json`.

First, `chk-table2-diarrhea-pct` (`contingency`) returns `CONTINGENCY_MARGIN_IMPOSSIBILITY`. Within Table 2 (`N = 44, 43, 42`), `4/44 = 9.091%` (`9.1%`) and `5/43 = 11.628%` (`11.6%`) match, whereas Placebo `2/42 = 4.762%` rounds to `4.8%` rather than the printed `4.9%`. Three other `n = 2` rows in the same Placebo column (Agitation, Hypertension, Orthostatic hypotension) report `4.8%`. ClinicalTrials.gov `otherEvents` confirms `numAffected = 2` for Diarrhea in Placebo (`EG002`).

Second, `chk-table2-somnolence-pct` (`contingency`) returns `CONTINGENCY_MARGIN_IMPOSSIBILITY`. For Zervimesine 100 mg (`N = 44`), `3/44 = 6.818%` rounds to `6.8%` rather than the printed `6.0%`. Six other `n = 3` rows in the same 100 mg column (Urinary tract infection, Dizziness, COVID-19, Anxiety, Back pain, Upper respiratory tract infection) report `6.8%`.

Third, `chk-table2-deaths-vs-text` (`contingency`) returns `CONTINGENCY_MARGIN_IMPOSSIBILITY`. Table 2 lists `0`, `2`, and `0` TEAE deaths across the three arms, summing to `2`. Results prose explicitly states `Three (2.3%) deaths occurred, all unrelated to treatment.` (`3/129 = 2.326%`), and ClinicalTrials.gov NCT05225415 records `0` (100 mg), `2` (300 mg), and `1` (Placebo) deaths in both `eventGroups` and primary outcome rows, confirming a column-total mismatch of 1 omitted placebo-arm death in Table 2.

Fourth, `chk-table3-qom-outside-ci` (`regression_consistency`) returns `REGRESSION_CI_STAT_IMPOSSIBILITY`. For the 300 mg versus placebo difference in the first CDR Quality of Memory row, the reported point estimate `25.9` lies 7.9 units above the upper 95% confidence limit of `18.0` (`[–9.8, 18.0]`).

Three additional kernel checks reproduce cleanly: `chk-table1-male-pct-clean` confirms Table 1 Male percentages (`35/44 = 79.55%`, `38/44 = 86.36%`, `33/42 = 78.57%`), `chk-table1-mmse-grimmer-clean` confirms baseline MMSE (`24.6 ± 2.6, N = 44`) passes GRIM and GRIMMER (all 11 integer baseline scales in Table 1 passed screening), and `chk-registry-nct05225415-clean` confirms primary endpoint (`TEAEs`), timeframe (`Up to 210 Days`), and ITT enrollment (`N = 130`, ratio `1.0`, token Jaccard overlap `0.4615`) match NCT05225415.

Non-kernel quantitative and formatting observations were also documented in the cached sources:
- In Table 3, `Quality of Working Memory` prints Placebo change as `−0.07 (–0.36, 0.02)`, whose CI midpoint is `−0.17` (`0.10` below `−0.07`). All three active-minus-placebo difference rows equal `+0.10`, consistent with an underlying placebo LS mean of `−0.17` (`−0.07 − (−0.17) = +0.10`).
- In ClinicalTrials.gov NCT05225415 `baselineCharacteristicsModule.measures[1]`, sex labels are inverted relative to Table 1: the registry lists `Female` as `35, 38, 33` (`Total = 106`) and `Male` as `9, 6, 9` (`Total = 24`), whereas Table 1 reports `Male: 35, 38, 33` (`Total = 106`, `81.5%`).
- Table 3 footnotes state NPI total score range `0–12` (NPI-12 ranges `0–144`, confirmed by NCT05225415 and baseline `13.8 ± 12.3`) and MDS-UPDRS range `0–136` (Part III ranges `0–132`).
- Methods prints the percent-slowing equation as `[1‐ (LS mean change for zervimesine + LS mean change for placebo)] × 100`, containing a `+` operator instead of division.
- Table 2 contains two punctuation typos: `14 (32.6)21` (missing slash) and `8 (19.0/9` (missing closing parenthesis).

## Counterfactual Mechanism & Sensitivity Analysis

Each confirmed discrepancy matches a simple transcription or typesetting divergence rather than a change in the underlying trial cohort. In Table 2, `4.9%` for Placebo Diarrhea (`2/42`) differs by 0.1 percentage point from `4.8%` (`2/41 = 4.88%` rounds to `4.9%`, consistent with a stale denominator of 41 or a single-digit typo). For Somnolence (`3/44`), `6.0%` understates the exact rate `6.818%` by 0.8 percentage point, consistent with a single-digit transposition (`8` to `0`).

For TEAE deaths, omitting the single Placebo death (`Klebsiella sepsis.`, `EG002`) shifts the apparent distribution from `0 / 2 / 1` (total `3`) to `0 / 2 / 0` (total `2`). Notably, every other `Table 2` total cited in the Results prose (Fall `31/129`, Headache `19/129`, Lipase increased `18/129`, UTI `14/129`, pooled zervimesine Diarrhea `9/87`, Dizziness `7/87`) matches exactly, confirming `N = 129` is the consistent safety-population denominator.

In Table 3, the duplicate `Quality of Memory` row two lines below supplies the direct counterfactual: `25.9 (–9.8, 61.6)` is exactly symmetric around `25.9` (`25.9 − (−9.8) = 35.7`; `61.6 − 25.9 = 35.7`). The printed `18.0` in row 1 cannot arise from any symmetric Wald or t-distribution confidence interval centered on `25.9`. Similarly, replacing the printed `−0.07` Placebo change for `Quality of Working Memory` with the CI midpoint `−0.17` restores symmetry (`−0.17 ± 0.19` gives `[−0.36, 0.02]`) and reproduces all three `+0.10` active-minus-placebo differences.

## Falsification Checks & Alternative Explanations

Every Table 1, Table 2, and Table 3 footnote was checked verbatim to rule out differing denominators, excluded participants, or asymmetric transformations. Table 2's footnote reads only `Abbreviation: TEAE, treatment‐emergent adverse event.` with no exclusion, missing-data, or subgroup denominator notes explaining `4.9%`, `6.0%`, or the omitted placebo death. Table 1 confirms `ITT = 130` (`44, 44, 42`), and ClinicalTrials.gov `participantFlowModule` documents that one randomized participant in CT1812 300 mg (`113-002`) withdrew prior to dosing, accounting cleanly for the safety population of `N = 129` (`44, 43, 42`).

For Table 3, the footnote specifies a linear mixed model for repeated measures (MMRM) with Kenward-Roger degrees of freedom, which produces symmetric two-sided 95% confidence intervals around LS mean estimates and differences. No log-transformation, bootstrap, or asymmetric interval method is disclosed in Methods or Table 3 footnotes. All three active-minus-placebo differences in `Quality of Working Memory` and the duplicated `Quality of Memory` row corroborate that the published `18.0` upper bound and `−0.07` placebo entry are transcription errors in the published tables rather than products of an asymmetric estimator.

A search of the JATS XML for `amendment`, `errat`, `corrigend`, and `withdrawn` returned zero hits. No correction notice or erratum appears in the cached PMC record.

## Limitations & Scope of Verdict

This audit evaluates only publicly accessible summary statistics and metadata pinned in `PMC12715698_fullText.xml` and `NCT05225415.json`. Participant-level raw datasets, protocol PDFs, statistical analysis plans, historical ClinicalTrials.gov change logs, and journal Supporting Information files (Tables S1-S3, Figures S1-S4, author disclosure attachments) are not included in the Europe PMC XML package and were not re-executed. Accordingly, the confirmed verdicts (`CONTINGENCY_MARGIN_IMPOSSIBILITY` and `REGRESSION_CI_STAT_IMPOSSIBILITY`) apply strictly to internal arithmetic, percentage, death-count, and confidence-interval consistency across the published tables, prose, and ClinicalTrials.gov record. The findings do not alter the trial's primary safety conclusion directionally or evaluate biological efficacy. The ClinicalTrials.gov sex-label swap (`Female = 106, Male = 24`) is reported strictly as a cross-source labeling discrepancy without assuming which record holds the upstream typo, although DLB clinical cohorts are typically predominantly male and Table 1 matches the prose statement `106 (81.5%) participants were male`.

## License & AI-Assistance Disclosure

This audit report (`report.md`), structured proof payload (`proof.json`), source snapshot (`source_snapshot.json`), and mechanism diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under the `CC0-1.0` Universal license. Reusable verification code and repository tooling referenced by this audit are licensed under `Apache-2.0`.

This audit was produced with AI assistance using the `antigravity-hourly` automated workflow executing deterministic checks from `tools/forensics/` against SHA-256-pinned public sources. All counts, percentages, confidence-interval bounds, and verbatim quotes were verified computationally prior to submission.
