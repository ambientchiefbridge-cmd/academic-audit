# Audit Report: Abemaciclib in combination with pembrolizumab for HR+, HER2- metastatic breast cancer: Phase 1b study.

- Work ID: `nutr-pmc9637121`
- Track: `nutrition-epi` (the paper is an oncology phase 1b study; the track label is the one assigned to this work)
- DOI: `10.1038/s41523-022-00482-2`
- PMCID: `PMC9637121`
- Journal: NPJ breast cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc9637121` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9637121&retmode=xml` (cached full text used for all checks)
- The ClinicalTrials.gov record NCT02779751 is cached but was not compared with the paper in this pass.

The paper reports a nonrandomized, open-label phase 1b study of abemaciclib plus pembrolizumab, with and without anastrozole, in HR-positive, HER2-negative metastatic breast cancer. Cohort 1 (N = 26) received the triplet as first-line therapy and cohort 2 (N = 28) enrolled heavily pretreated patients. The text states that the cohorts were enrolled between November 2016 and August 2019 and that 54 patients were enrolled across the two cohorts. The Table 1 footnote defines the analysed population as the enrolled population with a data cutoff of August 19, 2020, and footnote d states the denominators for two transaminase rows. The three supplementary files were not analysed.

## Audited Claims & Verbatim Quotes

The sealed claims are the printed category counts and percentages for three partitioned variables: metastatic-site counts and PD-L1 status (Table 1), and best overall response in the safety population (Table 5). The source locators were extracted with `desk.py quote` and are verbatim from the JATS tables:

- Metastatic sites and PD-L1: "metastatic sites c , n (%) 1 5 (19.2) 4 (14.3) 2 7 (26.9) 4 (14.3) ≥3 14 (53.8) 20 (71.4) PD-L1 status, n (%) Positive 3 (11.5) 12 (42.9) Negative 15 (57.7) 12 (42.9) Unknown 8 (30.8) 4 (14.3)"
- Cohort sizes: "Cohort 1 N = 26 Cohort 2 N = 28"
- Best overall response: "Partial response (PR) 6 (23.1) 9.0-43.7 8 (28.6) 13.2-48.7 Stable disease (SD) 16 (61.5) 40.6-79.8 15 (53.6) 33.9-72.5"
- Objective progressive disease and non-evaluable: "Objective PD 3 (11.5) 2.5-30.2 4 (14.3) 4.0-32.7 Non-evaluable 1 (3.8) 0.1-19.6 1 (3.6) 0.1-18.4"

The Results text repeats several of these values (for example, "6 (23.1%) patients had a PR, 16 (61.5%) had SD") and matches the tables. The footnote for Table 1 states: "excludes one missing value for ALT and two missing values for AST in cohort 2."

## Deterministic Forensic Verification

Partitioned counts. Six Table 1 blocks (sex, race, ECOG performance status, nature of disease, metastatic sites, PD-L1 status) and the Table 5 best-response block were tested. In every block the category counts sum to the cohort size (26 and 28), and every printed percentage reproduces at its printed decimals. The Table 1 rows that do not reproduce are multi-select or footnoted rows and are listed below. The kernel was run on each block, and no anomaly was returned. The three sealed contingency checks are `chk-t1-metastatic-sites-by-cohort`, `chk-t1-pdl1-by-cohort` and `chk-t5-response-by-cohort`. All of their counts and denominators are printed, so every parameter is bound to a printed cell.

Printed count-percentage cells. In total 156 printed count-percentage pairs were checked across Tables 1, 3 and 4 by exact division and half-up rounding. Five did not reproduce at the printed decimals:

- Table 1, cohort 1, "Other" disease location: printed 5 (19.1); derived 5 of 26 = 19.23, which misses the rounding interval by 0.08 point. Not counted.
- Table 1, cohort 2, "Other" disease location: printed 12 (42.8); derived 12 of 28 = 42.857, which misses the bound 42.85 by 0.007 point. Not counted.
- Table 1, cohort 1, AST increased: printed 8 (30.7); derived 8 of 26 = 30.77, which misses the bound 30.75 by 0.02 point. Not counted.
- Table 1, cohort 2, ALT increased: printed 5 (18.5); derived 5 of 28 = 17.86. The footnote excludes one missing ALT value in cohort 2, so the denominator is 27, and 5 of 27 = 18.52 reproduces. Explained by the footnote; not a finding.
- Table 1, cohort 2, AST increased: printed 7 (26.9); derived 7 of 28 = 25.0. The footnote excludes two missing AST values in cohort 2, so the denominator is 26, and 7 of 26 = 26.92 reproduces. Explained by the footnote; not a finding.

Table 5 exact intervals. The 95% confidence intervals for the response proportions were recomputed as exact (Clopper-Pearson) intervals for the 14 printed intervals. Of 28 bounds, 25 match at one decimal. The other three (PR cohort 1 upper bound, PD cohort 1 lower bound and NE cohort 2 upper bound) differ from the printed value by less than 0.005 point from a rounding boundary. No kernel check covers proportion intervals, so these are reported and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed table, the printed category counts form the rows, the printed cohort sizes form the row totals, and each printed percentage is compared with its count divided by its printed denominator. If a count were altered by one, the row total would change and the percentages in that row would stop reproducing. The printed values are the counts, cohort sizes, percentages and interval bounds. Derived values are the exact percentages and the recomputed Clopper-Pearson intervals. No value was read from a figure image.

Sensitivity to rounding. The bounds used for each percentage are the half-unit intervals at the printed decimals. The three Table 1 cells that miss those bounds (19.1, 42.8 and 30.7) lie within 0.08 point of them, so under the brief's tolerance they are not findings. The two footnote-explained transaminase cells reproduce exactly with the stated denominators, 27 and 26. If the denominator for any Table 1 cell were instead the full cohort size, the two transaminase cells would fail by 0.6 and 1.9 points, which is why the footnote matters.


## Falsification Checks & Alternative Explanations

Alternative explanation for the sealed counts: a different denominator, such as the number of patients with a recorded value for a variable. For the three sealed tables the cohort sizes sum exactly (26 and 28), and the printed percentages reproduce with those denominators, so no alternative denominator is needed.

Alternative explanation for the transaminase cells: missing laboratory values. This explanation is printed in footnote d and reproduces both cells exactly, so the cells are recorded as explained.

Alternative explanation for the Table 5 response categories: persistent stable disease could be a separate category. The paper's counts close only when persistent SD is treated as a subset of SD (for example, cohort 1 has 6 + 16 + 3 + 1 = 26, while adding 4 would give 30). Persistent SD was therefore excluded from the sealed table, and the complete-response count of zero is omitted for the same reason.

Alternative explanation for the proportion intervals: a different interval method. The exact intervals match 25 of 28 bounds at one decimal, and the remaining three are within 0.005 point of a rounding boundary, so the method is consistent with Clopper-Pearson intervals.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the three sealed contingency checks. It covers the printed arithmetic of the Table 1 and Table 5 category counts, percentages and cohort sizes. It does not establish the efficacy or safety conclusions of the paper, and it does not test the Kaplan-Meier medians for progression-free and overall survival, which are reported without the data needed to recompute them. The three supplementary files were not analysed. The registry comparison for NCT02779751 was not run. The cohort sizes and the enrollment count of 54 given in the text were not reconciled against the registry enrollment. The sealed checks use printed counts only, so no derived count enters any check. Items that were not sealed are listed in the examination inventory with reasons.
