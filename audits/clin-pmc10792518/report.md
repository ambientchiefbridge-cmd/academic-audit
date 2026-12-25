# Audit Report: Semaglutide 2·4 mg once weekly in patients with non-alcoholic steatohepatitis-related cirrhosis: a randomised, placebo-controlled phase 2 trial.

- Work ID: `clin-pmc10792518`
- Track: `clinical-trials`
- DOI: `10.1016/s2468-1253(23)00068-7`
- PMCID: `PMC10792518`
- Journal: The lancet. Gastroenterology & hepatology

## Target Work & Canonical Source Anchors

The target is a 48-week, double-blind, placebo-controlled phase 2 trial of once-weekly semaglutide 2.4 mg in adults with biopsy-confirmed NASH-related compensated cirrhosis. Randomisation was 2:1 (47 semaglutide, 24 placebo; 71 randomised). The full analysis set and the safety analysis set both contain all 71 patients. The audited canonical source is the PubMed Central JATS XML for PMC10792518 (`pmc_pmc10792518`). The three ClinicalTrials.gov records linked to the report (NCT03439254, NCT03987451 and NCT04971785) are cached in the source snapshot. No registry comparison was run in this bundle. The trial appendix (pages 1 to 23) and the PathAI supplementary tables were not retrieved, so statements that depend on them are scoped below.

The table inputs are Table 1 (baseline characteristics, full analysis set, n = 47 and 24) and Table 2 (adverse events, safety analysis set, n = 47 and 24). Both are present in the JATS XML with printed counts and percentages. Continuous rows (means with SD or CV, geometric means) were not run as checks in this bundle.

## Audited Claims & Verbatim Quotes

The Table 1 type 2 diabetes row prints "35 (75%)" for the semaglutide group and "18 (75%)" for placebo. The verbatim source for that row is the Table 1 row quoted in the first check's source locator. The sealed finding is limited to that single printed cell.

The Table 1 categorical blocks (sex, ethnicity, steatosis grade, lobular inflammation, hepatocyte ballooning and Ishak score), the Table 2 adverse event count rows, and three results-text pairs printed in digits (NAS, SAF and evaluable biopsies) are sealed as passing checks, each with its verbatim locator.

The primary endpoint is printed in words: "five [11%] of 47 patients in the semaglutide group vs seven [29%] of 24". NASH resolution, the combined fibrosis and resolution pair, the PathAI pairs, the steatosis, ALT, lobular inflammation and weight-loss pairs, and the hypoglycaemia pair are also printed with at least one count as a word. These are not sealed. Each such count is printed as a word, so it cannot be bound to a numeric input. They were recomputed by hand against the group sizes of 47 and 24, and they are listed in the verification section below.

The abstract prints 49 (69%) female, 22 (31%) male, 53 (75%) with diabetes, and 42 (89%) vs 19 (79%) with adverse events. These were recomputed as 49/71 = 69.0 percent, 22/71 = 31.0 percent, 53/71 = 74.6 percent (printed 75 percent, consistent), 42/47 = 89.4 percent and 19/24 = 79.2 percent (printed 89 and 79 percent, both consistent). These one-way statements were not sealed as separate checks.

## Deterministic Forensic Verification

Nine contingency checks were sealed: eight are REPRODUCED_CLEAN and one is FINDING_CONFIRMED. Each contingency check uses the printed counts, with the printed group sizes as denominators (47 for semaglutide, 24 for placebo), and rounds each percentage half-up to the printed decimals.

Table 1 partitions were run as full blocks with column totals. Sex (2 rows), ethnicity including not reported (6 rows), steatosis grade (3 rows), lobular inflammation (3 rows), hepatocyte ballooning (2 rows) and Ishak score (3 rows) each sum to 47 and 24 in both arms. All 34 printed percentages in these blocks reproduce at the printed precision.

Table 2 count rows with printed percentages were run as one check, without column totals because the adverse event categories are not mutually exclusive. The check covers 31 count rows and 51 printed percentages. All 51 reproduce against denominators 47 and 24. Rows printed as a bare zero were entered as counts only and carry no percentage.

Three results-text pairs printed in digits were run as one check with 6 percentages: NAS improvement 29 (62%) vs 14 (58%), SAF score improvement 27 (57%) vs 12 (50%), and evaluable biopsies 38 [81%] vs 23 [96%]. All six reproduce against denominators 47 and 24.

The one failing cell is the semaglutide type 2 diabetes count. The printed 35 (75%) computes to 74.47 percent against a denominator of 47, which rounds to 74 percent. The placebo cell 18 (75%) reproduces exactly. The miss is 0.53 percentage points, outside the half-unit tolerance of 0.5 at whole-percent precision, so the check is sealed as a finding with severity tier 3 (minor rounding).

Cells that sit exactly on a rounding midpoint were checked both ways. Placebo steatosis grade 1 (15/24 = 62.5 percent) is printed as 63, which follows half-up rounding; half-even would print 62. Placebo White ethnicity (21/24 = 87.5 percent) is printed as 88, which agrees under both rules. The printed 13 percent for 3/24 = 12.5 percent in the results text also follows half-up rounding.

Word-printed results pairs were recomputed by hand and are unsealed, printed as a word, cannot be bound. Each reproduces against 47 and 24: five (11%) and seven (29%) for the primary endpoint, 16 (34%) and five (21%) for NASH resolution, three (6%) and three (13%) for fibrosis plus resolution, eight (17%) and two (8%) for PathAI NASH resolution, 21 (45%) and eight (33%) for steatosis grade improvement, 20 (43%) and nine (38%) for lobular inflammation, 23 (49%) and three (13%) for steatosis reduction of 30 percent or more, 19 (40%) and two (8%) for ALT, 14 (30%) and one (4%) for ALT plus MRI-PDFF, and 29 (62%) and six (25%) for the weight-loss pair. The hypoglycaemia pair (12 of 35 and five of 18) also reproduces by hand, 34.3 and 27.8 percent, but five is printed as a word and it is unsealed.

Pooled baseline values were recomputed from the printed group means and SDs as a derived check, not a sealed one. Pooled age is 59.5 years (SD 8.0), pooled BMI 34.9 kg/m2 (SD 5.9), pooled MELD 7.6 (SD 1.8) and pooled HbA1c 7.1 percent (SD 1.3). The pooled age, BMI, MELD and HbA1c values match the printed text. The pooled NAS mean matches (4.8), but the pooled SD computes to 1.1 against a printed 1.0. The group SDs are themselves rounded, so this is left unsealed. Pooled values from means and SDs are approximate and were not counted as substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed value: 75 percent. Computed from the printed count and denominator: 35/47 = 74.47 percent (derived). Rounding to whole percent gives 74. No integer denominator from 46 to 48 reproduces 75 percent: 35/46 = 76.09 percent and 35/48 = 72.92 percent. Reproducing 75 percent at whole-percent precision would require a count between 35.02 and 35.49 out of 47, and no integer lies in that range. The discrepancy is 0.53 percentage points against a half-unit tolerance of 0.5. The placebo cell 18/24 = 75.00 percent matches. The diabetes count of 35 is consistent with the subgroup denominator of 35 used in the hypoglycaemia results, and the total of 53 patients with diabetes (74.6 percent of 71) reproduces the printed 75 percent. The defect is therefore confined to the printed percentage of the semaglutide cell.

The defect is a printed percentage only. The count of 35 is used without contradiction in the hypoglycaemia denominator. The adjusted primary analysis depends on randomised group counts and stratum counts that are not printed as percentages.

The primary odds ratio of 0.28 with a 95 percent CI of 0.06 to 1.24 is described by the paper as a Cochran-Mantel-Haenszel common odds ratio adjusted for baseline type 2 diabetes, with an exact confidence interval. The per-stratum event counts are not printed, so this estimate cannot be recomputed from the paper. For reference, the unadjusted odds ratio from the printed counts (5/42 against 7/17) is 0.289. That value is a sensitivity reference only and is not a finding.

## Falsification Checks & Alternative Explanations

The finding was rerun under the benign alternatives that the paper does not rule out. Alternative denominators 46 and 48 both fail. The alternative that the printed percentage was computed from a different analysis set was checked against the table footnote, which states that the data are based on the full analysis set, the same set as the 71 randomised patients. No missing-data exclusion is stated for the baseline table.

Other items were examined and not sealed, with reasons. The PathAI NASH fibrosis pair "three [7%] vs two [8%]" prints 7 percent for the semaglutide arm. Against the stated group size of 47, 3/47 is 6.4 percent, which would print as 6. The value would reproduce against 43 or 44 patients (6.98 and 6.82 percent). The PathAI denominator is given in the appendix, which was not retrieved, and the main text does not state it. The item is therefore reported as unsealed.

The results text states "63 had evaluable paired biopsies" and reports histology-evaluable counts of 38 and 23 (total 61). The labels differ, so the two counts were not forced to agree. The item is reported as unsealed.

The adjusted odds ratios for NASH resolution (1.97, printed; 1.96 unadjusted), fibrosis plus resolution (0.48, printed; 0.48 unadjusted), steatosis reduction of 30 percent or more (6.58, printed; 6.71 unadjusted) and the exact p values were not sealed. The primary analysis is adjusted, and the per-stratum counts are not printed, so these values depend on a method the paper states but does not allow to be recomputed. The steatosis odds ratio differs from the unadjusted value by 0.13, which is consistent with stratum adjustment but cannot be verified here.

The adverse event system-organ-class rows for serious events sum to 10 in the semaglutide group (6 patients with serious events) and to 4 in the placebo group (2 patients). The paper does not state whether patients may appear in more than one organ class, and the footnote that patients could have more than one event is attached to the severity and relationship rows. The item is reported as unsealed.

The ANCOVA estimates, the ratios of change (for example ETR 0.67 for steatosis and ETR 0.76 for ALT), the ordinal histology results and the NASH-score results in the appendix require imputation models or appendix tables that were not retrieved. They are not testable here.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED with one sealed contingency defect at severity tier 3 (minor rounding) that does not affect the headline primary outcome. The defect is a single printed percentage in the baseline table. The count of 35 and the group size of 47 are both printed, and the miss is a 0.53-point rounding difference.

The scope of this audit is limited to the printed contingency content of Table 1 and Table 2 and to the three digit-printed results-text pairs. The appendix, the PathAI supplementary tables, the ANCOVA and imputation outputs, and the ordinal histology tables were not retrieved. Continuous baseline rows were not run as checks. The primary odds ratio and exact p values depend on the adjusted analysis and were not recomputed.

Counts reported here: nine contingency checks were sealed, of which eight reproduce and one is a finding. The sealed checks cover every count row of Table 1 with a printed percentage (34 printed percentages across six blocks, plus the diabetes row), every count row of Table 2 with a printed percentage (31 rows, 51 percentages), and three digit-printed results-text pairs (6 percentages). The word-printed results pairs and the hypoglycaemia pair were recomputed by hand, are unsealed, and are listed above. Any row not listed in the sealed checks is not described as consistent in this report.
