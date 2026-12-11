# Audit Report: Examining Feasibility, Acceptability, and Exploratory Pre-Post Changes Following Faculty-Delivered Mindfulness-Based Attention Training in Pediatric Critical Care.

- Work ID: `psyc-pmc13763057`
- Track: `psych-behavior`
- DOI: `10.3390/healthcare14213620`
- PMCID: `PMC13763057`
- Journal: Healthcare (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record for PMC13763057, retrieved from NCBI eutils and hashed as `pmc_pmc13763057` (SHA-256: `a5b222e1b1eb6490deff1f5a6742c7a183eade1229599e47df2d2a2391d5321b`). The study is a single-arm pilot. The Methods state that all eight eligible PCCM fellows at one institution were invited, that all eight enrolled between March and June 2025, and that all eight completed both the baseline (T1) and post-intervention (T2) assessments. The article reports two tables and three figures. Table 1 gives feasibility and acceptability counts. Table 2 gives exploratory pre-post means, standard deviations, mean paired changes, 95% confidence intervals, and standardized effects. The three figures show individual participant trajectories; their image content was not read, and no value in this report comes from a figure. Every number below is either printed in the article (labeled "printed"), computed in this audit from printed values (labeled "derived"), or a count from Table 1 that was re-added (labeled "derived").

## Audited Claims & Verbatim Quotes

The audit tests three groups of claims. The first is that the printed T1 and T2 means for count and total-score outcomes are arithmetically possible for eight respondents with the stated score ranges. The Table 2 cell for Positive Affect reads "30.0 ± 6.9 36.4 ± 3.9 +6.38 (0.96 to 11.79)", the cell for Perceived Stress reads "19.5 ± 5.8 16.0 ± 5.9", the cell for SART Commission Errors reads "10.38 ± 6.44 9.75 ± 5.55", the cell for SART Omission Errors reads "2.38 ± 5.21 1.25 ± 1.49", and the cell for PHQ-4 reads "2.63 ± 1.92 2.00 ± 1.20". The Methods state the scoring ranges: the PANAS positive affect subscale "yields a total score ranging from 10 to 50", the PSS is "scored to generate a total score between 0 and 40", and PHQ-4 is "yielding a total score ranging from 0 to 12". The SART is "scored to obtain the reaction time and the number of omissions and commissions for each participant at both T1 and T2."

The second group is that the paired-change confidence intervals and Cohen's dz values in Table 2 agree with one another. The Methods state that intervals "were calculated using Student's t-distribution based on the paired difference scores." The Positive Affect row prints "+6.38 (0.96 to 11.79)" and the Cortisol row prints "-48.88 (-142.06 to 44.30)". The third group is that the Table 1 percentages and the Results text agree with the Table 1 counts.

## Deterministic Forensic Verification

Five GRIM checks were run with n = 8 on printed means whose outcome is an integer total. Each reproduces at least one integer total that rounds to the printed value. For the PANAS T2 mean of 36.4, the candidate total is 291, giving 291/8 = 36.375 (derived). For the PSS T1 mean of 19.5, the total is 156 (derived, exact). For the SART commission T1 mean of 10.38, the total is 83, giving 10.375 (derived), which rounds to 10.38 under either round-half-up or round-half-to-even. For the SART omission T2 mean of 1.25, the total is 10 (derived, exact). For the PHQ-4 T2 mean of 2.00, the total is 16 (derived, exact).

Two regression_consistency checks test the paired-change intervals for PANAS (beta 6.38, interval 0.96 to 11.79) and Cortisol (beta -48.88, interval -142.06 to 44.30) with df = 7 and n = 8. The printed mean change for PANAS is consistent with the printed T1 and T2 means: T2 minus T1 gives 6.40 (derived), and rounding each printed mean by 0.05 gives a feasible range of 6.30 to 6.50, which contains 6.38.

Table 2 standardized effects were recomputed from the printed mean change and interval bounds using the t critical value for df = 7 (derived, 2.364624). For PANAS, the implied standard deviation of the paired differences is 6.477 (derived), and the implied dz is 0.985 (derived, range 0.983 to 0.987). The printed dz of 0.98 falls within that range. The noncentral-t 95% interval for dz at the implied value is (0.105, 1.821) (derived), compared with the printed (0.10, 1.82). Across all eight Table 2 rows, the printed dz and both printed dz bounds fall inside the rounding windows implied by the printed means and interval bounds (derived). The BAT-12 lower bound of -1.71 falls within a derived window of -1.75 to -1.70.

Table 1 percentages were re-added. Seven of eight attended all four sessions, which is 87.5 percent (derived, printed 87.5). Among the seven who practiced independently, two of seven is 28.6 percent and three of seven is 42.9 percent (derived, both printed). The acceptability counts agree with the Results text: five of eight agreed or strongly agreed about motivation (62.5 percent, derived) and seven of eight about recommending the course (87.5 percent, derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The GRIM result depends on the printed rounding convention. The PHQ-4 T1 mean of 2.63 corresponds to exactly 21/8 = 2.625 (derived). That value is a half-step, so it rounds to 2.63 only under round-half-up. Under round-half-to-even it would print as 2.62. This row was not counted as a check because the two conventions disagree. For the SART commission T1 mean of 10.38, the candidate total 83 gives 10.375 (derived), which is also a half-step, and it rounds to 10.38 under both conventions because the preceding digit is even. The SART commission T1 row is also a half-step, but it is counted because it rounds to 10.38 under both conventions. The PHQ-4 T1 row is not counted because the two conventions disagree on it.

The implied dz for PANAS moves between 0.9833 and 0.9867 across the rounding windows of the printed mean and bounds (derived). The printed 0.98 is reached only in the lower part of that range, so the agreement is at the edge of the rounding window rather than comfortably inside it. No printed value required a different input to reproduce.

## Falsification Checks & Alternative Explanations

The GRIM checks assume that each outcome is an integer total of its items. The Methods state integer totals for the PANAS positive affect subscale (10 to 50), the PSS (0 to 40), PHQ-4 (0 to 12), and SART counts. The Burnout Assessment Tool-12 is described as an item average and was not tested with GRIM, because an average of twelve items does not produce an integer total at n = 8 in an interpretable way without the item count. Hair cortisol and SART reaction time are not integer-valued and were not tested.

Two alternatives were considered. The first is that a participant was missing at one timepoint, which would change the divisor. The Methods state that all eight completed both assessments, so n = 8 was used at both timepoints. The second is that the medians and interquartile ranges reported for hair cortisol and SART omission errors came from a different sample. Those medians were not recomputed because no participant-level data are available in the source.

A unit discrepancy was observed. Table 2 labels the hair cortisol row in µg/dL, while the Results text reports the mean paired change as -48.88 pg/mg. This discrepancy does not change the arithmetic checks. It was recorded and not counted as a finding.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the checks listed above. It covers arithmetic consistency of printed means with integer totals at n = 8 and internal consistency of the Table 2 paired-change intervals and standardized effects. It does not evaluate whether the intervention works. The study is a single-arm pilot with no comparison group, and the article states that no null-hypothesis testing was performed. The audit does not test the feasibility or acceptability conclusions, because those rest on counts and Likert responses whose raw distributions are not in the source. Median and interquartile values were not recomputed. Participant-level data are not available, so the audit could not verify any statistic beyond the printed summaries. The three figures were not read. The PHQ-4 T1 value sits on a rounding half-step and was excluded from the counted checks. The hair cortisol unit mismatch between Table 2 and the Results text was recorded and is not resolved by this audit.
