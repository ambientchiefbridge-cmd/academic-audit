# Audit Report: Illicit opioid use following changes in opioids prescribed for chronic non-cancer pain.

- Work ID: `nutr-pmc7197848`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0232538`
- PMCID: `PMC7197848`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a retrospective cohort study published in PLOS ONE in 2020 (DOI 10.1371/journal.pone.0232538). It enrolled 602 publicly or uninsured primary care patients in San Francisco who had been prescribed opioids for chronic non-cancer pain. The canonical source is the JATS XML record `pmc_pmc7197848` (PMCID PMC7197848), with SHA-256 `f5545dfadedf411e173f7fc8deba31b201704008811146867714d7a91bd0fb7b`, as recorded in `source_snapshot.json`. The study uses a nested-cohort design with continuation-ratio models. The Results state that 598 participants were included in the heroin analysis and 597 in the non-prescribed opioid pain reliever analysis. Table 1 (n = 598) reports baseline characteristics. Table 2 reports odds ratios with 95% confidence intervals for dose-change categories.

Precheck counted two tables, two figures, and five supplement files. The precheck leads recorded no retracted references, no Crossref updates, no Expression of Concern, and no public-scrutiny entries. The `is_retracted` field in the bundle metadata is `false`. No value in this report was read off a figure image. Every value used below is either printed in Table 1 or Table 2, or derived from those printed values by the arithmetic described in the Deterministic Forensic Verification section.

## Audited Claims & Verbatim Quotes

The verbatim source locators for the five checks are stored in `proof.json` and were generated with `desk.py quote`. The audited items are the following printed values.

- Table 1, race/ethnicity block: 159 (26.6), 262 (43.8), 95 (15.9), and 82 (13.7), with a printed total of 598.
- Table 1, gender block: 345 (57.7), 227 (38.0), and 26 (4.3), with a printed total of 598.
- Table 1, education block: 130 (21.7), 190 (31.8), 224 (37.5), and 54 (9.0), with a printed total of 598.
- Table 2, heroin outcome, "Increase" row: OR 1.67 (1.32-2.12) and OR 7.48 (2.80-20.03).
- Results text: 602 patients enrolled; 598 included in the heroin analysis; 597 in the non-prescribed opioid pain reliever analysis.

## Deterministic Forensic Verification

Five checks were run and five were sealed. All five returned REPRODUCED_CLEAN in the recomputation.

Checks 1 to 3 are denominator conservation checks on the three partitioned variables in Table 1. For race/ethnicity the four printed counts sum to 598, matching the printed total. For gender the three counts sum to 598. For education the four counts sum to 598. The percentages printed beside each count reproduce at one decimal place. Computed values, not printed values: race 26.59, 43.81, 15.89, 13.71; gender 57.69, 37.96, 4.35; education 21.74, 31.77, 37.46, 9.03. Each computed value rounds to the printed value. The gender percentages sum to 100.0 when the printed values are added.

Sibling-variable sweep: every partitioned variable in Table 1 was run. Race, gender, and education are the only rows of Table 1 that partition the total. The remaining Table 1 rows are yes/no items or single summary statistics with no printed partition total, so no conservation check applies to them. No conservation check failed in this table, so no sibling failure is listed.

Checks 4 and 5 are log-scale midpoint checks on two Table 2 odds ratios. The check computes the geometric mean of the printed confidence limits and compares it with the printed ratio at two decimals. For OR 1.67 with interval 1.32 to 2.12, the geometric mean is 1.6728. Propagating the half-unit rounding of each limit gives a range of 1.6677 to 1.6780, which overlaps the printed interval of 1.665 to 1.675. For OR 7.48 with interval 2.80 to 20.03, the geometric mean is 7.4889. Propagating the rounding of each limit gives a range of 7.4813 to 7.4965, which overlaps the printed interval of 7.475 to 7.485. Check 5 is therefore consistent but sits near the upper edge of its rounding interval. The confidence intervals are wide on the log scale (log width about 0.47 for check 4 and about 0.99 for check 5), so neither check is containment-only.

Rows run: 5. Rows sealed: 5. Rows that miss or sit near a threshold: check 5 (near the upper rounding edge, overlap 7.4813 to 7.485). No row missed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic only. If one of the three Table 1 partitions had a count that did not add to 598, the printed percentages would not reproduce from the printed counts; that is the pattern the denominator checks test. Under the sealed values, each partition reproduces, so no alternative count is needed to explain the printed percentages.

For the odds ratio checks, the value that would reproduce the printed ratio is the geometric mean of the two printed limits. For check 4 that value is 1.6728, which rounds to 1.67. For check 5 the value is 7.4889, which rounds to 7.49, not 7.48. The printed 7.48 is therefore reproduced only within the lower part of the rounding bound on the limits (7.4813 to 7.485). A limit of 2.80 that was actually 2.795 would move the midpoint toward 7.48, and a limit of 20.03 that was actually 20.025 would move it the same way. This sensitivity is derived from the half-unit of the printed limits and is not asserted as a discrepancy.

## Falsification Checks & Alternative Explanations

Three alternative explanations were considered for the Table 1 denominator reconciliations. First, a reconciliation could match only because the printed total was copied into the table. The three partitions were computed independently and each sums to 598, so this explanation does not apply to a copied total. Second, the analysis sample could differ from the enrolled sample. The Results state that 602 patients were enrolled and that four participants were excluded from both analyses because they declined to report alcohol, methamphetamine, or cocaine use. The 602 to 598 difference is therefore disclosed in the text and is not counted as an undisclosed exclusion. Third, the odds ratio midpoint could differ if the confidence intervals were asymmetric or derived from a different method. The Methods state that all models used cluster-robust standard errors, which is consistent with Wald-type symmetric intervals on the log scale.

Discrepancies seen and not counted:

- The Results text assigns 598 participants to the heroin analysis and 597 to the non-prescribed opioid pain reliever analysis. The Methods paragraph assigns 56,372 observations to the 597-participant heroin analysis and 56,484 to the 598-participant non-prescribed analysis. The Table 2 footnote assigns 56,484 observations to the heroin outcome and 56,372 to the non-prescribed outcome. The three statements disagree about which outcome has which sample size. The kernel cannot adjudicate which label is correct, and the disagreement does not change any printed odds ratio, so it is recorded here and not counted.
- The Table 1 denominator of 598 is printed as the total in the table and equals the heroin analysis count in the Results text. The non-prescribed analysis uses 597 participants by the Results text, so Table 1 is not the denominator for every Table 2 row. This is stated in the paper and is not a conservation failure.

No Table 2 row was run beyond checks 4 and 5. The other Table 2 odds ratios were not checked and are not reported as verified.

## Limitations & Scope of Verdict

The verdict covers five deterministic checks: three count-and-percentage reconciliations in Table 1 and two log-scale midpoint checks in Table 2. It does not cover the regression model specification, the adjustment set, the nested-cohort construction, the dose-change definitions, the sensitivity analyses, or the causal interpretation in the Discussion. The supplement files were listed by precheck but were not used for any check in this report. The figures were not used. The Table 2 footnote and the Methods/Results text disagree about outcome-specific sample sizes, and that disagreement is recorded but not resolved.

The REPRODUCED_CLEAN verdict is limited to the arithmetic consistency of the printed values that were checked. It is not a statement about the correctness of the study design or the inference drawn from it. The checks used only printed numbers from the JATS XML source. Rounding bounds were computed from the printed precision and are stated as derived, not printed. No value in this report depends on a figure image or on a supplement file.
