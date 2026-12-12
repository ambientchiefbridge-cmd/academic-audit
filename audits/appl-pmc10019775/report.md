# Audit Report: Fecal microbiota transplantation in Parkinson's disease, a randomized repeat-dose, placebo-controlled clinical pilot study

- Work ID: `appl-pmc10019775`
- Track: `applied-econ` (as scaffolded; the paper is a clinical pilot trial)
- Journal: Frontiers in Neurology (2023)
- PMCID: `PMC10019775`

## Target Work & Canonical Source Anchors

The target is a randomized, double-blind, placebo-controlled pilot trial of oral lyophilized fecal microbiota transplantation (FMT) in Parkinson's disease, published in Frontiers in Neurology in 2023 and registered as NCT03671785. The audited source is the JATS XML record for PMC10019775 as cached in the repository. The cached record contains four tables, five figures, and one ClinicalTrials.gov identifier. Precheck found no retracted references among the references it checked, with the reference lookup returning HTTP 429 (Too Many Requests), so citation-level checks were not completed.

The trial randomized 12 participants: 8 to FMT and 4 to placebo (Table 1, N=8 and N=4). Table 3 reports questionnaire outcomes for the FMT arm at N=7 and the placebo arm at N=3, after one FMT participant was removed from the trial for an unrelated diagnosis. The text describes a 12-week dosing period with follow-up to 12 months.

## Audited Claims & Verbatim Quotes

The safety paragraph in the Results states: "Adverse events were reported in 7 (88%) of FMT- and 4 (100%) in placebo-treated subjects." The methods sentence that defines the safety population reads: "All patients who received at least one dose of the study drug were included in the safety analysis."

Table 1 prints race as "Caucasian 6 (75%) 4 (100%) Hispanic 2 (25%) 0" for the FMT and placebo arms. The subjective-improvement outcome is defined in the methods: "At three time points, subjects were asked to indicate their subjective improvement in Parkinson's disease-related symptoms compared to their pre-treatment level." Table 3 prints the counts of improved subjects as, for example, "1 (14%)" for the geriatric depression scale in the FMT arm at 4 weeks, "2 (29%)" and "3 (43%)" for the anxiety scale at 4 and 12 weeks, "5 (71%)" for non-motor symptoms, "6 (86%)" and "4 (57%)" for the PDQ-39 at 4 and 12 weeks, and "3 (100%)" for the placebo anxiety scale at both time points.

## Deterministic Forensic Verification

Twelve contingency checks were run. Each takes a printed count, its denominator, and its printed percentage, and tests whether the count divided by the denominator rounds to the printed value at the printed precision. All twelve are REPRODUCED_CLEAN.

For the safety rates, 7 of 8 is 87.500% (derived). The printed 88 is the nearest integer under half-to-even and half-up rounding, so this check depends on a rounding edge. 4 of 4 is 100.000% (derived). For race in the FMT arm, 6 of 8 is 75.000% and 2 of 8 is 25.000% (both derived), matching the printed values. For race in the placebo arm, 4 of 4 is 100.000% (derived).

For Table 3, 1 of 7 is 14.286% (derived), matching the printed 14. Two of seven is 28.571% (derived), which prints as 29, and three of seven is 42.857% (derived), which prints as 43. Five of seven is 71.429% (derived), matching 71. Six of seven is 85.714% (derived), which prints as 86, and four of seven is 57.143% (derived), matching 57. For the placebo anxiety scale, 3 of 3 is 100.000% (derived), matching the printed 100 at both time points.

No value in this section was read off a figure image. Every printed count and denominator is taken from the table or text cited in the check, and every computed percentage is derived.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested here is the rounding of small-denominator percentages. With denominators of 7, 8, 4, and 3, each possible count maps to a single rounded percentage, and a printed percentage that does not match the count at its printed precision would indicate a count or denominator different from the one stated. Every printed percentage in the twelve checks matches the count and denominator printed in the same table row or sentence. The two rounding-sensitive cases are 2 of 7 (28.571%, printed 29) and 7 of 8 (87.500%, printed 88). The 7 of 8 case requires rounding 87.5 upward, which is compatible with the conventional half-up rule and also with half-to-even rounding, since 88 is even.

For the safety counts, the text reports the mild and moderate shares of adverse events as 47% and 38% (derived sum 85%). The remaining 15% is not attributed in the text, and no denominator is printed for those shares, so this was not counted.

Sensitivity to the denominator is large. If the FMT safety denominator were 7 instead of 8, 7 of 7 would be 100%, not the printed 88%. The printed 88% therefore fixes the denominator at 8 for the safety row, which matches the Table 1 FMT count.

## Falsification Checks & Alternative Explanations

The obvious alternative explanation for the matches is that the percentages were computed from the same counts and rounded consistently. That explanation is consistent with all twelve checks. A second explanation is that the Table 3 denominators differ between rows, since the FMT arm is reported as N=7 while the safety analysis uses N=8. The safety analysis and the questionnaire analysis are different populations (the text notes one FMT participant was removed from the trial), so the two denominators do not contradict each other.

Table 3 also prints each FMT and placebo participant's score at every time point, so its medians, ranges, and improvement counts were cross-read against those listed scores (derived, not sealed). Every printed median, range, and improvement count agrees with the listed scores except one. For the PDQ-39 FMT row at four weeks, the seven listed scores are 11.5, 26.0, 6.3, 57.7, 4.7, 3.4, and 17.8 (printed). Their median is 11.5 and their range is 3.4 to 57.7 (both derived), while the table prints the median and range as 57.7 (3.4 to 26.0). A median above the top of its own range is impossible, and the printed numbers look like a transposition of the maximum and the median. The improvement count of 6 (86%) in the same row agrees with the listed scores, so the sealed percentage check is unaffected. This item was not counted because the pattern is consistent with a typesetting slip, but it is an unresolved discrepancy in the same table. The placebo NMS row at four weeks also has its median and improvement cells shifted by one column in the XML, and its values agree with the listed scores once the shift is allowed for.

Three further discrepancies or limitations were seen but not counted. First, the Table 4 footnote states that comparisons between pre- and post-FMT values were made with the Kruskal-Wallis test. Kruskal-Wallis is a between-groups test, while the same six patients contribute both pre and post values, so the choice of test for paired values is not explained. Second, the Table 2 P-values repeat the value 0.2659 across several different outcome rows, and the Table 2 placebo medians are 100 for most rows; neither point can be checked without participant-level data. Third, the text reports a power-based sample size calculation that assumes a 16% placebo improvement rate. The calculation is not reproduced here because no kernel covers it and the assumed parameters are not fully printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is scoped to the twelve percentage checks above. It does not indicate that the p-values were reproduced. The Kruskal-Wallis, Mann-Whitney, and Fisher-type P-values in Tables 2 and 4 depend on the participant-level data, which are not published, so they were not recomputed. The Table 4 analysis uses six patients, which limits any comparison to a very small sample.

The audit does not characterize the trial's clinical conclusions, its effect on the microbiome, or its safety beyond the printed counts. The supplement list reports no supplement files for this record. The reference-level citation lookup returned HTTP 429, so reference-level integrity was not assessed. All values in this report are either printed in the source text or derived by arithmetic from printed values, and each derived value is labeled as such. No value was read off a figure image.
