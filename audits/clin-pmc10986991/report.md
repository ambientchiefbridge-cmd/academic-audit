# Audit Report: Safety and immunogenicity of a subtype C ALVAC-HIV (vCP2438) vaccine prime plus bivalent subtype C gp120 vaccine boost adjuvanted with MF59 or alum in healthy adults without HIV (HVTN 107): A phase 1/2a randomized trial.

- Work ID: `clin-pmc10986991`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004360`
- PMCID: `PMC10986991`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The target article reports a phase 1/2a randomized trial, HVTN 107, of a subtype C ALVAC-HIV (vCP2438) prime with a bivalent subtype C gp120 boost adjuvanted with MF59 or alum, in healthy adults without HIV. The safety cohort has 132 participants in four arms: MF59 (n = 36), alum (n = 36), MF59 coadministered (n = 36), and no adjuvant (n = 24). The per-protocol (PP) cohort has 107 participants in the same arms (27, 30, 31, and 19). The two canonical source anchors are the PMC JATS full text for PMC10986991 and the ClinicalTrials.gov record NCT03284710. Their hashes are recorded in `source_snapshot.json`.

Every number in this report is labelled as printed, derived, or inferred. Printed values appear in the article text or in Table 1. Derived values were computed in this audit from printed values. No value was read from a figure image in this run.

Table 1 prints counts and percentages for sex at birth and gender identity, the vaccination frequency by visit, and age medians. The counts and percentages in the sex and gender-identity rows support the recomputation below. The vaccination frequencies and the age medians are not recomputed here.

## Audited Claims & Verbatim Quotes

The article's counts and percentages that can be recomputed from printed values are these:

1. The safety arm sizes and total in Table 1, panel A: "MF59 ( n = 36) Alum" through "Total ( N = 132)".
2. The sex-at-birth and gender-identity counts and percentages in Table 1, panels A and B, for the safety and PP cohorts.
3. The randomization of the study subset: "Participants enrolled in this subset ( n = 72) were randomized in a 1:1:1:1 ratio", and "Participants not in the additional sample subset ( n = 60) were randomized in a 3:3:3:1 ratio to the 4 vaccine groups".
4. The safety percentages in the results: "AEs were reported by 73.5% (97/132, 95% CI = 65.4%, 80.3%) of participants", and "mild to moderate maximum systemic symptoms in 33.3% (44/132, 95% CI = 25.9%, 41.8%) of participants".
5. The month-18 median difference for TV1 gp120: "median difference = 8,611, 95% CI = -9,403 to 17,259, p = 0.043".

The article states its statistical methods as follows: "Two-sided 95% CIs for positive response rates and differences in these were calculated using the score test method", and "Two-sided 95% CIs for the difference in median magnitudes were calculated using the bootstrap percentile method with 1,000 bootstrap samples". The Wilcoxon rank-sum test is named for magnitude comparisons.

## Deterministic Forensic Verification

Four Table 1 reconciliations were checked with the `contingency` kernel. Each check tests that the printed arm counts sum to the printed column totals, that the printed row counts sum to the printed row totals, and that every printed percentage reproduces from its count and denominator at the printed precision. The kernel accepts both round-half-up and round-half-even at the last printed digit.

- chk-1, safety cohort, sex at birth: arm counts 13, 15, 16, 9 (male) and 23, 21, 20, 15 (female) sum to the arm totals 36, 36, 36, 24. Row totals are 53 and 79, summing to 132. All ten printed percentages reproduce. Two cells are exact halves at the last digit (9 of 24 is 37.5 percent, printed 38; 15 of 24 is 62.5 percent, printed 63), and both reproduce under the printed convention.
- chk-2, PP cohort, sex at birth: arm counts sum to 27, 30, 31, and 19, and row totals are 47 and 60, summing to 107. All ten printed percentages reproduce.
- chk-3, safety cohort, gender identity: the three non-zero rows (male, female, not assessed) sum to 40, 64, and 28, and the arm columns sum to 36, 36, 36, and 24. All fifteen printed percentages reproduce.
- chk-4, PP cohort, gender identity: the three rows sum to 34, 45, and 28, and the arm columns sum to 27, 30, 31, and 19. All fifteen printed percentages reproduce.

The zero rows for transgender, gender variant, self-identify, and prefer-not-to-answer categories were omitted from the kernel input because they add no counts. All four checks return REPRODUCED_CLEAN.

Derived values were also computed for the four adverse-event percentages with the Wilson score interval for a single proportion. For 44 of 132 the derived interval is 25.86 to 41.75 percent. The lower bound matches the printed 25.9. The unrounded upper bound is 41.746, which rounds to 41.7 rather than the printed 41.8, a gap of 0.054 point. For 64 of 132 the interval is 40.12 to 56.93, for 11 of 132 it is 4.72 to 14.31, and for 97 of 132 it is 65.37 to 80.27. All of these match the printed one-decimal intervals. These intervals were not scored as checks, because the kernel does not evaluate proportion intervals.

A derived cross-check on the arm totals uses the two randomization ratios in the text. Sixty participants randomized in a 3:3:3:1 ratio give 18, 18, 18, and 6. Seventy-two participants randomized in a 1:1:1:1 ratio give 18 in each arm. Adding them gives 36, 36, 36, and 24, which matches the Table 1 arm totals. This arithmetic assumes the ratios were exact, so it is reported as derived and was not scored.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the trial structure the audit used: a randomized prime-boost schedule, the two subsets that sum to the safety cohort, and the two analysis populations. It is a schematic and carries no estimated effect.

For the counts, a printed percentage would be flagged only if the derived and printed values differed by more than two half-units of the printed precision. For integer percentages that tolerance is 1.0 point. The largest gap between a derived and a printed percentage across all four tables is 0.5 point, at the 9 of 24 cell (37.5 derived, 38 printed), which is the half-unit rounding limit and lies inside the 1.0 point tolerance.

For the arm totals, a printed total would be flagged if the randomization arithmetic gave a different integer. The two subset sums give the printed totals exactly under the stated ratios.

For the month-18 median difference, a sensitivity analysis is not possible from printed values alone, because the bootstrap samples and the rank-sum statistic are not printed.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation for a row that does not sum to its total is a participant excluded from one arm or one question without disclosure. The gender-identity rows include a "not assessed" row that closes each column to the arm total: 8, 8, 8, and 4 in the safety cohort, and 8, 8, 8, and 4 in the PP cohort. The table footnote states that participants are not required to answer these questions. The reconciliation therefore accounts for the missing responses within the printed table.

Table 1 rows were checked for whole-row duplication. No two rows within a single panel repeat the same count tuple, so no within-table cloned-row finding was considered. The gender-identity "not assessed" row is the same in both cohorts (8, 8, 8, and 4 across the four arms, totalling 28). The printed totals then imply that all 25 participants excluded from the PP cohort answered the gender-identity question (104 answered in the safety cohort, 79 in the PP cohort). That implication is consistent with the printed totals and was recorded as a derived observation, not scored.

The month-18 median difference (8,611; 95% CI -9,403 to 17,259; p = 0.043) is a discrepancy the audit saw but did not count. The confidence interval includes zero while the p-value is below 0.05. The article attributes the two to different procedures: the confidence interval from a bootstrap percentile method with 1,000 samples, and the p-value from a Wilcoxon rank-sum test. Because these are separate procedures named in the article, the pair is not scored as a finding. The bootstrap interval is not symmetric about the point estimate (its midpoint is 3,928), which is expected for a percentile interval on skewed magnitudes, so the asymmetry alone was not treated as a defect.

The Wilson upper bound for 44 of 132 (41.75) sits at the rounding boundary of the printed 41.8. The gap is about 0.05 point, within the 0.2 point tolerance, and was not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four Table 1 reconciliations of counts and printed percentages, which the kernel scored, along with derived checks that were recorded but not scored. It does not cover the immunogenicity analyses. The Barnard exact tests, Wilcoxon rank-sum comparisons, Kruskal-Wallis reactogenicity comparisons, and COMPASS polyfunctionality scores require response-rate counts or participant-level magnitudes that the article text does not print, so they were not recomputed. The supplementary figures and the atlas data deposit were not retrieved in this run.

The verdict is limited to the printed counts and their printed precision. It does not evaluate the trial's safety conclusions, the efficacy design, or the reported immune responses.
