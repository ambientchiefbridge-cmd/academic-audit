# Audit Report: Effects of cocoa extract supplementation and multivitamin/multimineral supplements on self-reported fractures in the Cocoa Supplement and Multivitamins Outcomes Study randomized clinical trial

- Work ID: `nutr-pmc12103720`
- Track: `nutrition-epi`
- DOI: `10.1093/jbmr/zjaf030`
- PMCID: `PMC12103720`
- Journal: Journal of bone and mineral research : the official journal of the American Society for Bone and Mineral Research

## Target Work & Canonical Source Anchors

The target is a 2025 ancillary report from the Cocoa Supplement and Multivitamin Outcomes Study (COSMOS, NCT05232669). It reports self-reported incident fractures in 21,442 participants randomized in a 2 by 2 factorial design to cocoa extract, multivitamin/multimineral (MVM) supplementation, both, or neither. The median intervention duration is stated as 3.6 years.

The canonical source is the PMC JATS XML, `pmc_pmc12103720`, with SHA-256 `b19bd4ba8ec9a04fb0e1f92e7662dab8186bf24f1977b0ddc5eed0ad0abbdf33`. The two ClinicalTrials.gov records (`ctgov_nct02422745` and `ctgov_nct05232669`) are registered as secondary anchors in the snapshot. The audit used the printed values in Tables 1 through 5 and their footnotes. The two supplement files that the precheck listed were not opened in this pass.

## Audited Claims & Verbatim Quotes

The audited claims are the printed hazard ratios and confidence intervals for total clinical fracture (Table 2, cocoa extract; Table 4, MVM), the printed P value and interval for nonvertebral fracture (Table 2), and the body mass index subgroup counts in Table 3, reconciled against the 424 participants with missing body mass index declared in the Table 1 footnote. Each check's source locator in `proof.json` was produced by `desk.py quote` and verified against the JATS XML. The Table 2 total clinical fracture row, for example, is located at `.//table-wrap[@id='TB2']` and carries the printed values 1.03, 0.95, 1.12 and .49.

The abstract describes the same estimates in prose (cocoa extract adjusted hazard ratio 1.03, 95% CI 0.95 to 1.12; MVM total clinical fracture 1.09, 95% CI 1.00 to 1.19). These match Tables 2 and 4.

## Deterministic Forensic Verification

Rows run: 4. Rows sealed: 4. Substantive checks counted toward the verdict: 3 (chk-1, chk-2, chk-3). The fourth row (chk-4) is a count conservation check, reported as supporting evidence and not counted.

- chk-1, Table 2, total clinical fracture (`table_ratio_and_subgroup`, log_ratio_ci_midpoint with reported P). Printed HR 1.03, CI 0.95 to 1.12, P .49. The midpoint of the log-scale CI back-transforms to 1.0315 (prints 1.03). The Wald P derived by the CI at the printed HR is 0.48 at the point estimate. Over the rounding box for the HR and both CI limits (each plus or minus 0.005), the derived P spans 0.38 to 0.58, which contains the printed .49. Clean.
- chk-2, Table 2, nonvertebral fracture (same check type). Printed HR 1.05, CI 0.96 to 1.14, P .32. Midpoint 1.0461 (prints 1.05). Point-estimate P 0.27; rounding-box range 0.20 to 0.34, which contains the printed .32. Both values are above 0.05, so the significance decision is unaffected. Clean, but near the upper edge of the box.
- chk-3, Table 4, MVM total clinical fracture (log_ratio_ci_midpoint, no P printed). Printed HR 1.09, CI 1.00 to 1.19. Midpoint 1.0909 (prints 1.09). The log-scale CI width is 0.174, above the 0.05 narrow-CI threshold, so the check is not containment-only. Clean.
- chk-4, Table 3, body mass index subgroups (supplement_conservation, denominator_conservation). 7,070 + 8,230 + 5,718 = 21,018. Adding the 424 declared missing gives 21,442, the main-text N. Clean. Not counted.

Sibling runs for chk-4. Every Table 3 split was run for denominator reconciliation: sex (8,776 + 12,666 = 21,442), age (9,224 + 9,525 + 2,693 = 21,442), race (18,887 + 2,555 = 21,442), body mass index (21,018 plus 424), Alternate Healthy Eating Index (18,979; 2,463 derived missing), chocolate intake (13,446 + 6,275 = 19,721), urinary gVLM (3,250 + 3,258 = 6,508), diabetes (2,864 + 18,569 = 21,433; 9 missing), general health (20,975; 467 missing), MVM randomization (10,720 + 10,722 = 21,442), osteoporosis medication (21,095; 347 missing), and fragility history (4,246 + 17,196 = 21,442). Every split reconciles to its Table 1 N. Event totals in Table 3 (cocoa and placebo columns) sum to 1,056 and 1,027 in each fully covered split, matching Table 2. Event totals per split also match between Table 3 and Table 5 for all nine common splits (difference 0 in each). The 2 by 2 factorial cells (539, 517, 543, 484) sum to 2,083.

Table 1 sibling runs. The sex split reconciles and its printed percentages (40.9 and 59.1) reproduce. The four arm-level sex sums (10,719; 10,723; 10,720; 10,722) reproduce. Two sibling cells fail (listed in the discrepancy list below), so the Table 1 sex reconciliation was not counted.

Discrepancies not counted (listed in the Falsification section below).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the canonical JATS XML through the recomputed confidence interval midpoints, P values and denominators to the verdict.

Values that would reproduce the printed figures. Two Table 1 cells are internally inconsistent. In the cocoa extract arm, Non-Hispanic White is printed as 9,424 (89.8%). The arm's race counts then sum to 10,519 against an arm N of 10,719. The value 9,624 reproduces 89.8% (9,624 / 10,719 = 89.78%), makes the arm sum 10,719, and makes the overall Non-Hispanic White row (19,294) equal to 9,624 + 9,670. With 9,424 the printed overall row would instead be 19,094. In the cocoa extract placebo arm, the Alternate Healthy Eating Index middle tertile is printed as 3,187. The arm tertiles then sum to 18,989 against the printed total of 18,979. The value 3,177 reproduces the printed 33.4% (3,177 / 9,502 = 33.44%) and makes the total 18,979. These are the values that reproduce the printed figures; the audit does not establish which value the authors intended.

Sensitivity to rounding. For chk-1 and chk-2, the P values depend on rounding of the HR and both CI limits. The rounding box is wide relative to the standard error (about 0.042 on the log scale for chk-1), so the printed P values are compatible with a range of inputs. The box values are reported in the Deterministic Verification section.

counterfactual_summary for chk-1: midpoint 1.0315; point-estimate P 0.48; rounding box 0.38 to 0.58; printed 0.49 inside the box.

## Falsification Checks & Alternative Explanations

Alternative explanations. The hazard ratios are stratified and adjusted (footnote a in Table 2 states stratification by age, sex, MVM assignment and recruitment source, with adjustment for race/ethnicity). A Wald P value recomputed from the printed CI does not reproduce a model-based P exactly, and the check does not test the model specification. A crude ratio of printed event counts (1,056 / 1,027 = 1.03 for cocoa extract; 1,082 / 1,001 = 1.08 for MVM) is consistent with the adjusted hazard ratios, but person-time is not printed, so this is an illustration only and not a test.

Missing data. The Table 1 footnote gives 863 participants with missing ethnicity, 424 with missing body mass index and 258 with missing leisure-time activity. The Table 5 footnote gives percentages for missing body mass index, Alternate Healthy Eating Index, diabetes, general health and osteoporosis medication. The counts derived by these percentages were compared with the Table 3 and Table 5 denominators; they are consistent within rounding, except for the Alternate Healthy Eating Index point noted below.

Discrepancies not counted (single-cell or rounding-level; not findings under the desk rules):

1. Table 1, cocoa extract arm, Non-Hispanic White: printed 9,424 (89.8%). Arm race sum 10,519 vs arm N 10,719. Reproduced by 9,624 (see Counterfactual section). Single-cell count discrepancy; not counted.
2. Table 1, Alternate Healthy Eating Index middle tertile, cocoa extract placebo arm: printed 3,187 (33.4%). Arm tertile sums give a total of 18,989 vs 18,979. Reproduced by 3,177. Single-cell count discrepancy; not counted.
3. Table 1, Asian/Pacific Islander, MVM placebo arm: 241 / 10,722 = 2.247%, printed 2.3. The value misses the 2.25 rounding boundary by 0.003 points. Near-threshold; not counted.
4. Table 1, chocolate intake, daily: 2,317 / 19,721 = 11.749%, printed 11.8. Misses the 11.75 boundary by 0.001 points. Near-threshold; not counted.
5. Table 5 footnote, Alternate Healthy Eating Index missing percentage: the footnote gives 12%, but 2,463 / 21,442 = 11.49%. Near the 11.5% rounding boundary (about 3 participants); not counted.
6. Table 3 has no missing-data statement. Its chocolate intake (1,721 derived missing) and urinary gVLM (14,934 derived missing) denominators are visible only through the Table 1 N values and the row sums. Disclosure note, not a count.
7. Table 2 P values: nonvertebral fracture P .32 is 0.05 above the point-estimate P (0.27) but inside the rounding box (0.20 to 0.34). Not a significance change.

Points that were tested and held: all seven Table 2 and seven Table 4 event sums reconcile to the All column; all seven Table 2 P values lie inside their rounding boxes; the Table 2 and Table 4 CI midpoints reproduce their printed HR for all fourteen rows.

## Limitations & Scope of Verdict

The verdict covers four recomputed rows (three counted toward REPRODUCED_CLEAN) and the discrepancy list above. It does not assess the Cox model specification, the adjustment set, the person-time data (not printed), the figures, the two supplement files (listed by the precheck, not opened), the reference list (the citation integrity lookup returned HTTP 429 and was not completed), or the ClinicalTrials.gov registration timing flags that the precheck reported for NCT02422745 and NCT05232669. No check in this bundle depends on those registry records. The verdict does not address the trial's conclusions. All numbers in this report were recomputed from the printed values in the JATS XML; values read from the abstract were compared against Tables 2 and 4 and are identical. No values were read from a figure image.
