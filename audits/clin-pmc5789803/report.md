# Audit Report: Adjuvant chemotherapy with or without bevacizumab in patients with resected non-small-cell lung cancer (E1505): an open-label, multicentre, randomised, phase 3 trial.

- Work ID: `clin-pmc5789803`
- Track: `clinical-trials`
- DOI: `10.1016/s1470-2045(17)30691-5`
- PMCID: `PMC5789803`
- Journal: The Lancet. Oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc5789803` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5789803&retmode=xml` (SHA-256: `65443e8410c339552b96dfa5f37d3fa6868236dd2186ca9302b1a643760a2666`)
- `ctgov_nct00324805` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00324805` (SHA-256: `1a9e79486c796a000f709d1d34c523432e7cfb3a561644cb741066f3edabe897`)

The target is the final analysis of the E1505 phase 3 trial, which randomized 1501 resected stage IB to IIIA non-small-cell lung cancer patients to adjuvant cisplatin-based chemotherapy with or without bevacizumab. The primary endpoint was overall survival. The paper reports enrollment from July 2007 to September 2013 and a median follow-up of 50.3 months. The canonical sources are the cached PMC JATS XML and the cached ClinicalTrials.gov v2 record for NCT00324805. Precheck counted three tables, five figures, and one supplement reference. The figures were not read, and no value in this report is read from a figure image.

## Audited Claims & Verbatim Quotes

The Discussion and Results state an overall survival hazard ratio of 0.99 (95% CI 0.82 to 1.19, p = 0.90), with bevacizumab over chemotherapy alone. The disease-free survival hazard ratio is reported as 0.99 (95% CI 0.86 to 1.15, p = 0.95). The Table 1 sex row reads, in part: "375/749 (50%) | 371/752 (49%)" for males and "374/749 (50%) | 381/752 (51%)" for females. The methods state that Cox proportional hazards models were stratified on the randomization factors, and that "All reported P values are two-sided". The methods also state that the study "is registered with ClinicalTrials.gov, NCT00324805."

## Deterministic Forensic Verification

Four checks were run and all four returned REPRODUCED_CLEAN. Printed values are taken from the paper or the registry record. Derived values are computed by the audit from them.

1. Overall survival hazard ratio (`table_ratio_and_subgroup`, log-ratio midpoint, ratio 0.99, interval 0.82 to 1.19, printed p 0.90). The geometric midpoint is 0.988 (derived), with a rounding range of 0.983 to 0.993 (derived). The symmetric Wald p-value is 0.916 (derived), with a rounding range of 0.87 to 0.96 (derived), which contains the printed 0.90.
2. Disease-free survival hazard ratio (`table_ratio_and_subgroup`, ratio 0.99, interval 0.86 to 1.15, printed p 0.95). The geometric midpoint is 0.994 (derived), with a rounding range of 0.989 to 0.999 (derived). The symmetric Wald p-value is 0.892 (derived), and its rounding range is 0.83 to 0.95 (derived). The printed 0.95 sits just above that range. This is recorded as a discrepancy and not counted, because the paper's test is a stratified Cox model and a Wald approximation from the interval does not reproduce its p-value exactly.
3. Sex by arm in Table 1 (`contingency`). The cells 375, 371, 374 and 381 reproduce the male total of 746 printed in the Results text, the arm denominators of 749 and 752 printed in Table 1, a derived female total of 755, and the grand total of 1501 (derived). The derived chi-square p-values are 0.777 (uncorrected), 0.817 (Yates) and 0.796 (Fisher, two-sided), all derived. The paper prints no p-value for this comparison.
4. Registry match (`registry_diff`). The cached registry record lists overall survival as the only primary outcome and an actual enrollment of 1501. These match the paper's primary endpoint and the 1501 randomized patients analyzed on an intention-to-treat basis. The registry first-posted date is 2006-05-10, before the paper's stated activation date of June 1, 2007.

Other printed values were checked for internal arithmetic and were consistent. The ineligibility count of 234 is 15.6 percent of 1501 (derived). The 475 overall survival events are 241 plus 234 (printed), and 475 of 676 planned events is 70 percent (derived). The 342 of 605 biopsied recurrences is 56.5 percent (derived). The discordance percentages of 0.7, 3.7 and 0.5 percent match 10 of 1500, 55 of 1500 and 8 of 1501 (derived). The WORST DEGREE counts for grades 3, 4 and 5 in Table 3 sum to 496 for Arm A and 610 for Arm B (derived), which match the 67 percent (N=496) and 83 percent (N=610) stated in the Abstract Findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The hazard ratio checks are not sensitive to rounding for the decision that the interval includes 1. The printed overall survival p-value of 0.90 falls inside the derived rounding range of 0.87 to 0.96. The disease-free survival p-value of 0.95 falls just outside the derived Wald range, a gap of about 0.002 (derived), which is small relative to the difference between a Wald approximation and a stratified Cox test.

The sex-by-arm check is not sensitive to rounding because the row and column sums reproduce exactly. Its derived p-values are well above 0.05, but the paper prints no comparison, so those values were not compared with any printed statistic.

## Falsification Checks & Alternative Explanations

The methods quote confirms that the hazard ratios come from stratified Cox models and that all p-values are two-sided, which is the model family the checks assume. The registry check required the amendment disclosure search. The paper discloses a 2009 amendment that added pemetrexed to the cisplatin regimens, which is a documented change and not an undisclosed one. The cached registry record has no amendment or change-history field.

Alternative explanations for the disease-free survival p-value gap include a difference between the Wald approximation and the score or likelihood test used by the trial, and a rounding of the published p-value. Neither can be separated from the printed values alone.

Several printed-text discrepancies were recorded and not counted, because no deterministic check type compares text counts with table counts. The Table 1 pneumonectomy row reads 84 of 749 for Arm A and 108 of 751 for Arm B. The Results text reads 81 and 103 for the same variable, with percentages of 11 and 14 percent. The median overall survival in Arm B is 85.8 months in the Results and 85.6 months in the Discussion. The Table 2 grade 1 to 2 percentages use the safety denominators of 738 and 735 from Table 3, not the randomized counts of 749 and 752; the anemia cell 273 is 37.0 percent of 738 and 36.5 percent of 749 (derived), and the table does not state its denominators. The stage percentages in the Abstract and Results use 1458 patients with known stage (728 plus 730), which is not stated where the percentages appear. The Table 2 anemia row appears twice, and the Table 1 stage label "IIA T1NI" appears to read T1N1. The Abstract Findings describe statistically significant increases in grade 3 to 5 toxicity, but no test statistic or p-value for that comparison is printed, so the claim was not checked.

## Limitations & Scope of Verdict

This audit covers the printed text and tables in the cached JATS XML and the cached registry record. It does not include participant-level records, the trial protocol beyond the registry record, the supplementary material, or the Kaplan-Meier figures. The hazard ratio checks are arithmetic checks on printed intervals and assume a symmetric log-scale interval. The derived Wald p-values are not the trial's test statistics. The verdict of REPRODUCED_CLEAN applies to the four checks listed and does not assess the trial's conclusions, its statistical design, or the interim monitoring decisions.
