# Audit: Modulating mechanisms of adverse childhood experiences in a mindfulness-based intervention (2025)

![Table 1 arithmetic discrepancies](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is a 2025 Frontiers in Psychology article (DOI 10.3389/fpsyg.2025.1529106, PMCID PMC12075408), a secondary analysis of a randomized trial of a mindfulness-based intervention for people in outpatient buprenorphine treatment. The canonical source is the JATS full text in the desk cache. The article is registered as NCT04278586. The registry record was cached and read for the enrollment count and registered outcomes. The article prints one table (Table 1) and two figures. Its statistics are in the text.

## Audited Claims & Verbatim Quotes

Table 1 prints the baseline characteristics by arm: female count and percent, age mean and SD, race and ethnicity counts and percentages, unemployment, and total ACEs. The arm sizes are printed as 98 and 98, with a total of 196. The text also states that 196 patients were randomized equally, and it reports path-analysis samples of 42 (MBI) and 54 (control) under complete-case analysis. Post hoc correlations and a median-split t-test are reported in the results text, with a path-coefficient set.

Quoted from Table 1: "Age (years), mean (SD) 42.2 (10.4) 40.9 (10.3) 0.87 41.0 (10.3)". Quoted from Table 1: "Unemployment Status, N (%) 18 (18.4%) 17 (17.4%) 0.85 35 (17.9%)". Quoted from Table 1: "More than one race 2 (2.0%) 3 (3.1%) 5 (2.5%)".

## Deterministic Forensic Verification

Rows run: 10 checks, covering the eight count-and-percentage blocks of Table 1 and the two subgroup mean and SD rows (age and total ACEs). Rows sealed: 10. Findings: 3. Clean: 7.

Three rows fail. The race total column gives 5 of 196 as 2.5%, but 5/196 is 2.551%, which rounds to 2.6%. The unemployment control cell gives 17 of 98 as 17.4%, but 17/98 is 17.347%, which rounds to 17.3%; no integer base gives 17.4% for 17. The age row is a weighted-mean conservation failure: two arms of 98 with means 42.2 and 40.9 imply a total mean of 41.55, while the printed total is 41.0, a gap of 0.55 against a rounding bound of 0.1. The total ACE row (4.9 with arms 4.9 and 4.8) passes, and its pooled SD range (2.74 to 2.84) includes the printed 2.8.

The other seven Table 1 checks reproduce: the female row (60, 59 and 119), the race block for the MBI and control columns, the ethnicity block for both arms and the total, and the unemployment MBI and total cells. Sibling-variable scan: every count row for sex, race, ethnicity and unemployment was run, and the three failures listed above are the only failures.

Unsealed rows, listed with the reason for each. The six Table 1 p-values (0.6, 0.63, 0.36, 0.85, 0.87, 0.76) were not sealed because the test is not stated in the methods. The printed sex p of 0.6 is not reproduced by any chi-square variant (0.88 uncorrected, 1.0 with Yates or Fisher). The unemployment p of 0.85 matches the uncorrected chi-square only. The age p of 0.87 is not consistent with a t-test from the printed means: the t is about 0.88 on 194 df, giving p about 0.38. No kernel check recomputes a t from means and SDs. The text correlations r = 0.419 (p = 0.004) and r = -0.415 (p < 0.001) have no stated sample size. The median-split t of -3.361 (p = 0.001) has no stated df. The path coefficients have no printed standard errors. The registry comparison was not sealed. The registry lists 260 enrolled, and its registered primary outcome is weekly biochemically confirmed abstinence; this article presents itself as a secondary analysis of post hoc outcomes, so the registry is not a like-for-like comparison.

## Counterfactual Mechanism & Sensitivity Analysis

Rerun under the benign alternatives. For the race total, the base is 196 (the printed total); bases of 189 and 190 still give mismatches (2.65% and 2.63%), and only bases from 197 to 204 give 2.5%. The table prints 196 as its total and its race counts sum to 196, so none of those bases fits. Counterfactual summary, computed: 5/196 = 2.551%. For the unemployment cell, no integer base gives 17.4% for a count of 17; the closest printed-consistent value is 17.3% (17/98 = 17.35%). The implied change is one digit in the printed percentage (17.3 to 17.4). For the age mean, the only base is 98 per arm and 196 total; with rounding of each printed mean and SD, the implied total mean stays between 41.50 and 41.60, so 41.0 is outside every rounding variant. Counterfactual summary, computed: (98 x 42.2 + 98 x 40.9) / 196 = 41.55.

These three findings are in the baseline table. The primary outcome models and the path analyses use other printed numbers and are not affected, so each is recorded as does_not_affect_headline.

## Falsification Checks & Alternative Explanations

Alternative explanation one is missing data. The only missing-data statement in the paper is complete-case analysis for the path models, which is not described for Table 1. The Table 1 counts sum exactly to 98, 98 and 196, so no missing-data footnote is printed. Alternative explanation two is a different denominator for the percentages; the alternatives above were rerun and none reproduces the printed values. Alternative explanation three is a different summary for the age mean; a median or a trimmed mean is not stated, and the printed value is the arithmetic total, so that reading does not apply.

The unsealed text statistics are not evidence of error by themselves. For the correlation r = 0.419 with p = 0.004, the printed p corresponds to a degrees-of-freedom value of about 42 (sample size about 44), which is not a stated sample size. The stated path sample for the MBI arm (42) gives p = 0.0057, so the printed value is close to but not reproduced by that stated sample size. These remain unsealed because the sample for that correlation is not stated.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the JATS text and the Table 1 values in it. Figures were not used for any number. The registry record was used for enrollment and registered outcomes only; the archived or versioned registry history was not checked. The verdict does not assess the design, the mixed-model specification, or the interpretation of the path models. The three findings are small baseline arithmetic discrepancies in one table, with no demonstrated effect on the reported outcome comparisons.
