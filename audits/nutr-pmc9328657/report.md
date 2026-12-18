# Audit Report: T-Score as an Indicator of Fracture Risk During Treatment With Romosozumab or Alendronate in the ARCH Trial.

- Work ID: `nutr-pmc9328657`
- Track: `nutrition-epi`
- DOI: `10.1002/jbmr.3996`
- PMCID: `PMC9328657`
- Journal: Journal of Bone and Mineral Research

## Target Work & Canonical Source Anchors

- `pmc_pmc9328657` (`jats_xml`): PMC JATS XML for PMCID PMC9328657 (table-wrap `jbmr3996-tbl-0001` for Table 1, `jbmr3996-tbl-0002` for Table 2, section `jbmr3996-sec-0006` for the post hoc population sentence). The cached JATS text was used for every quote in `proof.json`.

The target is a post hoc analysis of the ARCH trial, comparing romosozumab (n = 1,739) with alendronate (n = 1,726) in women with prevalent fracture. The analysis asks whether T-scores achieved at 1 year relate to subsequent fracture risk. The paper reports 3,465 patients in the post hoc population, with the arm sizes stated in the text. Two printed tables are in scope: Table 1 (baseline characteristics) and Table 2 (BMD and T-score changes at month 12). The primary fracture-association models are not printed as tables in the cached text, so they were not recomputed. The supplement is not in the cached text and was not used.

## Audited Claims & Verbatim Quotes

Table 1 prints, for each arm, the count and percentage for previous osteoporotic fracture, prevalent vertebral fracture, its moderate and severe subgroups, previous nonvertebral fracture, and previous hip fracture. The quoted rows are: "Prevalent vertebral fracture, n (%) 1671 (96.1) 1651 (95.7)", "Moderate 450 (25.9) 476 (27.6)", and "Severe 1165 (67.0) 1112 (64.4)". The arm sizes are printed in the Table 1 header as "Romosozumab ( n = 1739) Alendronate ( n = 1726)".

The text states that the post hoc population "included 3465 patients (romosozumab, n = 1739; alendronate, n = 1726)". This sentence is the audited count claim for the population.

Table 2 reports least-squares T-score changes and T-scores achieved from an ANCOVA model, and mean BMD percentage changes with 95% confidence intervals. Footnote a gives lumbar spine sizes of 1,665 (romosozumab) and 1,647 (alendronate). The table note also states that P < .001 for the treatment difference at all three sites.

## Deterministic Forensic Verification

Rows run: 2 substantive checks. Rows sealed: 2.

Check 1 (`contingency`, percentage reconciliation). For six Table 1 rows and two arms, the kernel recomputed each printed percentage as count divided by the arm size (1,739 or 1,726) and compared it with the printed value at one decimal. All 12 percentages reproduced. The printed counts and percentages are printed values. The arm sizes come from the Table 1 header. The recomputed percentages are derived. No p-value was printed for these rows, so none was tested.

Check 2 (`supplement_conservation`, denominator conservation). The two printed arm sizes (1,739 and 1,726) were summed and compared with the printed post hoc total of 3,465. The sum reproduces exactly, with no declared exclusion. The 3,465 total is printed. The sum is derived.

Sibling-variable conservation run before counting. Before counting any conservation check, the same denominator check was run on the two vertebral subgroup splits in Table 1, as the protocol requires. Both fail. For romosozumab, the moderate and severe rows sum to 1,615 against a printed parent of 1,671, a gap of 56. For alendronate, the rows sum to 1,588 against a printed parent of 1,651, a gap of 63. Neither gap is counted (see below). The sibling checks were not sealed.

Table 2 items that were not counted. The T-score rows are least-squares means from an ANCOVA model that adjusts for baseline BMD, so the identity "baseline plus change equals achieved" is not expected to hold with the raw printed baseline values. For transparency, the arithmetic gives the following. Lumbar spine, romosozumab: baseline -2.95 plus change 0.90 equals -2.05, printed -2.07. Lumbar spine, alendronate: -3.00 plus 0.34 equals -2.66, printed -2.64. Total hip, alendronate: -2.80 plus 0.15 equals -2.65, printed -2.63. These differences are not counted because the achieved values are covariate-adjusted. The table's confidence intervals are containment-only checks and are not counted either.

Rows near a rounding threshold. Each row below reproduced, and none is a discrepancy. Alendronate prevalent vertebral fracture: 1,651 / 1,726 = 95.6547%, printed 95.7, which sits 0.0047 points above the 95.65 edge. Romosozumab hip fracture: 152 / 1,739 = 8.7407%, printed 8.7, which sits 0.0093 points below the 8.75 edge. Alendronate nonvertebral fracture: 657 / 1,726 = 38.0649%, printed 38.1, which sits 0.0149 points above the 38.05 edge. Alendronate moderate fracture: 476 / 1,726 = 27.5782%, printed 27.6, which sits 0.0218 points below the 27.6 printed value and 0.0282 points above the 27.55 edge.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two sealed checks and the uncounted vertebral sibling gaps. The vertebral subgroup gaps are the only result in this audit that depends on an assumption the paper does not state. If a third vertebral category (for example, mild or grade 1 fractures) existed in both arms and was not printed, the gaps would be 56 patients in the romosozumab arm and 63 in the alendronate arm. The gaps are far larger than the rounding allowance for whole counts, so the question concerns undisclosed categories, not rounding.

Because all 12 printed percentages reproduce against the printed arm sizes, the printed counts are consistent with those denominators. No counterfactual count is proposed, and no single-count change was needed to reproduce any printed value. The vertebral gaps are reported as observed, not resolved.

All values in this section are printed or derived as stated above. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

Falsification for check 1 asked whether any printed percentage could be matched by a different denominator. Both arm sizes come from the printed header, and the percentages reproduce against those sizes. No alternative denominator was needed.

Falsification for check 2 asked whether the two arm sizes could be part of a larger population. The text states the total as 3,465 and the two arm sizes sum to it, so no alternative denominator is needed.

The vertebral gaps have two plausible explanations that the paper does not address. One is an unprinted third category, such as mild or grade 1 vertebral fracture, present in both arms. The other is a population restriction applied to the subgroup rows only. Neither explanation is stated in the table note or the text. Because each explanation would remove the gap without any disclosure in the paper, the gaps are reported as discrepancies that were not counted. They are listed here so a reader can verify them directly against the printed table.

Discrepancies seen but not counted:

- Table 1 vertebral subgroups. Romosozumab rows sum to 1,615 against 1,671 (gap 56). Alendronate rows sum to 1,588 against 1,651 (gap 63). The table note does not name a mild category and does not state that the moderate and severe rows are exhaustive.
- Table 2 ANCOVA identities. Described above. These are covariate-adjusted, so they are not counted.
- Table 2 lumbar sizes. The lumbar n values (1,665 and 1,647) are smaller than the Table 1 arm sizes, and patient-level data are not printed, so the drop cannot be reconciled.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the two sealed checks described above: the Table 1 percentage reconciliation and the 3,465 population sum. The fracture-association analyses, the T-score and fracture-risk models, and the Table 2 means and intervals were not recomputed. The supplement was not available. The two vertebral subgroup gaps are not resolved by this audit and are not a finding in this verdict. Adjusted least-squares values in Table 2 cannot be checked against raw summaries. Nothing in this report is a statement about the intent or conduct of the authors. Every statement is limited to the printed numbers and the deterministic recomputations described above.
