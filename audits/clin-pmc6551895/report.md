# Audit Report: Cardiovascular risk reduction with once-weekly semaglutide in subjects with type 2 diabetes: a post hoc analysis of gender, age, and baseline CV risk profile in the SUSTAIN 6 trial.

- Work ID: `clin-pmc6551895`
- Track: `clinical-trials`
- DOI: `10.1186/s12933-019-0871-8`
- PMCID: `PMC6551895`
- Journal: Cardiovascular diabetology (2019)

## Target Work & Canonical Source Anchors

The audited article is a post hoc subgroup analysis of the SUSTAIN 6 cardiovascular outcomes trial of once-weekly semaglutide (0.5 and 1.0 mg, analysed pooled) against placebo in adults with type 2 diabetes. The analysis reports 3297 randomized subjects, split by gender, by age (50 to 65 years and over 65 years) and by baseline cardiovascular risk profile (prior myocardial infarction or stroke, and established cardiovascular disease against risk factors alone).

The canonical source is the PMC JATS XML for PMC6551895 (source identifier `pmc_pmc6551895`, SHA-256 `7fe9da52e9813e606a9ac59772eb96fc0278fe4db54e73651e4baec2af3057ab`). The only printed table is Table 1, with panels A (gender), B (age) and C (cardiovascular risk profile). All five figures are image-only and were not read as numbers. The three registry records cited by the article (NCT01720446, NCT03811561 and NCT03819153) are cached as current ClinicalTrials.gov JSON; their sources are listed in `source_snapshot.json`. The article's Additional file 1 was not downloaded.

Source anchors used by the checks are all in the Results and Table 1 of the cached XML. The article's stated registration date for NCT01720446 is October 29, 2012, and the article describes the analysis as post hoc.

## Audited Claims & Verbatim Quotes

The article states that "A total of 3297 subjects were included" and that the majority of subjects (60.7%) were male, 43% were over 65 years of age, 41.5% had a history of myocardial infarction or stroke, and 76.8% had established cardiovascular disease. The Results text gives the gender split as "2002 were male and 1295 were female" and the age split as "1879 subjects were 50-65 years of age and 1418 were > 65 years". The cardiovascular risk split is given as "1367 subjects had a history of MI or stroke (vs 1930 without prior history) and 2533 had established CVD (vs 764 with CV risk factors only)".

The printed Table 1 row for coronary artery bypass graft in the established cardiovascular disease panel reads "288 (22.8) - 289 (227) -". The placebo cell is the one that was sealed as a discrepancy. Its printed percentage is 227, and its column total is 1271.

Statements about the treatment-arm sizes in the Limitations section read "semaglutide (108/1648 subjects; 6.6%) and ... placebo (146/1649 subjects; 8.9%)". The HbA1c and body weight results give estimated treatment differences with 95% confidence intervals; for example, "-0.65% [95% CI - 0.80; - 0.49]" for males at the 0.5 mg dose.

## Deterministic Forensic Verification

The kernel was run as 7 contingency checks covering 76 printed percentage cells. These are all the count-and-percentage cells in Table 1 (panels A and B, completer rows, and panel C rows that print both a count and a percentage). The smoking-status cells in panels A and B print three percentages with no counts, and the female percentages in panel B print no counts, so neither set was run through the kernel (see the inventory).

Six checks reproduce cleanly: chk-t1a-completers (8 cells), chk-t1b-completers (8 cells), chk-t1c-mi-split-four-column (32 cells), chk-t1c-cvd-split-four-column (8 cells), chk-t1c-mi-split-two-column (4 cells) and chk-t1c-cvd-split-two-column (14 cells). Each passing check uses the printed column totals in the "Full analysis set, N" row as denominators.

Run count: 76 percentage cells run. Passed: 75 (all cells in the six reproducing checks, plus 288 (22.8) from the coronary artery bypass graft row). Failed: 1 (289 (227), placebo, established cardiovascular disease). Sealed: all 76 cells are inside sealed checks; the failing cell is sealed as FINDING_CONFIRMED under chk-f1-cabg-cvd-placebo-pct, and the passing cells are sealed as REPRODUCED_CLEAN.

The failed cell is printed as 227. The count 289 over the column total 1271 gives 22.74%, which rounds to 22.7 at one decimal. The printed value differs from the recomputed value only by the missing decimal point. The check is sealed as a single-cell discrepancy with tier2_table_arithmetic severity and does not affect the headline result. Its counterfactual analysis is in the next section.

Other values recomputed by hand and not sealed as kernel checks are listed in the inventory. These include the subgroup sums that reconcile to 3297 in each split (2002 + 1295, 1879 + 1418, 1367 + 1930, 2533 + 764), the abstract percentages derived from them (60.7%, 43.0%, 41.5%, 76.8%), the two treatment-arm percentages in the Limitations (6.55% rounds to 6.6; 8.85% rounds to 8.9), and all 16 estimated treatment differences in the HbA1c and body-weight results. Each estimate lies inside its printed interval and within half a rounding unit of the interval midpoint.

Cross-table means were also compared. Table 1 prints no overall mean, so the weighted-mean rule cannot be applied inside the table. Recombining the gender and age splits gives overall semaglutide body weight of 92.35 kg (gender) and 92.31 kg (age), and placebo body weight of 91.88 kg and 91.91 kg. These agree within the half-unit rounding bounds. They were not sealed, because the overall means are derived here and are not printed in the paper.

Registry comparison was not run. The cached registry records are current versions only, and no archived historical version was retrieved, so no registered-outcome divergence is asserted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism figure shows the sealed cell: count 289 and column total 1271 give 22.74%, which rounds to 22.7, while the printed value is 227. The discrepancy is a printed-text difference of one missing decimal point in the percentage; the count and the column total both reproduce.

The sensitivity analysis had three parts. First, other denominators: a rounding window of 22.65% to 22.75% with count 289 accepts integer denominators from 1271 to 1275. No integer denominator reproduces the printed 227. The rounding tolerance of the printed value (0.05 at 227) would need a denominator of about 127, and no column total in the table is near that value. Second, other counts: at a denominator of 1271 the counts that round to 22.7 are 288 (22.66%) and 289 (22.74%). The count implied by the printed percentage and the column total is therefore 288 to 289 (22.7% of 1271 is 288.5). The printed count 289 is consistent with the printed percentage once the decimal point is restored. Third, pooling or adjustment: the table footnote states that data are presented as mean (SD) unless otherwise indicated and that the semaglutide and placebo groups were pooled for each subgroup. Neither statement describes an adjusted or weighted percentage.

The counterfactual recomputation of the adjacent cell, semaglutide with established cardiovascular disease, gives 288/1262 = 22.82%, which matches the printed 22.8. The column total 1262 and the column total 1271 are both printed in the same row of the "Full analysis set, N" line, so the row structure does not produce the discrepancy.

## Falsification Checks & Alternative Explanations

For the sealed discrepancy the required falsification fields were completed. The table footnote was checked; it reads "Data presented as mean (SD) unless otherwise indicated." and contains no missing-data statement for this row. No exclusion is printed for the established cardiovascular disease panel, so no denominator smaller than the printed column total is supported by the paper. The discrepancy therefore remains after the checks.

Alternative explanations considered: (1) a different denominator, which does not reproduce 227 under any integer value; (2) a different count, which would move the percentage only to 22.66% or 22.74%, neither of which is 227; (3) a correction or pooling rule, which the paper does not state for this cell; and (4) a transcription error in the decimal point of the percentage, which reproduces the recomputed value exactly. Alternative (4) is the only reading that reproduces the printed table, and it is a printing defect rather than a different quantity.

The passing checks were also examined for alternatives. The percentages in the reproducing checks reproduce at one decimal on the printed column totals, and no table footnote describes a different denominator for them. The one two-decimal value in the table, 9.74 for current smokers in the placebo arm without prior MI or stroke (93 of 955), was checked at two decimals and reproduces.

Items not sealed and their reasons: the hazard ratios and interaction statistics are in figure images; the smoking-status triplets and the female percentages in panel B print no counts; the adverse-event percentages refer to Figure 5; and Additional file 1 was not downloaded. Each is listed in the inventory with its reason.

## Limitations & Scope of Verdict

This audit covers the arithmetic of the printed cached XML text and Table 1, and the text values that restate Table 1 counts. It does not test the hazard ratios, confidence intervals and interaction p values, which are printed only in figure images that were not read as numbers. It does not test the adverse-event percentages from Figure 5, the supplementary Additional file 1, or the registry history. The verdict is limited to the sealed cell and does not extend to the trial's efficacy or to the article's subgroup conclusions.

The contingency checks use unadjusted percentages. The article states that no multiplicity adjustment was performed for its subgroup analyses, so no adjusted p value is tested here. The one sealed discrepancy is a printed-text defect in a single table cell and does not change any count, interval or hazard ratio reported in the article's text.
